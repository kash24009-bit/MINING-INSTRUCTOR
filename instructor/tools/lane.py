#!/usr/bin/env python3
"""lane.py - many cloud sessions side by side without overwriting each other (MI-00 D18, her word of 25 Dec 2026, 11:00).

    lane.py start <lane>                                                       a lane's fresh session: take in the first session's newest work, put the
                                                                               lane's own ledger lines back into the tables on this disk
    lane.py save <lane> "<message>" --trailer "<line>" --trailer "<line>"     every session but the first: commit and push its own files
    lane.py merge <branch> <lane> --trailer "<line>" --trailer "<line>"        the first session only: take a lane's work in and enter its ledger lines
    lane.py status                                                             the first session only: every lane's newest commit

A lane's tools may write the shared tables on the lane's own disk as they always do. "save" never commits those tables: it compares them
with the last commit and puts the lines that came or went into instructor/ledgers/incoming/<lane>-<table>.csv (column op: add or remove).
"merge" applies those lines to the real tables; doing it twice changes nothing. Files that belong to the first session are never committed
by a lane; "save" names any such change and leaves it out."""
import argparse, csv, io, os, re, subprocess, sys, time

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
FIRST = 'claude/pensive-ride-9fyc5h'
IN = 'instructor/ledgers/incoming'
TABLES = {'served': 'instructor/ledgers/served.csv', 'pack_used': 'instructor/ledgers/pack_used.csv', 'figures': 'instructor/ledgers/figures.csv',
          'mocks': 'instructor/ledgers/mocks.csv', 'ncert_sections': 'instructor/packs/ncert_sections.csv'}
SHARED = re.compile(r'^(?:CLAUDE\.md|INSTRUCTOR\.md|MI-\d.*|README.*|tools/.*|papers/LATEST\.md|instructor/(?:SAVED\.txt|STATUS\.md|PROGRESS\.md|LESSONS\.md|index/.*|orders/.*|ledgers/[^/]+\.csv)'
                    r'|instructor/tools/(?:milib|pack|render|paper|mi_gate|blueprint|forecast|forecast_pe|priority|sheet|mathtext|chemtext|crops|lane|predict|bankpick|vaults_pe_eng|crop_\w+|build_mock)\.\w+|instructor/packs/ncert_sections\.csv|work/.*)$')


def git(*a, check=True, text=True):
    r = subprocess.run(['git', '-C', ROOT, '-c', 'core.quotepath=off', *a], capture_output=True, text=text)
    if check and r.returncode:
        sys.exit(f"git {' '.join(a[:3])} failed: {(r.stderr or r.stdout)[-600:]}")
    return r


def rows(text):
    r = list(csv.reader(io.StringIO(text))); return (r[0], [tuple(x) for x in r[1:] if x]) if r else ([], [])


def cmd_save(a):
    br = git('rev-parse', '--abbrev-ref', 'HEAD').stdout.strip()
    if br in (FIRST, 'main', 'master', 'HEAD'):
        sys.exit(f'REFUSED: you are on {br}. A lane saves on its own branch.')
    os.makedirs(os.path.join(ROOT, IN), exist_ok=True); told = []
    for name, path in TABLES.items():
        old = git('show', f'HEAD:{path}', check=False).stdout; full = os.path.join(ROOT, path)
        new = open(full, encoding='utf-8', newline='').read() if os.path.exists(full) else ''
        if old == new:
            continue
        (h, o), (h2, n) = rows(old), rows(new)
        if h and h2 and h != h2:
            sys.exit(f'REFUSED: the columns of {path} changed')
        O, N = set(o), set(n); out = [('remove',) + r for r in o if r not in N] + [('add',) + r for r in n if r not in O]
        if out:
            with open(os.path.join(ROOT, IN, f'{a.lane}-{name}.csv'), 'w', encoding='utf-8', newline='') as f:
                csv.writer(f, lineterminator='\n').writerows([('op', *(h2 or h))] + out)
            told.append(f'{name} {len(out)} lines')
    ch = [x[3:] for x in git('status', '--porcelain', '-uall', '-z').stdout.split('\0') if x and x[:1] != 'R']
    mine = [p for p in ch if not SHARED.match(p)]; left = [p for p in ch if SHARED.match(p) and p not in TABLES.values()]
    if left:
        print('NOT SAVED, these belong to the first session:', ', '.join(left[:12]))
    if mine:
        for i in range(0, len(mine), 200):
            git('add', '-A', '--', *mine[i:i + 200])
        msg = a.message + ('\n\n' + '\n'.join(a.trailer) if a.trailer else '')
        git('commit', '-q', '-m', msg)
    for n in range(5):
        r = git('push', '-q', '-u', 'origin', f'HEAD:refs/heads/{br}', check=False)
        if not r.returncode:
            break
        if 'fetch first' in r.stderr or 'non-fast-forward' in r.stderr:
            git('fetch', '-q', 'origin', br); git('merge', '-q', '--no-edit', 'FETCH_HEAD')
        else:
            time.sleep(2 ** (n + 1))
    else:
        sys.exit('NOT PUSHED: ' + r.stderr[-500:])
    me = git('rev-parse', 'HEAD').stdout.strip(); there = git('ls-remote', 'origin', f'refs/heads/{br}').stdout.split('\t')[0]
    print('SAVED' if me == there else 'NOT ON GITHUB YET', me[:7], 'on', br, '|', len(mine), 'files |', ', '.join(told) or 'no ledger lines')


