"""Published lexical evidence: main-SUK morphology without synonym credit."""
import copy
from functools import lru_cache
from html.parser import HTMLParser
import re
from . import render

POLICY='morphology-v1'
LITERAL_POLICY='literal-v1'
EXTERNAL={'A','UI','MEDIA'}
SEPARATOR=r'[\s\-\u2010-\u2015\u2212]+'


def enabled(snapshot):return snapshot.get('lexical_policy') in (POLICY,LITERAL_POLICY)


def is_entry(snapshot,item):
    return enabled(snapshot)


def attach(value,snapshot):
    if enabled(snapshot):value['lexical_policy']=snapshot['lexical_policy']
    return value


def _literal_matches(expected,text):
    parts=re.split(SEPARATOR,expected.strip())
    pattern=r'(?<!\w)'+SEPARATOR.join(re.escape(x) for x in parts)+r'(?!\w)'
    return [match.group() for match in re.finditer(pattern,text,re.I)]


@lru_cache(maxsize=1)
def _engine():
    from .russian_forms import engine
    return engine()


def matches(expected,text,policy=POLICY):
    if policy==LITERAL_POLICY:return _literal_matches(expected,text)
    from vendor.morphology import check_term
    # Replace each dash with one space, retaining original evidence offsets.
    normalized=re.sub(r'[\-\u2010-\u2015\u2212]',' ',text)
    term=re.sub(r'[\-\u2010-\u2015\u2212]',' ',expected)
    result=check_term(normalized,term,_engine())
    return [text[row['char_start']:row['char_end']] for row in result['evidence']]


class _Segments(HTMLParser):
    def __init__(self):super().__init__();self.current=[];self.parts=[]
    def handle_data(self,data):self.current.append(data)
    def handle_endtag(self,tag):
        if tag in ('p','li','td','th','tr'):self.flush()
    def flush(self):
        if self.current:self.parts.append(''.join(self.current));self.current=[]


def _body(blocks):
    parts=[]
    for block in blocks:
        parser=_Segments();parser.feed(render.text(block['text']));parser.flush();parts.extend(parser.parts)
    return parts


def segments(content,snapshot,zone):
    named={'H1':[snapshot['task']['title']],'T':[content['title']],'META':[content['description']]}
    if zone in named:return named[zone]
    if zone=='H':return [b['heading'] for b in content['blocks']]
    if zone=='TXT':return _body(content['blocks'])
    if zone=='BODY':return _fragment(content,snapshot)
    return []


def _fragment(content,snapshot):
    labels={x['id']:x['label'] for x in snapshot.get('navigation',[])}
    anchors=[labels[i] for b in content['blocks'] for i in b.get('link_ids',[]) if i in labels]
    return [b['heading'] for b in content['blocks']]+_body(content['blocks'])+anchors


def _status(count,minimum,target,zone):
    if target=='outside_scope' or zone in EXTERNAL:return 'outside_scope'
    return 'covered' if count>=max(1,minimum) else 'missing'


def entry(item,content,snapshot,target=None):
    policy=snapshot['lexical_policy']
    zone=item.get('zone','BODY');found=[quote for text in segments(content,snapshot,zone) for quote in matches(item['text'],text,policy)]
    minimum=item.get('min_exact');required=bool(item.get('required') or (minimum or 0)>0)
    if minimum is None:minimum=1
    status=_status(len(found),minimum,target,zone)
    return {'id':item['id'],'text':item['text'],'zone':zone,'required':required,'minimum':minimum,
            'count':None if zone in EXTERNAL else len(found),'status':status,'quote':found[0] if found else ''}


def audit(snapshot,plan,content):
    if not enabled(snapshot):return None
    from . import contracts as c
    targets={r['id']:r['target'] for r in (plan or {}).get('placements',[])}
    rows=[entry(item,content,snapshot,targets.get(item['id'])) for item in c.plan_semantics(snapshot,plan) if is_entry(snapshot,item)]
    policy=snapshot['lexical_policy']
    matcher='case-insensitive; whitespace/hyphens equivalent; whole words; exact order/forms; no cross-paragraph/cell match'
    if policy==POLICY:
        matcher='main-SUK wordforms; reordered/intervening words within one sentence; numeric phrases contiguous; no synonyms; no cross-paragraph/cell match'
    result={'policy':policy,'matcher':matcher,'rows':rows}
    if policy==POLICY:result['backend']=_engine().backend.name
    return result


def validate_witness(row,content,snapshot,item):
    from . import contracts as c
    actual=entry(item,content,snapshot)
    c.require(actual['status']=='covered','lexical_entry_missing:'+item['id'])
    quote=row.get('quote','')
    c.require(bool(matches(item['text'],quote,snapshot['lexical_policy'])) and any(quote in part for part in segments(content,snapshot,item.get('zone','BODY'))),
              'lexical_quote_missing:'+item['id'])


def _replace_rows(result,rows):
    by_id={row['id']:row for row in rows}
    result['semantics']=[{'id':row['id'],'status':by_id[row['id']]['status'],
                         'quote':by_id[row['id']]['quote'] if by_id[row['id']]['status']!='outside_scope' else ''}
                        if row['id'] in by_id else row for row in result['semantics']]


def complete(value,snapshot,plan,content):
    proof=audit(snapshot,plan,content)
    if not proof or not proof['rows']:return value
    result=copy.deepcopy(value);result['literal_audit']=proof
    if 'verdict' in value:result['model_verdict']=value['verdict']
    _replace_rows(result,proof['rows'])
    gaps=[row for row in proof['rows'] if row['status']=='missing' and row['required']]
    if gaps:
        result['verdict']='repair'
        kind='вхождение со словоформами' if proof['policy']==POLICY else 'буквальное вхождение'
        result['issues']+= [{'severity':'required','location':'literal:'+row['id'],
                            'fix':'В зоне '+row['zone']+' нужно '+kind+' «'+row['text']+'»: найдено '+str(row['count'])+', минимум '+str(max(1,row['minimum']))+'.'} for row in gaps]
    return result
