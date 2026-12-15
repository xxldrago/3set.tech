"""Validate inputs at boundaries; these checks are not a truth or style oracle."""
from datetime import date
import re

METADATA_TARGETS={'H1':'h1','T':'title','META':'description'}
WRITER_BYTES=5000


def require(condition, message):
    if not condition:
        raise ValueError(message)


def unique(rows, key='id'):
    ids = [r[key] for r in rows]
    require(len(set(ids)) == len(ids), 'duplicate_'+key)
    return set(ids)


def validate_template(value):
    blocks = value['blocks']
    require(bool(blocks), 'empty_template')
    unique(blocks)
    for block in blocks:
        for key in ('id', 'format', 'job'):
            require(isinstance(block[key], str) and bool(block[key].strip()), 'empty_template_'+key)
        require(isinstance(block['heading'],str),'invalid_template_heading')
        require(block['format'] in ('copy', 'criteria', 'comparison', 'selection', 'links', 'compatibility', 'service'), 'invalid_format')
    layout = value.get('layout', '')
    require(not layout or layout.count('{{content}}') == 1, 'layout_needs_content_slot')
    require(not re.search(r'<\s*(script|iframe|object)|\bon\w+\s*=|javascript:', layout, re.I), 'unsafe_layout')


def validate_profile(profile, sources):
    require(bool(profile['name'].strip()), 'empty_store_name')
    for key in ('voice', 'humanization'):
        require(bool(profile['style'][key].strip()), 'style_missing_'+key)
    refs = {s['id']: s for s in sources}
    unique(sources)
    unique(profile['facts'])
    for fact in profile['facts']:
        require(fact['scope'] in ('store', 'category', 'product'), 'invalid_fact_scope')
        require(fact['kind'] in ('business', 'specification', 'general'), 'invalid_fact_kind')
        require(bool(fact['text'].strip()) and bool(fact['quote'].strip()), 'empty_fact')
        require(fact['source'] in refs, 'unknown_fact_source')
        src = refs[fact['source']]
        require(fact['quote'] in src['text'], 'quote_not_found')
        if fact['kind'] == 'general':
            require(src.get('authority') in ('manufacturer', 'specialist_primary'), 'general_claim_needs_primary_authority')
        if fact.get('valid_until'):
            date.fromisoformat(fact['valid_until'])
    for value in profile.get('templates', {}).values():
        validate_template(value)
    from . import fact_limits
    fact_limits.validate(profile['facts'],refs)


def _fact_applies(fact, task):
    if fact.get('valid_until'):
        require(fact['valid_until'] >= date.today().isoformat(), 'store_fact_expired:'+fact['id'])
    if fact['scope'] == 'store':
        return
    scope = 'product' if task['kind'] == 'product' else 'category'
    error = 'product_scope' if scope == 'product' else 'fact_scope'
    require(fact['scope'] == scope and fact['subject'] == task['subject'], error)


def _semantic_item(row):
    require(bool(row['text'].strip()), 'empty_semantic')
    require(row.get('zone', 'BODY') in ('BODY', 'TXT', 'H', 'H1', 'T', 'META', 'UI', 'A', 'MEDIA'), 'unknown_zone')
    if row.get('min_exact') is not None:
        require(isinstance(row['min_exact'], int) and row['min_exact'] >= 0, 'invalid_exact_count')


def validate_task(task, facts):
    require(task['kind'] in ('category', 'product'), 'invalid_kind')
    require(bool(task['title'].strip()) and bool(task['subject'].strip()), 'empty_task')
    require(task.get('fact_ids'), 'facts_required')
    require(set(task['fact_ids']) <= unique(facts), 'unknown_fact')
    for fact in facts:
        _fact_applies(fact, task)
    unique(task.get('semantics', []))
    for row in task.get('semantics', []):
        _semantic_item(row)


def _placement(row, semantics, blocks):
    target = row['target']
    zone = semantics[row['id']].get('zone', 'BODY')
    if zone in ('UI', 'A', 'MEDIA'):
        require(target == 'outside_scope' and bool(row.get('reason')), 'outside_scope')
    elif target == 'outside_scope':
        require(not semantics[row['id']].get('required', False) and bool(row.get('reason')), 'required_semantic_outside_scope')
    elif zone in ('BODY', 'TXT'):
        require(target in blocks, 'outside_scope: BODY needs a real block')
    elif zone == 'H':
        require(target in blocks and bool(blocks[target]['heading']), 'heading_placement')
    else:
        require(target == METADATA_TARGETS[zone], 'metadata_placement:'+row['id']+': zone '+zone+' requires '+METADATA_TARGETS[zone]+', got '+target)


