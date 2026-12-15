"""Small immutable JSON store with atomic pointers and one writer per directory."""
from contextlib import contextmanager
import fcntl
import hashlib
import json
import os
from pathlib import Path
import tempfile
from urllib.parse import urlsplit


def encode(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode('utf-8')


def digest(value):
    return hashlib.sha256(encode(value)).hexdigest()


def read(path):
    return json.loads(Path(path).read_text(encoding='utf-8'))


def put(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, name = tempfile.mkstemp(dir=path.parent, prefix='.tmp-')
    try:
        with os.fdopen(fd, 'wb') as stream:
            stream.write(encode(value) + b'\n')
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(name, path)
    finally:
        if os.path.exists(name):
            os.unlink(name)


@contextmanager
def locked(root):
    root = Path(root)
    root.mkdir(parents=True, exist_ok=True)
    with (root/'.lock').open('a') as stream:
        fcntl.flock(stream, fcntl.LOCK_EX)
        try:
            yield
        finally:
            fcntl.flock(stream, fcntl.LOCK_UN)


def store_key(url):
    parsed = urlsplit(url)
    if parsed.scheme not in ('http', 'https') or not parsed.hostname or parsed.username or parsed.password:
        raise ValueError('invalid_store_url')
    host = parsed.hostname.lower().removeprefix('www.')
    return hashlib.sha256((host + (':' + str(parsed.port) if parsed.port else '')).encode()).hexdigest()[:24]


def current(cache, url):
    folder = Path(cache)/'stores'/store_key(url)
    if not (folder/'current.json').exists():
        raise ValueError('store_learning_required: collect official store pages once, then learn')
    ref = read(folder/'current.json')['revision']
    value = read(folder/'revisions'/(ref+'.json'))
    if digest(value) != ref:
        raise ValueError('store_revision_changed')
    return value


def save_store(cache, url, value):
    return update_store(cache, url, lambda previous: value)


def update_store(cache, url, transform):
    folder = Path(cache)/'stores'/store_key(url)
    with locked(folder):
        previous = current(cache,url) if (folder/'current.json').exists() else None
        value = transform(previous)
        revision = digest(value)
        target = folder/'revisions'/(revision+'.json')
        if not target.exists():
            put(target, value)
        put(folder/'current.json', {'revision': revision})
    return revision
