#!/usr/bin/env python3
"""second-hand-set.py <repo> <base> <head>: the files of a release that a second reader reads whole.
A proposal for condition 2 of account C's note of 1 January 2027. It only asks git; it runs nothing of the repository.
It fails closed: a changed file is READ unless a rule here says why not. The reader and security may add, never take away.
www/ is left out ONLY because the machine check rebuilds it byte for byte; where that fails, this list is not enough."""
import re, subprocess, sys

repo, base, head = sys.argv[1:4]
GIT = ['git', '-C', repo, '-c', 'core.quotepath=false']
def git(*a): return subprocess.check_output(GIT + list(a))
def show(c, p):
    r = subprocess.run(GIT + ['show', f'{c}:{p}'], capture_output=True)
    return r.stdout.decode('utf-8', 'replace') if r.returncode == 0 else ''

ALWAYS = [('workflows', r'^\.github/'), ('tools and gate', r'^tools/'), ('sealing', r'^website/assets/secret/'),
          ('run by agents', r'^(website/static/|skills/)'), ('page policy', r'^website/data/page-kinds\.json$'),
          ('money', r'^website/data/usage-units')]
# Every changed code file is read. A search for words was tried and excused nothing, and a word list can miss (it missed the sealing module once).
NOT_CODE = [('words', r'^website/lang/'), ('prose', r'\.(md|txt)$'),
            ('picture or media', r'\.(webp|png|jpe?g|gif|ico|mp4|webm|woff2?)$'), ('release notes', r'^website/data/versions\.json$')]
CODE = re.compile(r'\.(js|mjs|cjs|py|sh|ya?ml|html?|inc|json|svg|css)$', re.I)
CSP = re.compile(r'Content-Security-Policy"[^>]*content="([^"]*)"', re.I)

def directives(html):
    """What a page may load, as 'directive source' pairs. Script and style hashes are left out: what they stand for is read as source."""
    return {f'{d.split()[0]} {v}' for c in CSP.findall(html)[:1] for d in c.split(';') if d.split() for v in d.split()[1:] if not v.startswith("'sha")}

base_blobs = {l.split()[2]: l.split('\t')[1] for l in git('ls-tree', '-r', base).decode().splitlines()}
rows = git('diff', '--no-renames', '--raw', '--abbrev=40', base, head).decode().splitlines()
read, skip, policies = [], [], []
for row in rows:
    meta, path = row.split('\t', 1); _, mode, _, blob, status = meta.lstrip(':').split()
    if path.startswith('www/'):
        if path.endswith('.html') and status != 'D':
            a, b = directives(show(base, path)), directives(show(head, path))
            if not CSP.search(show(head, path)) and (status == 'A' or CSP.search(show(base, path))): policies.append((path, 'NO POLICY FOUND: ' + ('new page' if status == 'A' else 'it had one before')))
            elif a != b: policies.append((path, ' '.join(['+' + x for x in sorted(b - a)] + ['-' + x for x in sorted(a - b)])))
        continue
    why = None
    if status == 'D': why = 'deleted'
    elif mode in ('120000', '160000'): why = 'link or submodule'
    else: why = next((n for n, p in ALWAYS if re.search(p, path)), None)
    if why: read.append((path, why, blob)); continue
    if re.match(r'tests/', path, re.I):          # a change to a test that is there is read; a wholly new test file is not
        if status == 'A': skip.append((path, 'new test file', blob))
        else: read.append((path, 'changed test: read every change', blob))
        continue
    n = next((n for n, p in NOT_CODE if re.search(p, path, re.I)), None)
    if n: skip.append((path, n, blob)); continue
    if blob in base_blobs: skip.append((path, 'byte for byte a file of the base: ' + base_blobs[blob], blob)); continue
    if not CODE.search(path): read.append((path, 'kind not known', blob)); continue
    new = show(head, path)
    if path.endswith('.css'):
        if re.search(r'@import|url\(\s*["\']?\s*(https?:)?//', new, re.I): read.append((path, 'style that loads from elsewhere', blob))
        else: skip.append((path, 'style, loads nothing from elsewhere', blob))
        continue
    read.append((path, 'new code file' if status == 'A' else 'changed code', blob))

lines = {l.split('\t', 2)[2]: '+{} -{}'.format(*l.split('\t')[:2]) for l in git('diff', '--no-renames', '--numstat', base, head).decode().splitlines()}
diff = git('diff', '--no-renames', '--binary', '--full-index', '--no-color', '--no-ext-diff', '--no-textconv', '--diff-algorithm=myers', '-U3', base, head, '--', '.', ':!www')
import hashlib
print(f'base {base}\nhead {head}\nsource diff sha256 {hashlib.sha256(diff).hexdigest()}')
print(f'\nREAD WHOLE: {len(read)} of {len(read) + len(skip)} source files')
for p, w, b in read: print(f'  {b}  {lines.get(p, "")}  {p}  [{w}]')
print(f'\nNOT IN THE SET: {len(skip)}')
for p, w, b in skip: print(f'  {b}  {lines.get(p, "")}  {p}  [{w}]')
print(f'\nBUILT PAGES THAT MAY LOAD SOMETHING ELSE THAN BEFORE (new pages among them): {len(policies)}')
groups = {}
for p, d in policies: groups.setdefault(d, []).append(p)
for d, ps in sorted(groups.items()): print(f'  {len(ps)} pages: {d}\n    ' + ' '.join(ps[:8]) + (' ...' if len(ps) > 8 else ''))

print('\nCHANGED ZIP FILES, each entry compared with the source file of the same name in the head commit')
import io, zipfile
tracked = git('ls-tree', '-r', '--name-only', head).decode().splitlines()
for p, w, b in read:
    if not p.endswith('.zip') or w == 'deleted': continue
    z = zipfile.ZipFile(io.BytesIO(git('cat-file', 'blob', b)))
    for e in z.infolist():
        if e.is_dir(): continue
        same = [t for t in tracked if (t == e.filename or t.endswith('/' + e.filename)) and not t.startswith(('www/', 'website/static/')) and git('show', f'{head}:{t}') == z.read(e)]
        print(f'  {p}: {e.filename}: ' + ('same as ' + same[0] if same else 'NO SOURCE FILE IS THE SAME: read it'))
