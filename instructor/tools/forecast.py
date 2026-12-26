#!/usr/bin/env python3
"""forecast.py - the 2027 forecast and its proof, from instructor/index/<subject>.csv. Rules fixed on 25 Dec 2026 by nine
back-tests (Physics, Chemistry, Maths; 2024, 2025, 2026 told only from the years before):
score = every year counts the same: marks per main paper + 0.35 x (compartment + VI paper), and 0.1 x the new sample paper.
No bonus for "recent", none for "due": both were tested and neither helped.
usage: python3 forecast.py physics chemistry maths [--index instructor/index] [--out instructor/predictions/2027]"""
import sys, os, csv, re, json, collections
import numpy as np
a = sys.argv[1:]; opt = lambda k, d: a[a.index(k) + 1] if k in a else d
IDX, OUT, YEAR = opt('--index', 'instructor/index'), opt('--out', 'instructor/predictions/2027'), int(opt('--year', 2027))
SUB = [s for s in ('physics', 'chemistry', 'maths') if s in a]; TOT = dict(physics=70, chemistry=70, maths=80)
mean = lambda v: float(np.mean(v)) if len(v) else 0.

def printed(s, y, sec):                                  # marks of one question of a section
    if s == 'maths': return dict(A=1, B=2, C=3, D=5, E=4)[sec]
    if y == 2022: return dict(A=2, B=3, C=5)[sec]        # Term 2, half the syllabus
    return (dict(A=1, B=2, C=3, D=5, E=4) if (s, y) == ('physics', 2023) else dict(A=1, B=2, C=3, D=4, E=5)).get(sec, 5)

def load(s):
    P = {}; T = {}; K = {}; csv.field_size_limit(10 ** 9)
    for r in csv.DictReader(open(f'{IDX}/{s}.csv', encoding='utf-8')):
        n, side = re.match(r'(\d+)([AB]?)', r['question_number']).groups(); pid = r['uid'].split('-Q')[0]
        p = P.setdefault(pid, dict(kind=r['paper_kind'], year=int(r['year']), q={})); q = p['q'].setdefault(n, dict(sec=r['section'], parts=[]))
        if r['deleted_syllabus'] == 'y' : continue
        q['parts'].append((side, r['topic_id'], r['pattern_code'], r['chapter'], float(r['marks'] or 0)))
        T[r['topic_id']] = (r['chapter'], r['chapter_name'], r['topic']); K[r['pattern_code']] = (r['topic_id'], r['idea'], r['type'])
    return P, T, K

def held(s, p, S, ix):                                   # marks of a paper in the hands of someone who knows the set S; the better side of a choice counts
    g = 0
    for q in p['q'].values():
        f = lambda x: sum(v[4] for v in q['parts'] if v[0] == x and v[ix] in S); g += min(printed(s, p['year'], q['sec']), f('') + max(f('A'), f('B')))
    return g
def carries(s, p, ix):                                   # marks each topic (1), kind (2) or chapter (3) carries, a choice counted half and half
    e = collections.Counter()
    for q in p['q'].values():
        w = lambda x: sum(v[4] for v in q['parts'] if v[0] == x); raw = w('') + max(w('A'), w('B')); k = min(1, printed(s, p['year'], q['sec']) / raw) if raw else 0
        for v in q['parts']: e[v[ix]] += v[4] * k * (.5 if v[0] else 1)
    return e
def table(s, P, ix):
    G = collections.defaultdict(list)
    for p in P.values(): G[(p['kind'], p['year'])].append(carries(s, p, ix))
    M = {k: {c: sum(e[c] for e in v) / len(v) for c in {c for e in v for c in e}} for k, v in G.items()}
    F = {k: {c: sum(e[c] > 0 for e in v) / len(v) for c in {c for e in v for c in e}} for k, v in G.items()}; return M, F
