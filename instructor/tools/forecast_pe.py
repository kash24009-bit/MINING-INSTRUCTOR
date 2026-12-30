#!/usr/bin/env python3
"""forecast_pe.py - the 2027 forecast for Physical Education (048), by topic, from its own vault (MI-00 D17, part 1).
The rule is forecast.py's own (its functions are imported, not copied): every year the same, main papers 1, compartment
papers 0.35, the new sample paper 0.1. What PE adds: years from 2023 (2022 was the Term 2 paper); a question without a
topic goes to its unit; "any 5 of 6" and "any 3 of 4" count as printed: every question of such a section carries 5/6 (3/4)
of its marks, and who sits the paper answers the ones held best. Questions printed only for visually impaired candidates
(vi_alt) are left out. Thin: one main paper a year, and no kinds of question (the PE pattern phase has not run).
usage: python3 instructor/tools/forecast_pe.py        (needs work/vaults/PHE)"""
import collections, csv, json, os, re, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path[:0] = [HERE, os.path.join(ROOT, 'tools')]
import mi, forecast as F
mi.SUBJECTS['PHE'] = ('phe-instructions', 'PHE-VAULT', 'Physical Education (048)', 2)
OUT, YEAR = os.path.join(ROOT, 'instructor', 'predictions', '2027'), 2027
F.TOT['pe'] = 70
SEC = {'A': (1, 18, 18), 'B': (2, 6, 5), 'C': (3, 6, 5), 'D': (4, 3, 3), 'E': (5, 4, 3)}        # marks, printed, to answer
num = lambda x: float(x) if re.match(r'^[\d.]+$', x or '') else None

def load(vi=False):
    I = mi.load_table('PHE', 'l1/INSTANCES.csv'); st = collections.defaultdict(float)
    for s in mi.load_table('PHE', 'l1/STEP-AWARDS.csv'): st[s['instance_id']] += num(s['marks']) or 0
    SY = {r['topic_id']: r for r in mi.load_table('PHE', 'j/SYLLABUS.csv')}
    CH = {r['chapter']: r['chapter_name'] for r in SY.values()}; P, T = {}, {}
    for r in I:
        if int(r['year']) < 2023 or (r['vi_alt'] == 'y' and not vi): continue
        k = 'SQP' if r['exam'] == 'SQP' else r['exam']; p = P.setdefault(r['paper_id'], dict(kind=k, year=int(r['year']), q={}))
        q = p['q'].setdefault(r['q_no'], dict(sec=r['section'], rows=[])); q['rows'].append(r)
    for p in P.values():
        for q in p['q'].values():
            rows = q.pop('rows'); m = SEC[q['sec']][0]
            # a part's marks: printed beside it, else its scheme lines, else the question's marks shared equally between the parts one candidate answers
            one = [r for r in rows if r['side'] != 'B']; q['parts'] = []
            for r in rows:
                v = num(r['marks_part'])
                if v is None: v = st.get(r['instance_id']) or m / len(one)
                ch = r['chapter']; t = r['topic_id'] or f'U-{ch}'
                if ch == 'X11': continue                                        # Class XI content, not in the 2026-27 syllabus
                q['parts'].append((r['side'], t, t, ch, v))
                T[t] = (ch, CH[ch], SY[t]['topic'] if t in SY else 'other questions of this unit')
    return P, T

def printed(s, y, sec): return SEC[sec][0]
def held(s, p, S, ix):
    g = collections.defaultdict(list)
    for q in p['q'].values():
        f = lambda x: sum(v[4] for v in q['parts'] if v[0] == x and v[ix] in S); g[q['sec']].append(min(SEC[q['sec']][0], f('') + max(f('A'), f('B'))))
    return sum(sum(sorted(v, reverse=True)[:SEC[sec][2]]) for sec, v in g.items())
one_question = F.carries
def carries(s, p, ix):
    e = collections.Counter()
    for q in p['q'].values():
        for c, v in one_question(s, dict(year=p['year'], q={'1': q}), ix).items(): e[c] += v * SEC[q['sec']][2] / SEC[q['sec']][1]
    return e
F.printed, F.held, F.carries = printed, held, carries

def levels(sc):
    o = F.order(sc); cum = np.cumsum([sc[c] for c in o]) / 70
    return o, ['HIGH' if (cum[i - 1] if i else 0) < .6 else 'MEDIUM' if cum[i - 1] < .85 else 'LOW' for i in range(len(o))]

def proof(P, T, Y):
    ct = {t: v[0] for t, v in T.items()}; sc, ch, n = F.tell('pe', P, ct, Y, 1); o, lv = levels(sc); A = lv.count('HIGH'); B = A + lv.count('MEDIUM')
    rng = np.random.default_rng(1); names = sorted(sc); true = {c: F.table('pe', P, 1)[0][('MAIN', Y)].get(c, 0) for c in sc}
    return dict(high=A, topics=len(sc), high_held=round(100 * F.test('pe', P, sc, Y, 1, A)), high_medium=B, high_medium_held=round(100 * F.test('pe', P, sc, Y, 1, B)),
                random_high=round(100 * F.mean([F.test('pe', P, {c: rng.random() for c in names}, Y, 1, A) for _ in range(20)])), best_high=round(100 * F.test('pe', P, true, Y, 1, A)),
                chapter_miss=round(F.mean([abs(F.mean([F.table('pe', P, 3)[0][('MAIN', y)].get(c, 0) for y in range(2023, Y)]) - F.table('pe', P, 3)[0][('MAIN', Y)].get(c, 0)) for c in sorted(set(ct.values()))]), 2))

if __name__ == '__main__':
    P, T = load(); print({k: (p['kind'], p['year'], round(sum(carries('pe', p, 1).values()), 2)) for k, p in P.items()})
    pr = {str(Y): proof(P, T, Y) for Y in (2024, 2025, 2026)}
    for Y, d in pr.items(): print(Y, d)
    ct = {t: v[0] for t, v in T.items()}; sc, ch, n = F.tell('pe', P, ct, YEAR, 1); o, lv = levels(sc); os.makedirs(OUT, exist_ok=True)
    with open(f'{OUT}/pe-topics.csv', 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f); w.writerow('rank level chapter chapter_name topic_id topic marks_expected chance_on_one_paper years_asked of_years'.split())
        for i, c in enumerate(o): w.writerow([i + 1, lv[i], *T[c][:2], c, T[c][2], f'{sc[c]:.2f}', f'{100 * ch[c]:.0f}%', *n[c]])
    q = json.load(open(f'{OUT}/proof.json')); q['pe'] = pr; json.dump(q, open(f'{OUT}/proof.json', 'w'), indent=1)
    print('2027:', {l: lv.count(l) for l in ('HIGH', 'MEDIUM', 'LOW')}, 'of', len(o))
    for i, c in enumerate(o): print(i + 1, lv[i], T[c][0], T[c][2][:70], round(sc[c], 2), f'{100*ch[c]:.0f}%', n[c])