def validate_plan(value, snapshot):
    validate_template(value)
    from . import volume
    volume.validate_plan(value,snapshot)
    blocks = {b['id']: b for b in value['blocks']}
    allowed_facts = {f['id'] for f in snapshot['facts']}
    for block in blocks.values():
        require(set(block.get('fact_ids', [])) <= allowed_facts, 'unknown_block_fact')
        require(bool(block.get('fact_ids')), 'block_evidence_required')
        from . import fact_limits
        require(fact_limits.closure(snapshot['facts'],block['fact_ids'])<=set(block['fact_ids']),'fact_dependency_missing:'+block['id'])
        if block['format']=='links':
            require(bool(set(block['fact_ids']) & {x['id'] for x in snapshot.get('navigation',[])}),'link_targets_required')
    template = snapshot.get('template')
    if template:
        for key in ('id', 'heading', 'format', 'job'):
            require([b[key] for b in value['blocks']] == [b[key] for b in template['blocks']], 'template_changed:'+key)
    semantics = {s['id']: s for s in snapshot['task'].get('semantics', [])}
    require(unique(value['placements']) == set(semantics), 'semantic_coverage')
    for row in value['placements']:
        _placement(row, semantics, blocks)
    _plan_briefs(value)


def validate_repack(value, previous):
    from . import volume
    volume.validate_repack(value,previous)
    require(value.get('source_facts',[])==previous.get('source_facts',[]),'repack_changed:source_facts')
    for key in ('id','heading','format','job','fact_ids'):
        require([b[key] for b in value['blocks']]==[b[key] for b in previous['blocks']],'repack_changed:'+key)
    require([(r['id'],r['target']) for r in value['placements']]==[(r['id'],r['target']) for r in previous['placements']],'repack_changed:placements')


def _plan_briefs(value):
    if 'fact_briefs' in value:_fact_briefs(value)
    if 'semantic_briefs' in value:_semantic_briefs(value)
    if 'writer_brief' in value:
        require(isinstance(value['writer_brief'],str) and bool(value['writer_brief'].strip()),'empty_writer_brief')


def _fact_briefs(value):
    used={fid for block in value['blocks'] for fid in block['fact_ids']}
    require(unique(value['fact_briefs'])==used,'fact_brief_coverage')
    for row in value['fact_briefs']:
        require(isinstance(row['text'],str) and bool(row['text'].strip()),'empty_fact_brief')


def _semantic_briefs(value):
    briefs=value['semantic_briefs'];require(isinstance(briefs,dict),'semantic_brief_type')
    expected={row['target'] for row in value['placements'] if row['target']!='outside_scope'}
    allowed=expected | set(METADATA_TARGETS.values()) | {b['id'] for b in value['blocks']}
    require(expected<=set(briefs)<=allowed,'semantic_brief_coverage: missing='+','.join(sorted(expected-set(briefs)))+'; extra='+','.join(sorted(set(briefs)-allowed)))
    for text in briefs.values():
        require(isinstance(text,str) and bool(text.strip()),'empty_semantic_brief')


def surfaces(content,snapshot=None):
    navigation={x['id']:x['label'] for x in (snapshot or {}).get('navigation',[])}
    return {'body': '\n'.join(b['text'] for b in content['blocks']),
            'fragment': '\n'.join(b['heading']+'\n'+b['text']+'\n'+'\n'.join(navigation.get(i,'') for i in b.get('link_ids',[])) for b in content['blocks']),
            'headings': '\n'.join(b['heading'] for b in content['blocks']),
            'anchors': '\n'.join(navigation.get(i,'') for b in content['blocks'] for i in b.get('link_ids',[])),
            'title': content['title'], 'description': content['description']}


def validate_content(value, snapshot, plan=None, *, editable_headings=False):
    require(bool(value['title'].strip()) and bool(value['description'].strip()), 'metadata_required')
    require(bool(value['blocks']), 'empty_content')
    unique(value['blocks'])
    _content_links(value,snapshot,plan)
    if plan:_content_structure(value,plan,editable_headings)
    for text in surfaces(value,snapshot).values():
        require(not re.search(r'<\s*[!/a-zA-Z]|\]\(\s*(https?://|javascript:)', text), 'unsafe_markup')
    for item in snapshot['task'].get('semantics', []):
        if item.get('min_exact') is None or item.get('zone') in ('UI', 'A', 'MEDIA'):
            continue
        name = {'BODY': 'fragment', 'TXT': 'body', 'H': 'headings', 'T': 'title', 'META': 'description', 'H1': None}[item.get('zone', 'BODY')]
        actual=_exact_count(item,value,snapshot,name)
        require(actual >= item['min_exact'], 'explicit_exact_count:'+item['id'])
    from . import volume
    volume.validate_content(value,snapshot)


def _exact_count(item,value,snapshot,name):
    from . import lexical
    if lexical.enabled(snapshot):return lexical.entry(item,value,snapshot)['count']
    target=surfaces(value,snapshot)[name] if name else snapshot['task']['title']
    return target.casefold().count(item['text'].casefold())


