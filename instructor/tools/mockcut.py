#!/usr/bin/env python3
"""mockcut.py - the board's own print of every question of the mocks (the set-1 paper of every reserved series, reserve.csv), cut whole.

    python3 -I instructor/tools/mockcut.py MAT CHE PHY      cuts what is missing into work/crops/ready (not in git), prints counts only"""
import collections, os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE)); sys.path[:0] = [HERE, os.path.join(ROOT, 'tools')]
import crops                                               # noqa: E402
from milib import Vault, read_csv, LEDGERS                 # noqa: E402


def papers(sub, v=None):
    """{mock number: (paper_id, paper code, year)} of the set-1 paper of every reserved series"""
    v = v or Vault(sub); out = {}
    for r in read_csv(os.path.join(LEDGERS, 'reserve.csv')):
        if r['subject'] == sub and r['mock_no'] and r['uid'] in v.by:
            n = int(r['mock_no']); x = (r['paper_code'], v.by[r['uid']]['paper_id'], r['year']); out[n] = min(out.get(n, x), x)
    return {n: (p, c, y) for n, (c, p, y) in sorted(out.items())}


if __name__ == '__main__':
    t = time.time(); J = []
    for sub in sys.argv[1:]:
        v = Vault(sub)
        for n, (p, c, y) in papers(sub, v).items():
            J += [(sub, p, q, '') for q in sorted({int(r['q_no']) for r in v.I if r['paper_id'] == p})]
    log = crops.read_log(); f = lambda j: f'QN-{j[1]}-Q{j[2]:02d}'
    todo = [j for j in J if log.get(f(j), {}).get('ok') != 'y' or not os.path.exists(os.path.join(crops.READY, j[0], f(j) + '.png'))]
    if todo:
        crops.make(todo, crops.READY, 3)
    log = crops.read_log(); print(len(J), 'questions,', len(todo), 'cut now,', round(time.time() - t), 's;', dict(collections.Counter((j[0], log.get(f(j), {}).get('ok')) for j in J)))
