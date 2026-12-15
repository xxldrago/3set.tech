"""Four category stages, one product stage. No network or models on import."""
import copy
from datetime import datetime, timezone
import hashlib
from html import escape
from pathlib import Path

from . import contracts as c
from . import storage as s
from . import render
from . import navigation
from . import evidence
from . import fact_limits,lexical
from . import packets
from . import volume
from . import review_transport

PROMPTS = Path(__file__).resolve().parents[1]/'prompts'
STAGES = ('plan', 'write', 'factcheck', 'edit')
FINAL_STAGES = ('plan', 'write', 'edit', 'factcheck')
WRITER_BYTES = c.WRITER_BYTES


def learn(cache, url, profile, sources):
    c.validate_profile(profile, sources)
    value = {'schema': 1, 'store': s.store_key(url), 'url': url,
             'profile': copy.deepcopy(profile), 'sources': copy.deepcopy(sources)}
    def preserve_templates(previous):
        if previous:
            templates = previous['profile'].get('templates', {})
            value['profile']['templates'] = {**templates, **profile.get('templates', {})}
        return value
    return s.update_store(cache, url, preserve_templates)


def bind(project, cache, url):
    s.current(cache, url)
    target = Path(project)/'.suk-catalogs/project.json'
    with s.locked(target.parent):
        if target.exists():
            c.require(s.read(target)['store'] == s.store_key(url), 'project_store_mismatch')
        s.put(target, {'store': s.store_key(url), 'url': url, 'cache': str(Path(cache).resolve())})


def template(cache, url, key, value):
    c.validate_template(value)
    def apply(store):
        c.require(store is not None, 'store_learning_required')
        store['profile'].setdefault('templates', {})[key] = copy.deepcopy(value)
        return store
    return s.update_store(cache, url, apply)


def product_data(cache,url,subject,facts,sources):
    """Import exact new SKU evidence without another store/style model call."""
    c.require(bool(facts),'facts_required')
    c.require(all(f['scope']=='product' and f['subject']==subject for f in facts),'product_scope')
    def apply(store):
        c.require(store is not None,'store_learning_required')
        old={x['id']:x for x in store['sources']}
        for source in sources:
            c.require(source['id'] not in old or old[source['id']]==source,'source_id_collision: use a new SHA-suffixed source id')
            old[source['id']]=source
        retained=[f for f in store['profile']['facts'] if not (f['scope']=='product' and f['subject']==subject)]
        store['profile']['facts']=retained+copy.deepcopy(facts)
        store['sources']=list(old.values())
        c.validate_profile(store['profile'],store['sources'])
        return store
    return s.update_store(cache,url,apply)


def _select_template(profile, task):
    key = task.get('page_type', task['kind'])+':'+task.get('template', 'default')
    value = profile.get('templates', {}).get(key)
    c.require(value is not None or 'template' not in task, 'template_missing:'+key)
    return value


def start(run, cache, url, task, project=None):
    if project:
        binding = s.read(Path(project)/'.suk-catalogs/project.json')
        c.require(binding['store'] == s.store_key(url), 'project_store_mismatch')
        c.require(Path(binding['cache']).resolve() == Path(cache).resolve(), 'project_cache_mismatch')
    store = s.current(cache, url)
    selected=fact_limits.closure(store['profile']['facts'],task.get('fact_ids',[]))
    facts = [f for f in store['profile']['facts'] if f['id'] in selected]
    c.validate_task(task, facts)
    snapshot = {'task': copy.deepcopy(task), 'store_revision': s.digest(store), 'store_url':url,
                'style': store['profile']['style'], 'name': store['profile']['name'],
                'facts': facts, 'sources': store['sources'],
                'navigation': navigation.collect(facts,store['sources'],url),
                'template': _select_template(store['profile'], task)}
    snapshot['lexical_policy']=lexical.POLICY
    if task['kind']=='category':
        flow=task.get('category_flow','edit_then_factcheck')
        c.require(flow in ('edit_then_factcheck','draft_factcheck_edit'),'invalid_category_flow')
        snapshot['category_flow']=flow
    zone_volume=volume.compile(task)
    if zone_volume:snapshot['zone_volume']=zone_volume
    volume.validate_template(snapshot)
    instructions=PROMPTS/'worker.md'
    snapshot['worker_instructions']=instructions.read_text() if instructions.is_file() else ''
    run = Path(run).resolve()
    with s.locked(run):
        c.require(not (run/'state.json').exists(), 'run_already_exists')
        s.put(run/'snapshot.json', snapshot)
        s.put(run/'state.json', {'schema': 1, 'status': 'running',
              'stage': 'plan' if task['kind'] == 'category' else 'product',
              'snapshot_sha256': s.digest(snapshot), 'attempts': [], 'accepted': {},
              'repairs': 0, 'retries': 0, 'packet_history': [], 'prepared': None,
              'created_at': datetime.now(timezone.utc).isoformat()})
    return run