def apply(lane):
    told = []
    for name, path in TABLES.items():
        p = os.path.join(ROOT, IN, f'{lane}-{name}.csv')
        if not os.path.exists(p):
            continue
        h, inc = rows(open(p, encoding='utf-8', newline='').read()); full = os.path.join(ROOT, path)
        H, R = rows(open(full, encoding='utf-8', newline='').read())
        if h[:1] != ['op']:                                       # the second session writes plain ledger lines
            h, inc = ['op'] + h, [('add',) + r for r in inc]
        if h[1:] != H:
            sys.exit(f'{p}: columns differ from {path}')
        gone = {r[1:] for r in inc if r[0] == 'remove'}; have = set(R); add = [r[1:] for r in inc if r[0] == 'add' and r[1:] not in have]
        keep = [r for r in R if r not in gone]
        if name in ('mocks', 'figures'):                          # one line a mock, one line a figure: the newest wins
            k = 2 if name == 'mocks' else 1; new = {r[:k] for r in add}; keep = [r for r in keep if r[:k] not in new]
        if len(keep) != len(R) or add:
            with open(full, 'w', encoding='utf-8', newline='') as f:
                csv.writer(f, lineterminator='\n').writerows([H] + keep + add)
        told.append(f'{name} +{len(add)} -{len(R) - len(keep)}')
    return told


def cmd_start(a):
    if git('rev-parse', '--abbrev-ref', 'HEAD').stdout.strip() in (FIRST, 'main', 'master', 'HEAD'):
        sys.exit('REFUSED: start is for a lane on its own branch')
    for path in TABLES.values():                                  # the lane's lines live in incoming/, so the tables themselves may follow the first session
        git('checkout', '-q', 'HEAD', '--', path, check=False)
    git('fetch', '-q', 'origin', FIRST); r = git('merge', '-q', '--no-edit', '-m', f'Newest work of the first session for {a.lane}', 'FETCH_HEAD', check=False)
    if r.returncode:                                              # shared files are the first session's: its version stands
        for f in git('diff', '--name-only', '--diff-filter=U').stdout.split('\n'):
            if f:
                git('checkout', '--theirs' if SHARED.match(f) else '--ours', '--', f); git('add', '--', f)
        git('commit', '-q', '--no-edit')
    print('taken in', git('rev-parse', '--short', 'FETCH_HEAD').stdout.strip(), 'of', FIRST, '| own ledger lines put back:', ', '.join(apply(a.lane)) or 'none')


def cmd_merge(a):
    if git('rev-parse', '--abbrev-ref', 'HEAD').stdout.strip() != FIRST:
        sys.exit('REFUSED: only the first session merges lanes')
    git('fetch', '-q', 'origin', a.branch); r = git('merge', '-q', '--no-edit', '-m', '\n'.join([f'Take in {a.lane}: {a.branch}', ''] + a.trailer), 'FETCH_HEAD', check=False)
    if r.returncode:
        sys.exit('MERGE STOPPED: ' + (r.stdout + r.stderr)[-800:])
    print('merged', a.branch, git('rev-parse', '--short', 'FETCH_HEAD').stdout.strip(), '|', ', '.join(apply(a.lane)) or 'no ledger lines')


def cmd_status(a):
    git('fetch', '-q', 'origin', '+refs/heads/claude/lane-*:refs/remotes/origin/claude/lane-*', check=False); git('fetch', '-q', 'origin', '+refs/heads/claude/pe-english-2027:refs/remotes/origin/claude/pe-english-2027', check=False)
    for ref in git('for-each-ref', '--format=%(refname:short)', 'refs/remotes/origin/claude/').stdout.split():
        if 'lane-' in ref or 'pe-english' in ref:
            ahead = git('rev-list', '--count', f'HEAD..{ref}').stdout.strip()
            print(f"{ref:44} {ahead:>3} new |", git('log', '-1', '--date=format-local:%H:%M', '--format=%h %cd %s', ref).stdout.strip()[:110])


if __name__ == '__main__':
    p = argparse.ArgumentParser(); s = p.add_subparsers(required=True)
    q = s.add_parser('start'); q.add_argument('lane'); q.set_defaults(f=cmd_start)
    q = s.add_parser('save'); q.add_argument('lane'); q.add_argument('message'); q.add_argument('--trailer', action='append', default=[]); q.set_defaults(f=cmd_save)
    q = s.add_parser('merge'); q.add_argument('branch'); q.add_argument('lane'); q.add_argument('--trailer', action='append', default=[]); q.set_defaults(f=cmd_merge)
    q = s.add_parser('status'); q.set_defaults(f=cmd_status)
    a = p.parse_args(); a.f(a)
