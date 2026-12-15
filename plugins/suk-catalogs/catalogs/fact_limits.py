"""Source-bound applicability and dependencies, independent of a prose brief."""
from copy import deepcopy
from .contracts import require


def validate(facts, sources):
    ids={f['id'] for f in facts}
    for fact in facts:
        refs=fact.get('requires',[])
        require(isinstance(refs,list) and len(set(refs))==len(refs),'invalid_fact_dependencies')
        require(set(refs)<=ids-{fact['id']},'unknown_fact_dependency')
        require(isinstance(fact.get('conditions',[]),list),'invalid_fact_conditions')
        limits=list(fact.get('conditions',[]))
        if 'applies_to' in fact:limits.append(fact['applies_to'])
        for limit in limits:
            require(isinstance(limit,dict) and isinstance(limit.get('text'),str) and bool(limit['text'].strip()),'empty_fact_condition')
            require(bool(limit.get('quote')) and limit['quote'] in sources[fact['source']]['text'],'condition_quote_not_found')


def closure(facts, selected):
    by_id={f['id']:f for f in facts};used=set(selected);pending=list(selected)
    while pending:
        fid=pending.pop()
        require(fid in by_id,'unknown_fact')
        for dep in by_id[fid].get('requires',[]):
            if dep not in used:used.add(dep);pending.append(dep)
    return used


def projection(fact):
    value={k:fact[k] for k in ('id','text','scope','subject')}
    if fact.get('requires'):value['requires']=fact['requires']
    value.update(limits(fact))
    return value


def limits(fact):
    value={}
    if fact.get('applies_to'):value['applies_to']=fact['applies_to']['text'] if isinstance(fact['applies_to'],dict) else fact['applies_to']
    if fact.get('conditions'):value['conditions']=[x['text'] if isinstance(x,dict) else x for x in fact['conditions']]
    return value


def quotes(fact):
    return [fact['quote']]+[x['quote'] for x in fact.get('conditions',[])]+([fact['applies_to']['quote']] if fact.get('applies_to') else [])


def shared_projection(limits):
    """Factor exact repeated guards, never summarize their content."""
    from . import storage as s
    remaining=deepcopy(limits);groups=_repeated_guards(limits)
    for group in groups:
        for fid in group['fact_ids']:
            for key in group.keys()-{'fact_ids'}:remaining[fid].pop(key)
    plain={'fact_limits':limits} if limits else {}
    compact={'shared_fact_limits':groups} if groups else {}
    rest={fid:guards for fid,guards in remaining.items() if guards}
    if rest:compact['fact_limits']=rest
    return compact if len(s.encode(compact))<len(s.encode(plain)) else plain


def _repeated_guards(limits):
    from . import storage as s
    groups={}
    for fid,guards in limits.items():
        for key,value in guards.items():
            group=groups.setdefault((key,s.encode(value)),{'fact_ids':[],key:deepcopy(value)})
            group['fact_ids'].append(fid)
    return [group for group in groups.values() if len(group['fact_ids'])>1]