def _load(run):
    run = Path(run)
    state = s.read(run/'state.json')
    snap = s.read(run/'snapshot.json')
    c.require(s.digest(snap) == state['snapshot_sha256'], 'snapshot_changed')
    return state, snap


def _result(run, state, stage):
    ref = state['accepted'][stage]
    value = s.read(Path(run)/ref['path'])
    c.require(s.digest(value) == ref['sha256'], 'result_changed:'+stage)
    return value


def _compact(snapshot):
    task = snapshot['task']
    return lexical.attach(volume.attach({'task': {k: task[k] for k in ('title', 'subject', 'request')},
            'style': {k:snapshot['style'][k] for k in ('voice','humanization')},
            'facts': [fact_limits.projection(f) for f in snapshot['facts']]},snapshot),snapshot)


def _plan_snapshot(snap,plan):
    """Run-local source additions are proof-bound to the immutable captures."""
    extra=plan.get('source_facts',[])
    if not extra:return snap
    c.require(isinstance(extra,list),'source_facts_type')
    for fact in extra:
        c.require(bool(fact.get('applies_to')),'source_fact_applicability_required')
        c._fact_applies(fact,snap['task'])
    facts=snap['facts']+extra
    c.validate_profile({'name':snap['name'],'style':snap['style'],'facts':facts},snap['sources'])
    return {**snap,'facts':facts,'navigation':navigation.collect(facts,snap['sources'],snap.get('store_url',snap['sources'][0]['url']))}


def _payload(run, state, snap):
    stage = state['stage']
    if stage=='repack' or state.get('budget_plan'):
        return _budget_payload(run,state,snap)
    if stage=='plan':
        return _planning_payload(run,state,snap)
    snap=_content_snapshot(run,state,snap)
    if stage in ('factcheck','edit'):
        return _review_payload(run,state,snap)
    value = _compact(snap)
    if snap.get('navigation'):
        value['navigation']=snap['navigation']
    if stage == 'product':
        value.update(semantics=snap['task'].get('semantics', []), template=snap['template'])
    else:
        plan = _result(run, state, 'plan')
        value['plan'] = plan
        value['semantics'] = c.plan_semantics(snap,plan)
        _writer_view(value, plan, snap)
    _feedback(value,state,stage,run)
    return value


def _review_payload(run,state,snap):
    plan=_result(run,state,'plan')
    content=_review_content(run,state,snap)
    value=packets.review_view(snap,plan,content)
    visible=c.surfaces(value['content'],snap)
    value['published_surfaces']={'h1':snap['task']['title'],'headings':visible['headings'],'anchors':visible['anchors']}
    if state['stage']=='factcheck':
        if lexical.enabled(snap):value['literal_audit']=lexical.audit(snap,plan,content)
        value=review_transport.packet(value)
    if state['stage']=='edit':
        review=_editor_review(run,state)
        value=packets.editor_evidence(value,snap,plan,review)
        if _final_flow(snap):value=packets.editor_intents(value,snap,plan)
        value['heading_policy']='editable_preserve_presence' if _editable_headings(state,snap) else 'locked'
        value['factcheck']=packets.editor_feedback(review)
    if state['stage']=='edit' and state.get('edit_history') and not _final_flow(snap):
        value['rejected_edit']=s.read(Path(run)/state['edit_history'][-1]['result']['path'])
    _feedback(value,state,state['stage'],run)
    return lexical.attach(value,snap)


def _final_flow(snap):return snap.get('category_flow')=='edit_then_factcheck'


def _editable_headings(state,snap):
    return state['stage']=='edit' and _final_flow(snap) and not snap.get('template')


def _review_content(run,state,snap):
    if _final_flow(snap):
        if state['stage']=='factcheck':return _result(run,state,'edit')
        if state.get('edit_history'):
            return _result(run,{'accepted':{'edit':state['edit_history'][-1]['result']}},'edit')
    return _result(run,state,'write')


