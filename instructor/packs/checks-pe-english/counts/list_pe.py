"""control numbers of 'PE 2027 · What to learn first' counted again from the vault, own code, no import of the builders"""
import sys, re, collections, random, math; sys.path[:0] = ['instructor/tools', 'tools']
import check_pe_eng as C, pymupdf
V = C.vault('PHE'); SEC = dict(A=(1, 18, 18), B=(2, 6, 5), C=(3, 6, 5), D=(4, 3, 3), E=(5, 4, 3)); num = C.num
R = [r for r in V.I if r['year'] >= '2023' and r['vi_alt'] != 'y']; Q = collections.defaultdict(list)
for r in R: Q[(r['paper_id'], r['exam'], int(r['year']), r['q_no'], r['section'])].append(r)
name = {}; chn = {t['chapter']: t['chapter_name'] for t in V.syl.values()}
def topic(r):
    t = r['topic_id'] or 'U-' + r['chapter']; name[t] = (r['chapter'], V.syl[t]['topic'] if t in V.syl else 'other questions of this unit'); return t
qs = []
for (p, ex, y, n, s), rs in Q.items():
    m = SEC[s][0]; side = lambda x: [r for r in rs if r['side'] == x]; w = {}; one = [r for r in rs if r['side'] != 'B']
    for r in rs: w[r['instance_id']] = num(r['marks_part']) if r['marks_part'] else (sum(num(x['marks']) for x in V.st[r['instance_id']]) or m / len(one))
    rs2 = [r for r in rs if r['chapter'] != 'X11']; f = lambda x: sum(w[r['instance_id']] for r in rs2 if r['side'] == x); raw = f('') + max(f('A'), f('B')); k = min(1, m / raw) if raw else 0
    e = collections.Counter()
    for r in rs2: e[topic(r)] += w[r['instance_id']] * k * (.5 if r['side'] else 1)
    qs.append(dict(p=p, ex=ex, y=y, sec=s, m=m, e=e, parts=[(r['side'], topic(r), w[r['instance_id']]) for r in rs2]))
share = {s: b / a for s, (_, a, b) in SEC.items()}; carry = collections.defaultdict(collections.Counter)
for q in qs:
    for t, v in q['e'].items(): carry[(q['ex'], q['y'])][t] += v * share[q['sec']]
def tell(Y):
    ys = [y for y in range(2023, Y)]; seen = {t for (ex, y), c in carry.items() if y < Y or (y == Y and ex == 'SQP') for t in c}
    sc = {t: sum(carry[('MAIN', y)][t] + .35 * carry[('COMPT', y)][t] for y in ys) / len(ys) / 1.7 + .1 * carry[('SQP', Y)][t] for t in seen}; z = 70 / sum(sc.values())
    return {t: v * z for t, v in sc.items()}, {t: .07 + .83 * sum(carry[('MAIN', y)][t] > 0 for y in ys) / len(ys) for t in seen}, {t: sum(carry[('MAIN', y)][t] > 0 for y in ys) for t in seen}, len(ys)
def held(S, Y):
    g = collections.defaultdict(list)
    for q in qs:
        if q['ex'] == 'MAIN' and q['y'] == Y: f = lambda x: sum(v for s, t, v in q['parts'] if s == x and t in S); g[q['sec']].append(min(q['m'], f('') + max(f('A'), f('B'))))
    return sum(sum(sorted(v, reverse=True)[:SEC[s][2]]) for s, v in g.items()) / 70
def levels(sc):
    o = sorted(sc, key=lambda t: (-sc[t], t)); c = 0; L = {}
    for t in o: L[t] = 'HIGH' if c < 42 - 1e-9 else 'MEDIUM' if c < 59.5 - 1e-9 else 'LOW'; c += sc[t]
    return o, L
sc, ch, n, _ = tell(2026); o, L = levels(sc); A = sum(v == 'HIGH' for v in L.values()); M = A + sum(v == 'MEDIUM' for v in L.values()); rnd = random.Random(5); true = carry[('MAIN', 2026)]
print('told from 2023 to 2025:', A, 'HIGH of', len(o), f'held {100 * held(set(o[:A]), 2026):.0f}% · HIGH and MEDIUM', M, f'held {100 * held(set(o[:M]), 2026):.0f}% · random {100 * sum(held(set(rnd.sample(o, A)), 2026) for _ in range(400)) / 400:.0f}% · best {100 * held(set(sorted(o, key=lambda t: -true[t])[:A]), 2026):.0f}%')
sc, ch, n, N = tell(2027); o, L = levels(sc); print('2027:', collections.Counter(L.values()), len(o))
d = pymupdf.open('instructor/predictions/2027/Kashvi · PE 2027 · What to learn first.pdf'); t = '\n'.join(p.get_text() for p in d); flat = re.sub(r'\s+', ' ', t); print(re.search(r'The first \d+ topics of the list.*?%\.', flat)[0])
import csv
T = list(csv.DictReader(open('instructor/predictions/2027/pe-topics.csv'))); bad = 0
for i, r in enumerate(T):
    want = (o[i], L[o[i]], f'{sc[o[i]]:.2f}', f'{100 * ch[o[i]]:.0f}%', str(n[o[i]]), str(N)); got = (r['topic_id'], r['level'], r['marks_expected'], r['chance_on_one_paper'], r['years_asked'], r['of_years'])
    if want != got: bad += 1; print('differs', got, want)
print('topic lines compared', len(T), 'differ', bad)
# the printed list: rank, marks, chance, years, level of every topic
few = lambda v: f'{v:.1f}' if v >= .05 else 'under 0.1'
part = flat[flat.index('Every topic, the most marks first'):flat.index('The same topics in the order of the syllabus')]; pos = 0; miss = 0
for i, t_ in enumerate(o):
    want = f'{few(sc[t_])} {100 * ch[t_]:.0f}% {n[t_]} of {N} {L[t_]}'; j = part.find(want, pos)
    if j < 0 or not re.search(rf'\b{i + 1} ', part[pos:j]): miss += 1; print('printed line', i + 1, 'not found as', want)
    else: pos = j + len(want)
print('printed lines in rank order', len(o) - miss, 'of', len(o))
q = flat[flat.index('The same topics in the order of the syllabus'):]; print('syllabus order: lines', len(re.findall(r'rank \d+ (?:HIGH|MEDIUM|LOW)', q)), 'right', sum(f'{few(sc[t_])} {100 * ch[t_]:.0f}% rank {i + 1} {L[t_]}' in q for i, t_ in enumerate(o)))
u = collections.Counter(); [u.update({name[t_][0]: sc[t_]}) for t_ in o]; print('unit marks printed right', sum(f'{v:.1f} marks expected' in q for v in u.values()), 'of', len(u))
b = open('work/check/bank PHE.txt').read() if False else None