def _content_structure(value,plan,editable_headings):
    require([b['id'] for b in value['blocks']]==[b['id'] for b in plan['blocks']], 'content_structure_changed')
    actual=[b['heading'] for b in value['blocks']];expected=[b['heading'] for b in plan['blocks']]
    require(all(isinstance(x,str) for x in actual),'invalid_content_heading')
    if editable_headings:
        require([bool(x.strip()) for x in actual]==[bool(x.strip()) for x in expected],'content_structure_changed')
    else:require(actual==expected,'content_structure_changed')


def _review_claim(row, text, allowed):
    require(bool(row['quote']) and row['quote'] in text, 'claim_quote_missing')
    require(row['judgment'] in ('supported', 'unsupported'), 'invalid_claim_judgment')
    require(bool(row.get('reason')), 'claim_reason_required')
    require(set(row['fact_ids']) <= allowed, 'unknown_claim_evidence')
    require(row['judgment'] != 'supported' or bool(row['fact_ids']), 'claim_evidence_required')


def _content_links(value,snapshot,plan):
    allowed={x['id'] for x in snapshot.get('navigation',[])}
    planned={b['id']:b for b in (plan or {}).get('blocks',[])}
    for block in value['blocks']:
        ids=block.get('link_ids',[])
        require(isinstance(ids,list) and set(ids)<=allowed,'unknown_link_target')
        if planned.get(block['id'],{}).get('format')=='links':
            require(bool(ids),'link_block_not_implemented')
        else:
            require(bool(block['text'].strip()),'empty_block')


def _review_semantic(row, content, snapshot, item):
    require(row['status'] in ('covered', 'outside_scope', 'missing'), 'invalid_semantic_status')
    if row['status'] != 'covered':
        return
    _review_quote_zone(row,content,snapshot,item)
    from . import lexical
    if lexical.is_entry(snapshot,item):
        lexical.validate_witness(row,content,snapshot,item);return


def _review_quote_zone(row,content,snapshot,item):
    named = {'BODY':'fragment','TXT':'body','H':'headings','T':'title','META':'description','A':'anchors'}
    zone = item.get('zone','BODY')
    actual = snapshot['task']['title'] if zone=='H1' else surfaces(content,snapshot).get(named.get(zone,''),'')
    require(bool(row.get('quote')) and row['quote'] in actual, 'semantic_wrong_zone:'+row['id'])


def validate_raw_review(value,content,snapshot,plan=None):
    items={item['id']:item for item in plan_semantics(snapshot,plan)}
    _review_pass(value,list(items.values()))
    for row in value['semantics']:
        if row['status']=='covered' and row['id'] in items:
            _review_quote_zone(row,content,snapshot,items[row['id']])


def _review_pass(value, semantics):
    if value['verdict'] != 'pass':
        return
    require(not any(i['severity'] == 'required' for i in value['issues']), 'false_pass')
    require(all(c['judgment'] == 'supported' for c in value['claims']), 'false_pass')
    required_ids = {s['id'] for s in semantics if s.get('required') and s.get('zone', 'BODY') not in ('UI','A','MEDIA')}
    for row in value['semantics']:
        if row['id'] in required_ids:
            require(row['status'] == 'covered', 'false_pass')


def plan_semantics(snapshot, plan=None):
    """Selected export themes become obligations; original flags stay immutable."""
    targets={r['id']:r['target'] for r in (plan or {}).get('placements',[])}
    return [{**row,'required':bool(row.get('required') or
              (row.get('source_type')=='thematic_phrase' and row['id'] in targets and targets[row['id']]!='outside_scope'))}
            for row in snapshot['task'].get('semantics',[])]


def validate_review(value, content, snapshot, plan=None):
    require(value['verdict'] in ('pass', 'repair'), 'invalid_verdict')
    text = '\n'.join(surfaces(content,snapshot).values()) + '\n' + snapshot['task']['title']
    allowed = {f['id'] for f in snapshot['facts']}
    require(bool(value['claims']), 'claims_inventory_required')
    for row in value['claims']:
        _review_claim(row, text, allowed)
    semantics = plan_semantics(snapshot,plan)
    require(unique(value['semantics']) == {s['id'] for s in semantics}, 'review_semantic_coverage')
    items = {r['id']: r for r in semantics}
    for row in value['semantics']:
        _review_semantic(row, content, snapshot, items[row['id']])
    for issue in value['issues']:
        require(issue['severity'] in ('required', 'optional') and bool(issue['location']) and bool(issue['fix']), 'invalid_issue')
    _review_pass(value, semantics)


def validate_editor(value):
    require(value.get('checks') == {'facts_preserved': True, 'natural_language': True, 'useful': True}, 'editor_checks_required')
    require(isinstance(value.get('issues'), list), 'editor_issues_required')
    require(all(isinstance(i, dict) and i.get('severity') in ('required','optional') and i.get('location') and i.get('fix') for i in value['issues']), 'invalid_issue')
    require(not any(i.get('severity') == 'required' for i in value['issues']), 'editor_required_issue')