def _editor_review(run,state):
    if 'factcheck' in state['accepted']:return _result(run,state,'factcheck')
    if state.get('review_history'):
        return _result(run,{'accepted':{'factcheck':state['review_history'][-1]}},'factcheck')
    return {'verdict':'pending_independent_final_check','claims':[],'semantics':[],'issues':[]}


def _budget_previous(run,state):
    ref=state.get('budget_revision') or state.get('budget_plan')
    if not ref:return _result(run,state,'plan')
    path=Path(run)/ref['path']
    c.require(hashlib.sha256(path.read_bytes()).hexdigest()==ref['sha256'],'budget_candidate_changed')
    _,snap=_load(run)
    return packets.complete_plan(s.read(path),snap)


def _budget_payload(run,state,snap):
    previous=_budget_previous(run,state);active=_plan_snapshot(snap,previous)
    feedback=_writer_feedback(state)
    if state.get('contract_fix'):feedback['contract_fix']=state['contract_fix']
    fixed=len((PROMPTS/'write.md').read_bytes())+len(snap.get('worker_instructions','').encode())
    immutable=_planned_writer_bytes(packets.blank_briefs(previous),snap,_writer_feedback(state))
    return packets.budget_view(previous,active,feedback,_planned_writer_bytes(previous,snap,_writer_feedback(state)),fixed,immutable)


def _content_snapshot(run,state,snap):
    if state['stage']=='product':return snap
    return _plan_snapshot(snap,_result(run,state,'plan'))


def _planning_payload(run,state,snap):
    value={'task':_planning_task(snap),'style':snap['style'],'facts':_compact(snap)['facts'],
           'template':snap['template'],'navigation':snap.get('navigation',[]),
           'placement_contract':{'BODY/TXT':'created block id','H':'created block id with heading',
                                **c.METADATA_TARGETS,'UI/A/MEDIA':'outside_scope'}}
    value['source_context']=evidence.planning_context(snap['sources'],packets.planning_rows(snap))
    value['writer_budget']={'limit_bytes':WRITER_BYTES,
        'fixed_rule_bytes':len((PROMPTS/'write.md').read_bytes())+len(snap.get('worker_instructions','').encode()),
        'fact_guard_bytes':{f['id']:len(s.encode(fact_limits.limits(f))) for f in snap['facts']}}
    _feedback(value,state,state['stage'],run)
    return lexical.attach(volume.attach(value,snap),snap)


def _planning_task(snap):
    task=copy.deepcopy(snap['task'])
    task.pop('original_request',None)
    semantic_ids={row['id'] for row in task.get('semantics',[])}
    task['outside_fragment']={zone:sum(r.get('zone')==zone for r in task.get('semantics',[]))
                              for zone in sorted(packets.EXTERNAL) if any(r.get('zone')==zone for r in task.get('semantics',[]))}
    task['semantics']=packets.planning_rows(snap)
    if 'intake_context' in task:
        task['intake_context']=[{k:row[k] for k in ('item_id','item_type','text','priority','raw_delta','attributes') if k in row}
                                for row in task['intake_context'] if row['item_id'] not in semantic_ids]
    return task


def _feedback(value,state,stage,run=None):
    if stage=='write':_writer_fix(value,state)
    if state.get('contract_fix'):
        value['contract_fix'] = state['contract_fix']
        if stage in ('plan','repack') and run and state.get('rejected'):
            value['rejected_plan']=(Path(run)/state['rejected'][-1]['path']).read_text()


def _writer_fix(value,state):
    if state.get('repair_issues'):
        value['repair_issues'] = [{'fix':issue['fix']} for issue in state['repair_issues'] if issue['severity']=='required']
    if state.get('writer_contract_fix'):value['contract_fix']=state['writer_contract_fix']


