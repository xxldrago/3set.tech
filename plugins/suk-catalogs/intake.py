#!/usr/bin/env python3
"""Optional exact canonical XLSX adapter. No parallel keyword parser."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import shutil

from catalogs import storage as s

TERM_TYPES = {'recommended_phrase','zonal_lemma','thematic_phrase'}


def load_core(path=None):
    root = Path(__file__).resolve().parent
    core = Path(path) if path else root/'vendor/seo_tz.py'
    if not core.is_file():
        raise ValueError('canonical_seo_adapter_missing: use release vendor or --core PATH')
    spec = importlib.util.spec_from_file_location('suk_catalogs_canonical_seo', core)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module, hashlib.sha256(core.read_bytes()).hexdigest()


def full_inventory(adapter, data, manifest):
    if not data.get('hydrated_from_ledgers'):
        return data['full_input_inventory']
    items, blockers = adapter._read_jsonl_records(data, manifest.parent, adapter.ITEM_LEDGER)
    if blockers:
        raise ValueError('canonical_intake_blocked:'+','.join(blockers))
    return [{**item, **item.get('attributes', {})} for item in items]


def ingest(paths, output, core=None):
    output = Path(output)
    if output.exists():
        raise ValueError('intake_output_exists: preserve original bundle')
    adapter, code_sha = load_core(core)
    output.mkdir(parents=True)
    originals = []
    for index, path in enumerate(map(Path,paths), 1):
        target = output/(str(index)+'-'+path.name)
        shutil.copyfile(path,target)
        originals.append({'file':target.name,'sha256':hashlib.sha256(target.read_bytes()).hexdigest()})
    manifest = output/'seo-manifest.json'
    adapter.import_seomeat_tz([output/r['file'] for r in originals],output_manifest=manifest)
    data = adapter.load_seomeat_tz_bundle(manifest)
    if data.get('blockers'):
        raise ValueError('canonical_intake_blocked:'+','.join(data['blockers']))
    inventory = full_inventory(adapter, data, manifest)
    semantics = []
    for item in inventory:
        if item['item_type'] in TERM_TYPES:
            semantics.append({'id':item['item_id'],'text':item['text'],
                              'zone':item.get('zone') or 'BODY','required':item.get('required') is True,
                              'source_type':item['item_type'],'source_priority':item.get('priority'),
                              'raw_delta':item.get('raw_delta')})
    result = {'semantics':semantics,'intake_context':inventory,
              'seo_manifest':str(manifest.resolve()),'originals':originals,
              'adapter_sha256':code_sha,'interpretation':'Export themes are candidates, not automatic duties. Preserve explicit required flags. Architect accounts for every ID, excludes irrelevant candidates with reasons and commits selected thematic meanings. Lexical deltas are not exact-match quotas. Select one source_row_id before init: positive H/TXT character raw_delta becomes a separate visible-length minimum; nonpositive H is discretionary.'}
    s.put(output/'task-semantics.json',result)
    return result


def main():
    p=argparse.ArgumentParser();p.add_argument('--source',action='append',required=True)
    p.add_argument('--output',required=True);p.add_argument('--core');a=p.parse_args()
    try:
        result=ingest(a.source,a.output,a.core)
    except (ValueError,OSError,ImportError) as error:
        print(json.dumps({'error':str(error)}));return 2
    print(json.dumps({'semantic_items':len(result['semantics']),'context_items':len(result['intake_context']),
                      'task_patch':str(Path(a.output).resolve()/'task-semantics.json')}));return 0


if __name__=='__main__':
    raise SystemExit(main())
