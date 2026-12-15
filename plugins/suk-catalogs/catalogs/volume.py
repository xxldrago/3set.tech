"""Catalog policy: positive H/TXT observations are visible-character minima."""
import math
from html.parser import HTMLParser
from . import contracts as c,render

ZONES=('H','TXT')


def _number(value):
    c.require(isinstance(value,(int,float)) and not isinstance(value,bool) and math.isfinite(value),'zone_volume_number')
    return value


def _observation(row):
    if row.get('item_type') not in ('symbol_delta','zone_volume_guidance'):return None
    attrs=row.get('attributes',{});zone=row.get('zone') or attrs.get('zone') or row.get('text')
    metric=row.get('metric') or attrs.get('metric')
    if zone not in ZONES or metric!='characters' or row.get('raw_delta') is None:return None
    return {'zone':zone,'value':_number(row['raw_delta']),
            'item_id':row.get('item_id'),'source_row_id':row.get('source_row_id'),
            'source_column_id':row.get('source_column_id'),'metric':metric,
            'spaces':row.get('spaces',attrs.get('spaces','unspecified'))}


def _spaces(rows,explicit):
    values={r['spaces'] for r in rows if r['spaces'] not in (None,'unspecified')}
    c.require(values<={'include','exclude'},'zone_volume_spaces')
    if 'spaces' in explicit:spaces=explicit['spaces']
    else:
        c.require(len(values)<=1,'conflicting_zone_volume_spaces')
        spaces=next(iter(values),'include')
    c.require(spaces in ('include','exclude'),'zone_volume_spaces')
    return spaces


def _resolve(rows,explicit):
    raw={}
    for zone in ZONES:
        values={r['value'] for r in rows if r['zone']==zone}
        if zone in explicit:raw[zone]=_number(explicit[zone])
        elif values:
            c.require(len(values)==1,'conflicting_zone_volume:'+zone)
            raw[zone]=values.pop()
    return raw


def compile(task):
    explicit=task.get('zone_volume',{})
    c.require(isinstance(explicit,dict),'zone_volume_object')
    c.require(set(explicit)<=set(ZONES)|{'spaces','unit'},'zone_volume_fields')
    c.require(explicit.get('unit','characters')=='characters','zone_volume_unit')
    rows=[value for row in task.get('intake_context',[]) if (value:=_observation(row)) is not None]
    spaces=_spaces(rows,explicit)
    raw=_resolve(rows,explicit)
    if not raw:return None
    return {'policy':'catalog-positive-minimum-v1','unit':'characters','spaces':spaces,'raw':raw,
            'minimums':{z:math.ceil(n) for z,n in raw.items() if n>0},
            'discretionary':[z for z,n in raw.items() if n<=0],
            'sources':rows,'explicit':explicit}


def attach(data,snapshot,content=None):
    contract=snapshot.get('zone_volume')
    if contract:
        data['zone_volume']={k:contract[k] for k in ('unit','spaces','minimums','discretionary')}
        if content is not None:data['volume_measurement']=assess(snapshot,content)
    return data


class _Visible(HTMLParser):
    def __init__(self):super().__init__();self.parts=[]
    def handle_data(self,data):self.parts.append(data)
    def handle_endtag(self,tag):
        if tag in ('p','li','td','th','tr'):self.parts.append(' ')


def _plain(text):
    reader=_Visible();reader.feed(render.text(text));return ''.join(reader.parts)


def _count(text,spaces):
    normalized=' '.join(text.split())
    return len(normalized if spaces=='include' else ''.join(normalized.split()))


def counts(content,spaces='include'):
    return {'H':_count(' '.join(b['heading'] for b in content['blocks']),spaces),
            'TXT':_count(' '.join(_plain(b.get('text','')) for b in content['blocks']),spaces)}


def assess(snapshot,content):
    contract=snapshot.get('zone_volume')
    if not contract:return None
    actual=counts(content,contract['spaces']);minimums=contract['minimums'];zones={}
    for zone in ZONES:
        minimum=minimums.get(zone)
        status='discretionary' if minimum is None else 'met' if actual[zone]>=minimum else 'below_minimum'
        zones[zone]={'actual':actual[zone],'minimum':minimum,'status':status}
    return {'unit':'characters','spaces':contract['spaces'],'zones':zones,
            'met':all(r['status']!='below_minimum' for r in zones.values())}


def _require_zones(snapshot,value,zones):
    report=assess(snapshot,value)
    if not report:return
    for zone in zones:
        row=report['zones'][zone]
        c.require(row['status']!='below_minimum','zone_volume_below:'+zone+':'+str(row['actual'])+'<'+str(row['minimum']))


def validate_plan(value,snapshot):
    contract=snapshot.get('zone_volume')
    if not contract:return
    _require_zones(snapshot,value,('H',))
    minimum=contract['minimums'].get('TXT')
    if minimum is None:return
    budgets=[]
    for block in value['blocks']:
        n=block.get('text_chars')
        c.require(isinstance(n,int) and not isinstance(n,bool) and n>=0,'text_chars_required:'+block['id'])
        budgets.append(n)
    c.require(sum(budgets)>=minimum,'plan_txt_volume_below:'+str(sum(budgets))+'<'+str(minimum))


def validate_content(value,snapshot):
    _require_zones(snapshot,value,ZONES)


def validate_template(snapshot):
    contract=snapshot.get('zone_volume');template=snapshot.get('template')
    if contract and template:
        minimum=contract['minimums'].get('H',0)
        actual=counts(template,contract['spaces'])['H']
        c.require(actual>=minimum,'template_zone_volume:H:'+str(actual)+'<'+str(minimum))


def copy_budgets(data,plan):
    for target,original in zip(data['plan']['blocks'],plan['blocks']):
        if 'text_chars' in original:target['text_chars']=original['text_chars']


def validate_repack(value,previous):
    c.require([b.get('text_chars') for b in value['blocks']]==[b.get('text_chars') for b in previous['blocks']],
              'repack_changed:text_chars')