def _writer_view(value, plan, snap):
    value['plan'] = {'blocks': [{k: b[k] for k in ('id', 'heading', 'format', 'job', 'fact_ids')} for b in plan['blocks']]}
    volume.copy_budgets(value,plan)
    placements = {r['id']: r['target'] for r in plan['placements']}
    value['semantics'] = [{**_writer_term(x),'where': placements[x['id']]} for x in c.plan_semantics(snap,plan)
                          if placements[x['id']] != 'outside_scope']
    _writer_sources(value,plan)
    if 'fact_briefs' in plan:
        _processed_writer_facts(value,plan)
    if 'semantic_briefs' in plan:
        _processed_writer_meanings(value,plan,snap)
    elif 'fact_briefs' in plan:
        _group_writer_semantics(value,plan,snap)
    if 'writer_brief' in plan:
        _processed_writer_brief(value,plan,snap)
        packets.body_blocks(value)
    packets.compact_blocks(value)


def _writer_sources(value,plan):
    used={fid for b in plan['blocks'] for fid in b.get('fact_ids',[])}
    value['facts']=[f for f in value['facts'] if f['id'] in used]
    if value.get('navigation'):
        value['navigation']=[{k:link[k] for k in ('id','label')} for link in value['navigation']
                             if link.get('fact_id',link['id']) in used]


def _writer_term(row):
    value={k:row[k] for k in ('text','min_exact') if k in row}
    if row.get('required'):value['required']=True
    return value


def _processed_writer_brief(value,plan,snap):
    value['task']={'title':snap['task']['title'],'store':snap['name'],'brief':plan['writer_brief']}
    value.pop('style',None)
    if not snap.get('template'):
        for block in value['plan']['blocks']:
            if block['id'] in value.get('semantic_briefs',{}):block.pop('job',None)


def _processed_writer_meanings(value,plan,snap):
    value.pop('semantics',None)
    value['semantic_briefs']={target:text for target,text in plan['semantic_briefs'].items() if target!='h1'}
    targets={row['id']:row['target'] for row in plan['placements']}
    _writer_requirements(value,plan,snap,targets)
    exact=[{'text':row['text'],'min_exact':row['min_exact'],'where':targets[row['id']],
            'zone':row.get('zone','BODY')} for row in snap['task'].get('semantics',[]) if 'min_exact' in row]
    if exact:value['exact_terms']=exact


def _writer_requirements(value,plan,snap,targets):
    for row in c.plan_semantics(snap,plan):
        target=targets[row['id']]
        if not row.get('required') or target in ('outside_scope','h1'):continue
        if lexical.is_entry(snap,row):
            texts=value.setdefault('required_entries',{}).setdefault(target,{}).setdefault(row.get('zone','BODY'),[])
        else:texts=value.setdefault('required_meanings',{}).setdefault(target,[])
        if row['text'] not in texts:texts.append(row['text'])


def _processed_writer_facts(value,plan):
    briefs={row['id']:row['text'] for row in plan['fact_briefs']}
    aliases={row['id']:'f'+str(i+1) for i,row in enumerate(value['facts'])}
    groups={}
    limits={aliases[row['id']]:fact_limits.limits(row) for row in value['facts'] if fact_limits.limits(row)}
    value.update(fact_limits.shared_projection(limits))
    dependencies={aliases[row['id']]:[aliases[d] for d in row['requires']] for row in value['facts'] if row.get('requires')}
    if dependencies:value['fact_dependencies']=dependencies
    for row in value.pop('facts'):
        groups.setdefault(row['scope'],{})[aliases[row['id']]]=briefs[row['id']]
    value['facts_by_scope']=groups
    for block in value['plan']['blocks']:
        block['fact_ids']=[aliases[fid] for fid in block['fact_ids']]


def _group_writer_semantics(value,plan,snap):
    targets={row['id']:row['target'] for row in plan['placements']}
    groups={}
    for row in c.plan_semantics(snap,plan):
        where=targets[row['id']]
        if where=='outside_scope':continue
        term=_writer_term(row)
        if set(term)=={'text'}:term=term['text']
        groups.setdefault(where,{}).setdefault(row.get('zone','BODY'),[]).append(term)
    if len(s.encode(groups))<len(s.encode(value['semantics'])):
        value.pop('semantics');value['semantic_groups']=groups


def _planned_writer_payload(value,snap):
    snap=_plan_snapshot(snap,value)
    packet=_compact(snap)
    if snap.get('navigation'):packet['navigation']=snap['navigation']
    _writer_view(packet,value,snap)
    return packet


def _planned_writer_bytes(value,snap,feedback=None):
    packet=_planned_writer_payload(value,snap)
    if feedback:_feedback(packet,feedback,'write')
    prompt=(PROMPTS/'write.md').read_bytes()+b'\nINPUT_JSON\n'+s.encode(packet)
    return len(prompt)+len(snap.get('worker_instructions','').encode('utf-8'))


