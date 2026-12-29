#!/usr/bin/env python3
"""cutall.py - the board's own print of every question that can't be typeset from the vault's words: for the three banks
(instructor/predictions/2027/bank-<subject>.csv) and the nine prediction papers (work/predict/<SUB>-<A|B|C>.json).

    python3 instructor/tools/cutall.py             cuts what is missing (crops.py), prints counts only: what is in a paper stays secret"""
import collections, csv, json, os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE)); sys.path[:0] = [HERE, os.path.join(ROOT, 'tools')]
import crops, qrender                                      # noqa: E402
from milib import Vault                                    # noqa: E402
NAME = {'PHY': 'physics', 'CHE': 'chemistry', 'MAT': 'maths'}


def fid(paper_id, q_no, side=''):
    return f'QN-{paper_id}-Q{int(q_no):02d}{side}'


def jobs():
    out = {}
    for sub, s in NAME.items():
        v = Vault(sub)
        for r in csv.DictReader(open(os.path.join(ROOT, 'instructor/predictions/2027', f'bank-{s}.csv'), encoding='utf-8')):
            if r['display'] == 'crop' or qrender.question(v, [v.by[u] for u in r['uids'].split()], r['side']) is None:
                out[sub, fid(r['paper_id'], r['q_no'], r['side'])] = dict(sub=sub, paper_id=r['paper_id'], q_no=r['q_no'], side=r['side'], w='bank')
        for x in 'ABC':
            for q in json.load(open(os.path.join(ROOT, 'work/predict', f'{sub}-{x}.json'), encoding='utf-8'))['places']:
                if q['crop'] or any(qrender.question(v, [v.by[u] for u in us], sd) is None for sd, us in q['sides'].items()):
                    out[sub, fid(q['paper_id'], q['q_no'])] = dict(sub=sub, paper_id=q['paper_id'], q_no=str(q['q_no']), side='', w='paper')
    return out


if __name__ == '__main__':
    J = jobs(); new = {k: j for k, j in J.items() if not os.path.exists(os.path.join(ROOT, 'figures', k[0], k[1] + '.png'))}; t = time.time()
    got = crops.crop_many(list(new.values()), procs=3) if new else []
    print(len(J), 'pictures needed,', len(new), 'cut now,', round(time.time() - t), 's;', dict(collections.Counter((j['sub'], j['w'], o['ok']) for j, o in zip(new.values(), got))))
