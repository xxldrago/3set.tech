#!/usr/bin/env python3
"""Explicit local operations. This CLI never starts models or fetches pages."""
import argparse
import json
from pathlib import Path
import sys

from catalogs import VERSION
from catalogs import storage as s
from catalogs import workflow as w


def parser():
    p = argparse.ArgumentParser(description='SUK Catalogs '+VERSION+': learning, templates, category, product')
    commands = p.add_subparsers(dest='command', required=True)
    for name in ('learn', 'template', 'bind', 'init', 'show'):
        q = commands.add_parser(name)
        q.add_argument('--cache', required=True)
        q.add_argument('--store', required=True)
        if name == 'learn':
            q.add_argument('--profile', required=True)
            q.add_argument('--sources', required=True)
        if name == 'template':
            q.add_argument('--key', required=True)
            q.add_argument('--file', required=True)
        if name == 'bind':
            q.add_argument('--project', required=True)
        if name == 'init':
            q.add_argument('--task', required=True)
            q.add_argument('--run', required=True)
            q.add_argument('--project')
    for name in ('prepare', 'accept', 'repair', 'status'):
        q = commands.add_parser(name)
        q.add_argument('--run', required=True)
        if name == 'accept':
            q.add_argument('--result', required=True)
            q.add_argument('--stage', required=True)
    q=commands.add_parser('retry')
    q.add_argument('--run',required=True);q.add_argument('--failed-result',required=True)
    q.add_argument('--reason',required=True)
    q = commands.add_parser('learn-prompt')
    q.add_argument('--sources', required=True)
    q.add_argument('--brief', required=True)
    q.add_argument('--output', required=True)
    q=commands.add_parser('product-data')
    q.add_argument('--cache',required=True);q.add_argument('--store',required=True)
    q.add_argument('--subject',required=True);q.add_argument('--facts',required=True)
    q.add_argument('--sources',required=True)
    return p


def store_operation(a):
    if a.command == 'learn':
        return {'revision': w.learn(a.cache, a.store, s.read(a.profile), s.read(a.sources))}
    if a.command == 'template':
        return {'revision': w.template(a.cache, a.store, a.key, s.read(a.file))}
    if a.command == 'bind':
        w.bind(a.project, a.cache, a.store)
        return {'project': str(Path(a.project).resolve())}
    if a.command == 'show':
        return s.current(a.cache, a.store)
    return {'revision':w.product_data(a.cache,a.store,a.subject,s.read(a.facts),s.read(a.sources))}


def execute(a):
    if a.command in ('learn','template','bind','show','product-data'):
        return store_operation(a)
    if a.command == 'init':
        return {'run': str(w.start(a.run, a.cache, a.store, s.read(a.task), a.project))}
    if a.command == 'learn-prompt':
        sources = s.read(a.sources)
        prompt = (w.PROMPTS/'learn.md').read_text()+'\nINPUT_JSON\n'+s.encode({'brief': s.read(a.brief), 'sources': sources}).decode()
        Path(a.output).write_text(prompt, encoding='utf-8')
        return {'prompt': str(Path(a.output).resolve()), 'bytes': len(prompt.encode())}
    if a.command == 'accept':
        return w.accept(a.run, s.read(a.result), a.stage)
    if a.command == 'retry':
        return w.retry(a.run,a.failed_result,a.reason)
    return getattr(w, a.command)(a.run)


def main(argv=None):
    a = parser().parse_args(argv)
    try:
        result = execute(a)
    except (ValueError, KeyError, OSError, TypeError) as error:
        print(json.dumps({'error': str(error), 'command': a.command}, ensure_ascii=False))
        return 2
    print(json.dumps(result, ensure_ascii=False))
    return 0


if __name__ == '__main__':
    sys.exit(main())