def _check_plan_budget(value,snap,feedback=None):
    size=_planned_writer_bytes(value,snap,feedback)
    if size<=WRITER_BYTES:return
    immutable=_planned_writer_bytes(packets.blank_briefs(value),snap,feedback)
    c.require(immutable<=WRITER_BYTES,'plan_writer_immutable_too_large:'+str(immutable)+'; revise block/fact selection before acceptance; keep H/TXT, required meanings, source conditions and dependencies')
    parts=','.join(k+'='+str(len(s.encode(v))) for k,v in _planned_writer_payload(value,snap).items())
    raise ValueError('plan_writer_packet_too_large:'+str(size)+'; '+parts+'; compact writer_brief, facts and meaning summaries; preserve required intents and conditions')


def prepare(run):
    run = Path(run)
    with s.locked(run):
        state, snapshot = _load(run)
        c.require(state['status'] == 'running', state['status'])
        if state.get('prepared'):
            ref = state['prepared']
            c.require(hashlib.sha256((run/ref['path']).read_bytes()).hexdigest() == ref['sha256'], 'packet_changed')
            if ref.get('instructions_sha256'):
                c.require(hashlib.sha256((run/'packets/worker-instructions.txt').read_bytes()).hexdigest()==ref['instructions_sha256'],'worker_instructions_changed')
            return _packet_reference(run,state['stage'],ref)
        stage = state['stage']
        role='budget' if stage=='repack' or state.get('budget_plan') else stage
        prompt = (PROMPTS/(role+'.md')).read_text(encoding='utf-8')+'\nINPUT_JSON\n'+s.encode(_payload(run, state, snapshot)).decode()
        data = prompt.encode('utf-8')
        instructions=snapshot.get('worker_instructions','').encode('utf-8')
        total=len(data)+len(instructions)
        if stage in ('write', 'product'):
            c.require(total <= WRITER_BYTES, 'writer_packet_too_large:'+str(total)+'; shorten processed facts/plan or split task, never truncate')
        path = Path('packets')/(stage+'-'+str(len(state['packet_history'])+1)+'.txt')
        (run/path).parent.mkdir(exist_ok=True)
        (run/path).write_bytes(data)
        base=run/'packets/worker-instructions.txt'
        if base.exists():
            c.require(base.read_bytes()==instructions,'worker_instructions_changed')
        else:
            base.write_bytes(instructions)
        state['prepared'] = {'path': str(path), 'sha256': hashlib.sha256(data).hexdigest(), 'bytes': total,
                             'instructions_sha256':hashlib.sha256(instructions).hexdigest(),'instructions_bytes':len(instructions)}
        state['packet_history'].append({'stage': stage, **state['prepared']})
        s.put(run/'state.json', state)
        return _packet_reference(run,stage,state['prepared'])


def _packet_reference(run,stage,ref):
    value={'stage':stage,'prompt_path':str(run/ref['path']),'bytes':ref['bytes']}
    if ref.get('instructions_sha256'):
        value.update(instructions_path=str(run/'packets/worker-instructions.txt'),
                     instructions_bytes=ref['instructions_bytes'],instructions_sha256=ref['instructions_sha256'])
    return value


def _validate_result(value, run, state, snap):
    stage = state['stage']
    if 'stop' in value:
        reason = value['stop'].get('reason') if isinstance(value['stop'], dict) else value['stop']
        c.require(isinstance(reason, str) and bool(reason.strip()), 'empty_stop')
        return
    if stage in ('plan','repack'):
        _validate_plan_result(value,run,state,snap)
    elif stage == 'factcheck':
        plan=_result(run,state,'plan')
        c.validate_review(value, _review_content(run,state,snap), _plan_snapshot(snap,plan),plan)
    else:
        _validate_copy_result(value,run,state,snap)


def _validate_plan_result(value,run,state,snap):
    c.validate_plan(value,_plan_snapshot(snap,value))
    repack=state['stage']=='repack'
    if repack:c.validate_repack(value,_result(run,state,'plan'))
    if state.get('budget_plan'):c.validate_repack(value,_budget_previous(run,state))
    if repack or {'fact_briefs','semantic_briefs','writer_brief'} & value.keys():
        _check_plan_budget(value,snap,_writer_feedback(state) if repack else None)


