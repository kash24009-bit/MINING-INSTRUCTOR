#!/usr/bin/env python3
"""kinds.py - the kinds of question INSIDE their topic, with a chance that was tested for kinds.
forecast.py (hers, kept word for word) files every pattern code under the topic of its last row in the index. A kind that is asked in
two topics then stands in one of them only, sometimes the wrong one, and rows without a code make a nameless kind (second-helper
check of 25 Dec 2026). This file runs forecast.py's own tell() on the pair (topic, kind) instead:
  -> instructor/predictions/2027/<subject>-kinds-in-topic.csv, the columns of <subject>-kinds.csv, one row per topic AND kind.
The marks of a topic's kinds add up to the topic's marks (checked here; what is missing belongs to rows without a code).
chance_on_one_paper: forecast.py's .07 + .83 x frequency was measured on topics. For single kinds it is far too high (her forecast,
point 3: the 25 surest kinds stood on one given paper 16, 28 and 36 times in 100). So the same straight line is measured on kinds, one
line per subject: what came in 2024, 2025 and 2026 against the frequency of the years before, and tested by leaving each year out.
usage: python3 instructor/tools/kinds.py physics chemistry maths"""
import collections, csv, json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..', '..')); sys.path.insert(0, HERE)
_av, sys.argv = sys.argv, ['forecast.py']                # forecast.py reads its options at import
import forecast as fc                                    # noqa: E402
sys.argv = _av
fc.IDX = os.path.join(ROOT, 'instructor', 'index'); PRED = os.path.join(ROOT, 'instructor', 'predictions', '2027')
rd = lambda p: list(csv.DictReader(open(p, encoding='utf-8')))


def pairs(P):
    """the papers with (topic, kind) in the place of the kind"""
    return {pid: dict(kind=p['kind'], year=p['year'], q={n: dict(sec=q['sec'], parts=[(v[0], v[1], (v[1], v[2]), *v[3:]) for v in q['parts']]) for n, q in p['q'].items()}) for pid, p in P.items()}


def frequency(F, Y):
    """{pair: mean share of the main papers of a full year before Y that asked it}"""
    ys = [y for k, y in F if k == 'MAIN' and 2022 < y < Y]
    return {c: fc.mean([F[('MAIN', y)].get(c, 0) for y in ys]) for c in {c for (k, y), v in F.items() if y < Y or (k == 'SQP' and y == Y) for c in v} if c[1]}


def line(sets):
    """least squares, every test year the same weight: came = a + b x frequency"""
    x = np.concatenate([a for a, _ in sets]); y = np.concatenate([b for _, b in sets]); w = np.concatenate([np.full(len(a), 1 / len(a)) for a, _ in sets])
    mx, my = np.average(x, weights=w), np.average(y, weights=w); b = np.average((x - mx) * (y - my), weights=w) / np.average((x - mx) ** 2, weights=w); return my - b * mx, b


def build(s):
    P, T, K = fc.load(s); Q = pairs(P); F = fc.table(s, Q, 2)[1]; name = {}
    for r in rd(os.path.join(fc.IDX, s + '.csv')):
        name[r['pattern_code']] = (r['idea'], r['type'])
    chap = {c: T[c[0]][0] for v in F.values() for c in v}; tests = {}
    for Y in (2024, 2025, 2026):
        f = frequency(F, Y); cs = sorted(f); tests[Y] = (np.array([f[c] for c in cs]), np.array([F[('MAIN', Y)].get(c, 0) for c in cs]))
    a, b = line(list(tests.values())); out = []                      # tested: the line of two years tells the third
    for Y, (x, y) in tests.items():
        a1, b1 = line([v for Z, v in tests.items() if Z != Y]); out.append((a1 + b1 * x, y))
    told, came = np.concatenate([t for t, _ in out]), np.concatenate([c for _, c in out]); cal = []
    for lo, hi in ((0, .05), (.05, .1), (.1, .2), (.2, .3), (.3, .45), (.45, 1)):
        m = (told >= lo) & (told < hi)
        if m.sum() >= 15:
            cal.append([round(100 * told[m].mean()), round(100 * came[m].mean()), int(m.sum())])
    top = {Y: (round(100 * np.sort(a + b * x)[-25:].mean()), round(100 * y[np.argsort(-x, kind='stable')[:25]].mean())) for Y, (x, y) in tests.items()}
    ks, _, kn = fc.tell(s, Q, chap, 2027, 2); f = frequency(F, 2027); tops = rd(os.path.join(PRED, s + '-topics.csv')); by = collections.defaultdict(list)
    for c in ks:
        if c[1]:
            by[c[0]].append(c)
    sc = fc.tell(s, P, {t: v[0] for t, v in T.items()}, 2027, 1)[0]; bare = {t: ks.get((t, ''), 0) for t in sc}
    worst = max(abs(sum(ks[c] for c in by[t]) + bare[t] - sc[t]) for t in sc)
    with open(os.path.join(PRED, s + '-kinds-in-topic.csv'), 'w', newline='', encoding='utf-8') as fh:
        w = csv.writer(fh); w.writerow('topic_rank topic_id rank_in_topic pattern_code kind type marks_expected chance_on_one_paper years_asked of_years'.split())
        for t in tops:
            for j, c in enumerate(sorted(by[t['topic_id']], key=lambda c: (-ks[c], c))):
                w.writerow([t['rank'], c[0], j + 1, c[1], *name[c[1]], f'{ks[c]:.2f}', f'{100 * (a + b * f[c]):.0f}%', *kn[c]])
    old = {(r['topic_id'], r['pattern_code']) for r in rd(os.path.join(PRED, s + '-kinds.csv'))}; moved = {c[1] for c in ks if c[1]} & {k for k in {c[1] for c in ks} if len({c[0] for c in ks if c[1] == k}) > 1}
    lead = sum(1 for k in moved if max((c for c in ks if c[1] == k), key=lambda c: ks[c]) not in old)
    res = dict(line=[round(a, 3), round(b, 3)], told_came_n=cal, surest25={str(Y): v for Y, v in top.items()}, pairs=sum(len(v) for v in by.values()), kinds_in_two_topics=len(moved), filed_under_the_smaller_topic=lead,
               no_code_marks=round(sum(bare.values()), 2), sums_off_by_at_most=round(float(worst), 9))
    print(s, json.dumps(res)); assert worst < 1e-6
    return res


if __name__ == '__main__':
    p = os.path.join(PRED, 'kinds-proof.json'); proof = json.load(open(p)) if os.path.exists(p) else {}
    for s in sys.argv[1:]:
        proof[s] = build(s)
    json.dump(proof, open(p, 'w'), indent=1)