def tell(s, P, chap, Y, ix):                             # the forecast for year Y, from the years before Y only
    M, F = table(s, P, ix); half = {v[3] for p in P.values() if p['year'] == 2022 for q in p['q'].values() for v in q['parts']}
    ys = sorted({y for k, y in M if k == 'MAIN' and y < Y}); g = lambda k, y, c: M.get((k, y), {}).get(c, 0.)
    seen = {c for (k, y), v in M.items() if y < Y or (y == Y and k == 'SQP') for c in v}; sc = {}; ch = {}; n = {}
    for c in seen:
        e = [y for y in ys if y != 2022 or chap[c] in half]; full = [y for y in ys if y != 2022]
        sc[c] = mean([g('MAIN', y, c) + .35 * (g('COMPT', y, c) + g('VI', y, c)) for y in e]) / 1.7 + .1 * g('SQP', Y, c)
        ch[c] = .07 + .83 * mean([F[('MAIN', y)].get(c, 0) for y in full]); n[c] = (sum(g('MAIN', y, c) > 0 for y in full), len(full))
    z = TOT[s] / sum(sc.values()); return {c: v * z for c, v in sc.items()}, ch, n
order = lambda sc: sorted(sc, key=lambda c: (-sc[c], c))
def test(s, P, sc, Y, ix, N):                            # share of the marks of year Y held by the first N
    te = [p for p in P.values() if p['kind'] == 'MAIN' and p['year'] == Y]; S = set(order(sc)[:N]); return mean([held(s, p, S, ix) / TOT[s] for p in te])

if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True); proof = {}
    for s in SUB:
        P, T, K = load(s); ct = {t: v[0] for t, v in T.items()}; ck = {k: T[v[0]][0] for k, v in K.items()}; proof[s] = {}
        for Y in (2024, 2025, 2026):
            sc, ch, n = tell(s, P, ct, Y, 1); M, F = table(s, P, 1); true = {c: M[('MAIN', Y)].get(c, 0) for c in sc}; rng = np.random.default_rng(1); names = sorted(sc)
            cum = np.cumsum([sc[c] for c in order(sc)]) / TOT[s]; A = int((cum < .6).sum()) + 1; B = int((cum < .85).sum()) + 1
            proof[s][Y] = dict(high=A, high_held=round(100 * test(s, P, sc, Y, 1, A)), medium=B - A, high_medium_held=round(100 * test(s, P, sc, Y, 1, B)), topics=len(sc),
                random_high=round(100 * mean([test(s, P, {c: rng.random() for c in names}, Y, 1, A) for _ in range(20)])), best_high=round(100 * test(s, P, true, Y, 1, A)),
                chapter_miss=round(mean([abs(mean([table(s, P, 3)[0][('MAIN', y)].get(c, 0) for y in range(2023, Y)]) - table(s, P, 3)[0][('MAIN', Y)].get(c, 0)) for c in sorted(set(ct.values()))]), 2))
        sc, ch, n = tell(s, P, ct, YEAR, 1); ks, kh, kn = tell(s, P, ck, YEAR, 2); o = order(sc); cum = np.cumsum([sc[c] for c in o]) / TOT[s]
        with open(f'{OUT}/{s}-topics.csv', 'w', newline='', encoding='utf-8') as f:
            w = csv.writer(f); w.writerow('rank level chapter chapter_name topic_id topic marks_expected chance_on_one_paper years_asked of_years'.split())
            for i, c in enumerate(o): w.writerow([i + 1, 'HIGH' if (cum[i - 1] if i else 0) < .6 else 'MEDIUM' if cum[i - 1] < .85 else 'LOW', *T[c][:2], c, T[c][2], f'{sc[c]:.2f}', f'{100 * ch[c]:.0f}%', *n[c]])
        with open(f'{OUT}/{s}-kinds.csv', 'w', newline='', encoding='utf-8') as f:
            w = csv.writer(f); w.writerow('topic_rank topic_id rank_in_topic pattern_code kind type marks_expected chance_on_one_paper years_asked of_years'.split())
            for i, c in enumerate(o):
                for j, k in enumerate(sorted((k for k in ks if K[k][0] == c), key=lambda k: (-ks[k], k))): w.writerow([i + 1, c, j + 1, k, K[k][1], K[k][2], f'{ks[k]:.2f}', f'{100 * kh[k]:.0f}%', *kn[k]])
        print(s, json.dumps(proof[s])); print('   2027, first five:', ' | '.join(f'{T[c][2][:48]} {sc[c]:.1f}' for c in o[:5]))
    json.dump(proof, open(f'{OUT}/proof.json', 'w'), indent=1)