def _validate_copy_result(value,run,state,snap):
    stage=state['stage']
    plan = _result(run, state, 'plan') if stage != 'product' else snap.get('template')
    if stage!='product':snap=_plan_snapshot(snap,plan)
    c.validate_content(value, snap, plan,editable_headings=_editable_headings(state,snap))
    if stage in ('edit', 'product'):
        c.validate_editor(value)
    if stage=='edit':
        old=_result(run,state,'write')
        c.require([b.get('link_ids',[]) for b in value['blocks']]==[b.get('link_ids',[]) for b in old['blocks']],
                  'editor_navigation_changed')
    if stage == 'product':
        c.validate_review({**value, 'verdict': 'pass'}, value, snap)

def _next(value, state, snap):
    stage = state['stage']
    if value.get('stop') or (stage == 'factcheck' and value['verdict'] == 'repair'):
        state['status'] = 'blocked'
        state['blocker'] = value.get('stop') or value['issues']
    else:_advance_stage(stage,state,snap)
    state['prepared'] = None
    state.pop('contract_fix',None)
    if not value.get('stop'):
        state.pop('budget_plan',None)
        state.pop('budget_revision',None)
    if stage=='write':state.pop('writer_contract_fix',None)


def _advance_stage(stage,state,snap):
    flow=FINAL_STAGES if _final_flow(snap) else STAGES
    if stage in ('product',flow[-1]):state['status']='ready'
    elif stage=='repack':state['stage']='write'
    else:state['stage']=flow[flow.index(stage)+1]
    state.pop('blocker',None)


def accept(run, value, stage=None):
    c.require(isinstance(value,dict),'result_object_required')
    run = Path(run)
    prepare_state, _ = _load(run)
    requested = stage or prepare_state['stage']
    if requested in prepare_state['accepted'] and (requested != prepare_state['stage'] or prepare_state['status'] != 'running'):
        ref = prepare_state['accepted'][requested]
        saved=_result(run,prepare_state,requested)
        c.require(s.digest(value) in (ref['sha256'],saved.get('model_result_sha256')), 'already_accepted')
        return status(run)
    prepare(run)
    with s.locked(run):
        state, snap = _load(run)
        c.require(requested == state['stage'], 'wrong_stage')
        ref = state['prepared']
        c.require(hashlib.sha256((run/ref['path']).read_bytes()).hexdigest() == ref['sha256'], 'packet_changed')
        value=_normalize_result(value,run,state,snap)
        _validate_result(value, run, state, snap)
        path = Path('results')/(str(len(state['attempts'])+1).zfill(2)+'-'+requested+'.json')
        s.put(run/path, value)
        ref = {'path': str(path), 'sha256': s.digest(value), 'packet_sha256': ref['sha256']}
        state['attempts'].append({'stage': requested, **ref})
        state['accepted'][requested] = ref
        if requested=='repack' and not value.get('stop'):
            state.setdefault('plan_history',[]).append(state['accepted']['plan'])
            state['accepted']['plan']=ref
            state['repacks']=state.get('repacks',0)+1
        _next(value, state, snap)
        if state['status'] == 'ready':
            _deliver(run, _result(run,state,'edit') if _final_flow(snap) else value, snap, state)
        s.put(run/'state.json', state)
        return state


def repair(run):
    run = Path(run)
    with s.locked(run):
        state, snap = _load(run)
        c.require(state['status'] == 'blocked' and state['stage'] == 'factcheck', 'repair_requires_factcheck_block')
        c.require(state['repairs']+state['retries'] < 3, 'repair_limit')
        state['repair_issues'] = _result(run, state, 'factcheck')['issues']
        if _final_flow(snap):
            state.setdefault('review_history',[]).append(state['accepted'].pop('factcheck'))
            state.setdefault('edit_history',[]).append({'result':state['accepted'].pop('edit')})
            state.update(status='running',stage='edit',prepared=None,repairs=state['repairs']+1)
            state.pop('blocker',None);s.put(run/'state.json',state)
            return state
        for stage in ('write', 'factcheck', 'edit'):
            state['accepted'].pop(stage, None)
        state.update(status='running', stage='write', prepared=None, repairs=state['repairs']+1)
        _route_writer_budget(run,state)
        s.put(run/'state.json', state)
    return state


