"""Small role projections; immutable snapshots retain the complete evidence."""
import copy
from . import contracts as c,evidence,storage as s,fact_limits,volume,lexical

BRIEFS=('fact_briefs','semantic_briefs','writer_brief')
EXTERNAL={'A','UI','MEDIA'}

def planning_rows(snap):
    return [r for r in snap['task'].get('semantics',[]) if r.get('zone','BODY') not in EXTERNAL]

def complete_plan(value,snap):
    given={r['id'] for r in value.get('placements',[])}
    host=[{'id':r['id'],'target':'outside_scope','reason':'Зона '+r['zone']+' вне изменяемого фрагмента.'}
          for r in snap['task'].get('semantics',[]) if r.get('zone','BODY') in EXTERNAL and r['id'] not in given]
    if not host:return value
    return {**copy.deepcopy(value),'placements':value.get('placements',[])+host,
            'host_placements':host,'model_result_sha256':s.digest(value)}

def outside_rows(snap,plan):
    placements={r['id']:r['target'] for r in plan['placements']}
    return [{'id':r['id'],'status':'outside_scope','quote':''} for r in snap['task'].get('semantics',[])
            if r.get('zone','BODY') in EXTERNAL and placements[r['id']]=='outside_scope']

def review_view(snap,plan,content):
    outside={r['id'] for r in outside_rows(snap,plan)}
    semantics=[{k:r[k] for k in ('id','text','zone','required','min_exact','source_type') if k in r}
               for r in c.plan_semantics(snap,plan) if r['id'] not in outside]
    zones={}
    for row in snap['task'].get('semantics',[]):
        if row['id'] in outside:zones[row['zone']]=zones.get(row['zone'],0)+1
    return volume.attach({'task':{k:snap['task'][k] for k in ('title','subject','request')},
            'style':{k:snap['style'][k] for k in ('voice','humanization')},
            'plan':{'blocks':[{k:b[k] for k in ('id','heading','format','job','fact_ids')} for b in plan['blocks']],
                    'placements':[r for r in plan['placements'] if r['id'] not in outside]},
            'semantics':semantics,'outside_fragment':zones,'content':content,
            'evidence':snap['facts'],'sources':evidence.primary_passages(snap['sources'],snap['facts']),
            'navigation':snap.get('navigation',[])},snap,content)

def complete_review(value,snap,plan,content=None,raw=None):
    result=copy.deepcopy(value);given={r['id']:r for r in value['semantics']}
    host=outside_rows(snap,plan)
    for row in host:
        if row['id'] in given:
            c.require(given[row['id']]['status']=='outside_scope' and not given[row['id']].get('quote'),
                      'host_semantic_conflict:'+row['id'])
        else:result['semantics'].append(row)
    c.validate_raw_review(result,content,snap,plan)
    result.update(model_result_sha256=s.digest(value if raw is None else raw),host_semantics=host)
    return lexical.complete(volume.attach(result,snap,content),snap,plan,content)

def editor_feedback(review):
    return {'verdict':review['verdict'],'issues':review['issues'],
            'semantic_gaps':[r for r in review['semantics'] if r['status']=='missing'],
            'full_review_sha256':s.digest(review)}


def editor_evidence(value,snap,plan,review):
    """Keep every planned/independently checked fact, not unused SKU trivia."""
    used={fid for b in plan['blocks'] for fid in b['fact_ids']}
    used.update(fid for claim in review['claims'] for fid in claim['fact_ids'])
    used=fact_limits.closure(snap['facts'],used)
    value['evidence']=[f for f in snap['facts'] if f['id'] in used]
    value['sources']=evidence.primary_passages(snap['sources'],value['evidence'])
    value['evidence_scope']={'policy':'plan_and_checked_claims','omitted_unused_facts':len(snap['facts'])-len(used)}
    return value


def editor_intents(value,snap,plan):
    """Edit the reader plan; final QA retains the complete original query ledger."""
    if not plan.get('semantic_briefs'):return value
    value.pop('semantics',None);value['plan'].pop('placements',None)
    value['reader_intents']={k:v for k,v in plan['semantic_briefs'].items() if k!='h1'}
    value['requirements']=[{k:r[k] for k in ('text','zone','required','min_exact') if k in r}
                           for r in c.plan_semantics(snap,plan) if r.get('required') or 'min_exact' in r]
    return value

def complete_budget(value,previous):
    if 'blocks' in value and 'placements' in value:return value
    expected=set(previous)&set(BRIEFS)
    c.require(set(value)==expected and bool(expected),'budget_patch_fields')
    return {**copy.deepcopy(previous),**value,'model_result_sha256':s.digest(value)}

def blank_briefs(previous):
    value=copy.deepcopy(previous)
    for row in value.get('fact_briefs',[]):row['text']=''
    if 'semantic_briefs' in value:value['semantic_briefs']={k:'' for k in value['semantic_briefs']}
    if 'writer_brief' in value:value['writer_brief']=''
    return value


def compact_blocks(packet):
    """A column table saves repeated JSON keys, preserving every block field."""
    blocks=packet['plan']['blocks']
    columns=[k for k in ('id','heading','format','job','fact_ids','text_chars') if any(k in b for b in blocks)]
    table={'columns':columns,'rows':[[b.get(k) for k in columns] for b in blocks]}
    if len(s.encode(table))<len(s.encode(packet['plan'])):packet['plan']=table


def body_blocks(packet):
    """Topic briefs/jobs guide prose; the host retains exact approved headings."""
    for block in packet['plan']['blocks']:
        if block['id'] in packet.get('semantic_briefs',{}) or block.get('job'):
            block.pop('heading',None)


def restore_headings(value,plan):
    if not isinstance(value.get('blocks'),list):return value
    result=copy.deepcopy(value);headings={b['id']:b['heading'] for b in plan['blocks']}
    changed=False
    for block in result.get('blocks',[]):
        if isinstance(block,dict) and block.get('id') in headings and 'heading' not in block:
            block['heading']=headings[block['id']];changed=True
    if changed:result['model_result_sha256']=s.digest(value)
    return result

def budget_view(previous,snap,feedback,size,fixed,immutable):
    used={fid for b in previous['blocks'] for fid in b['fact_ids']}
    return volume.attach({'current_briefs':{k:previous[k] for k in BRIEFS if k in previous},
            'fact_bindings':[{'id':f['id'],'scope':f['scope'],**fact_limits.limits(f)} for f in snap['facts'] if f['id'] in used],
            'required_meanings':[r['text'] for r in c.plan_semantics(snap,previous) if r.get('required')],
            'budget':{'last_total_bytes':size,'fixed_rule_bytes':fixed,'limit_bytes':c.WRITER_BYTES,
                      'immutable_bytes':immutable,'prose_byte_budget':max(0,c.WRITER_BYTES-immutable),
                      'prose_character_budget':max(0,(c.WRITER_BYTES-immutable)*9//20)},**feedback},snap)