def _normalize_result(value,run,state,snap):
    if value.get('stop'):return value
    if state['stage']=='write':return packets.restore_headings(value,_result(run,state,'plan'))
    if state['stage']=='factcheck':
        plan=_result(run,state,'plan');content=_review_content(run,state,snap)
        rows=packets.review_view(snap,plan,content)['semantics']
        expanded=review_transport.expand(value,rows)
        result=packets.complete_review(expanded,snap,plan,content,raw=value)
        if _final_flow(snap):result['reviewed_content_sha256']=s.digest(content)
        return result
    if state['stage']=='repack' or state.get('budget_plan'):
        return packets.complete_budget(value,_budget_previous(run,state))
    if state['stage']=='plan':return packets.complete_plan(value,snap)
    return value


def retry(run, failed_result, reason):
    """Explicit same-stage contract correction; retain exact first bytes."""
    run = Path(run)
    with s.locked(run):
        state, snap = _load(run)
        c.require(state['repairs']+state['retries'] < 3, 'repair_limit')
        c.require(bool(reason.strip()) and len(reason.encode()) <= 600, 'retry_reason_size')
        _resume_plan_stop(run,state,failed_result)
        _resume_final_edit(run,state,failed_result,snap)
        c.require(state['status'] == 'running' and bool(state['prepared']), 'retry_requires_prepared_stage')
        path = run/'rejected'/('response-'+str(state['retries']+1)+'.txt')
        path.parent.mkdir(exist_ok=True)
        path.write_bytes(Path(failed_result).read_bytes())
        state.setdefault('rejected',[]).append({'path':str(path.relative_to(run)),
            'sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'packet':state['prepared'],'reason':reason})
        _mark_budget_retry(state,snap,path)
        state.update(prepared=None,retries=state['retries']+1)
        if state['stage']=='write':
            state['writer_contract_fix']=reason
            _route_writer_budget(run,state)
        else:state['contract_fix']=reason
        s.put(run/'state.json',state)
    return state


def _resume_final_edit(run,state,failed_result,snap):
    if state['status']!='ready':return
    if state['stage']!='edit' and not _final_flow(snap):return
    status(run)
    ref=state['accepted']['edit']
    c.require(s.digest(s.read(failed_result))==ref['sha256'],'final_retry_mismatch')
    folder=Path('delivery-history')/ref['sha256']
    _preserve_delivery(run,folder)
    state.setdefault('edit_history',[]).append({'result':ref,'delivery':str(folder)})
    state['accepted'].pop('edit')
    if _final_flow(snap):state.setdefault('review_history',[]).append(state['accepted'].pop('factcheck'))
    previous=next(p for p in reversed(state['packet_history']) if p['stage']=='edit')
    state.update(status='running',stage='edit',prepared=previous)


def _preserve_delivery(run,folder):
    for source in (run/'delivery').iterdir():
        target=run/folder/source.name
        if target.exists():c.require(target.read_bytes()==source.read_bytes(),'delivery_history_changed')
        else:
            target.parent.mkdir(parents=True,exist_ok=True)
            target.write_bytes(source.read_bytes())


def _mark_budget_retry(state,snap,path):
    if state['stage'] not in ('plan','repack'):return
    try:
        value,feedback,previous=_budget_retry_value(state,snap,path)
        if _planned_writer_bytes(value,snap,feedback)<=WRITER_BYTES:return
        if _planned_writer_bytes(packets.blank_briefs(value),snap,feedback)>WRITER_BYTES:return
        if previous:
            target=path.with_name(path.stem+'-budget.json');s.put(target,value)
            state['budget_revision']={'path':str(target.relative_to(path.parent.parent)),
                                      'sha256':hashlib.sha256(target.read_bytes()).hexdigest()}
        else:state['budget_plan']=state['rejected'][-1]
    except (ValueError,KeyError,TypeError):return


def _budget_retry_value(state,snap,path):
    previous=_budget_previous(path.parent.parent,state) if state.get('budget_plan') or state['stage']=='repack' else None
    value=packets.complete_budget(s.read(path),previous) if previous else packets.complete_plan(s.read(path),snap)
    c.validate_plan(value,_plan_snapshot(snap,value))
    if previous:c.validate_repack(value,previous)
    feedback=_writer_feedback(state) if state['stage']=='repack' else None
    return value,feedback,previous


def _resume_plan_stop(run,state,failed_result):
    if state['status']!='blocked' or state['stage']!='plan':return
    old=_result(run,state,'plan')
    c.require(bool(old.get('stop')) and s.digest(s.read(failed_result))==s.digest(old),'retry_stop_mismatch')
    ref=state['accepted'].pop('plan')
    state.setdefault('stop_history',[]).append(ref)
    state.update(status='running',prepared=state['packet_history'][-1])
    state.pop('blocker',None)


def _writer_feedback(state):
    return {k:state[k] for k in ('repair_issues','writer_contract_fix') if k in state}


def _route_writer_budget(run,state):
    _,snap=_load(run)
    plan=_result(run,state,'plan');feedback=_writer_feedback(state)
    size=_planned_writer_bytes(plan,snap,feedback)
    if size>WRITER_BYTES:
        state.update(stage='repack',budget_overflow={'bytes':size,'limit':WRITER_BYTES})
        immutable=_planned_writer_bytes(packets.blank_briefs(plan),snap,feedback)
        if immutable>WRITER_BYTES:
            state.update(status='blocked',blocker='immutable_writer_packet_too_large:'+str(immutable)+'; cannot compress without changing accepted duties')


def _deliver(run, value, snap, state):
    if snap['task']['kind']=='category':snap=_plan_snapshot(snap,_result(run,state,'plan'))
    folder = run/'delivery'
    folder.mkdir(exist_ok=True)
    fragment = ''.join(render.block(b,snap.get('navigation',[])) for b in value['blocks'])
    layout = (snap.get('template') or {}).get('layout', '{{content}}')
    style = '<style>body{font:17px/1.6 system-ui;color:#202735;margin:0}main{max-width:840px;padding:24px;margin:auto}h1{font-size:clamp(26px,5vw,38px)}h2{font-size:23px;margin-top:1.6em}.table-scroll{overflow-x:auto}table{border-collapse:collapse;width:100%}td,th{padding:12px;text-align:left;border-bottom:1px solid #dde2e8}p{overflow-wrap:anywhere}</style>'
    html = '<!doctype html><html lang="ru"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>'+escape(value['title'])+'</title><meta name="description" content="'+escape(value['description'], quote=True)+'">'+style+'<body><main><h1>'+escape(snap['task']['title'])+'</h1>'+layout.replace('{{content}}', fragment)+'</main></body></html>'
    (folder/'content.html').write_text(html, encoding='utf-8')
    (folder/'content.md').write_text(render.markdown(value['blocks'],snap.get('navigation',[])), encoding='utf-8')
    s.put(folder/'seo.json', {k: value[k] for k in ('title', 'description')})
    receipt={'status': 'ready', 'quality': 'model_checked_not_human_approval',
          'factcheck_mode': 'independent_before_edit_with_editor_final_fact_closure' if snap['task']['kind'] == 'category' else 'single_worker_self_check',
          'snapshot_sha256': state['snapshot_sha256'], 'result_sha256': s.digest(value),
          'files': {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(folder.iterdir()) if p.name != 'receipt.json'}}
    if _final_flow(snap):
        qa=_result(run,state,'factcheck')
        c.require(qa.get('reviewed_content_sha256')==s.digest(value),'final_review_content_changed')
        receipt.update(factcheck_mode='independent_final_after_edit',factcheck_result_sha256=state['accepted']['factcheck']['sha256'],reviewed_content_sha256=s.digest(value))
    if snap.get('zone_volume'):receipt['zone_volume']=volume.assess(snap,value)
    s.put(folder/'receipt.json',receipt)
    state['delivery_receipt_sha256'] = s.digest(s.read(folder/'receipt.json'))


def status(run):
    state, snap = _load(Path(run))
    for stage in state['accepted']:
        _result(run,state,stage)
    if state['status'] == 'ready':
        if _final_flow(snap):
            qa=_result(run,state,'factcheck')
            c.require(qa.get('reviewed_content_sha256')==s.digest(_result(run,state,'edit')),'final_review_content_changed')
        receipt = s.read(Path(run)/'delivery/receipt.json')
        c.require(s.digest(receipt) == state['delivery_receipt_sha256'], 'delivery_changed:receipt')
        for name,expected in receipt['files'].items():
            path = Path(run)/'delivery'/name
            c.require(hashlib.sha256(path.read_bytes()).hexdigest() == expected, 'delivery_changed:'+name)
    return state
