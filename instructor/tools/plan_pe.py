#!/usr/bin/env python3
"""plan_pe.py - who gets which PE question: prediction papers A and B (seeds 2027, 2028), the bank, and the three whole papers
kept for the mocks (MI-00 D17 parts 3 and 4). Code draws, nobody picks. Writes instructor/predictions/2027/pe-plan.json and
prints counts only: what stands in a prediction paper is never shown.
rules: blueprint of the 2026-27 sample paper (A 18 with 2 assertion-reason, B 6, C 6, D 3, E 4); unit marks within 1 of the forecast;
marks by level within 5 in 100 of 60 / 27 / 13; no question or near copy (0.72) twice anywhere; no question whose scheme has a slip;
every topic keeps one question for the bank as long as a draw fits so; a topic is drawn by the marks it has carried in that size of question."""
import collections, json, math, os, random, sys
import pe_core as K
QS, SEC = K.QS, K.SEC; LIMIT = 12001; STEER = 0                              # the plain odds; units and levels are met by drawing again
PLACES = dict(D=3, E=4, C=6, B=6, A=18); GOAL = dict(HIGH=.60, MEDIUM=.27, LOW=.13)
told = collections.Counter()
for t in K.FC.values(): told[t['chapter']] += float(t['marks_expected'])
kept = [q for q in QS if q.pid in K.MOCKS.values()]; _N = {q.uid: {QS[j].uid for j in ((K.SIM[i] >= K.SAME) | (K.PART[i] >= .6) & (K.STEM[i] < .97)).nonzero()[0]} for i, q in enumerate(QS)}; near = lambda q, S: any(x.uid in _N[q.uid] for x in S)
copy = lambda q, S: any(K.sim(q, x) >= K.SAME for x in S)      # word for word nearly the same: what the bank may not share with a mock
_T = {q.uid: {QS[j].uid for j in (K.PART[i] >= .28).nonzero()[0] if K.PART[i][j] >= .4 or q.sec + QS[j].sec != "AA"} for i, q in enumerate(QS)}; twice = lambda q, S: any(x.uid in _T[q.uid] or x.sec == q.sec and x.topic == q.topic and q.sec != 'A' for x in S) or sum(x.topic == q.topic for x in S) >= 3   # inside one paper
DOUBT = '2023-75-Q06 2023-75-Q09 2023-75-Q35 2023C-75-Q34 2023C-75-Q35 2024-75-Q35 2024-75-Q36'.split()   # the check of 25 Dec found their scheme doubtful or thin
UM = {q.uid: list(q.unitmarks().items()) for q in QS}; LM = {q.uid: q.levelmarks() for q in QS}; WHY = collections.Counter()
free = [q for q in QS if q.pid not in K.MOCKS.values() and not q.xi and q.topic]
good = [q for q in free if q.crop and not q.slip and q.kind != 'SQP' and q.uid not in DOUBT and not near(q, kept)]

def draw(rng, pool, taken, left, keep):
    """one try: the big questions first, so that the 1-mark places can even out the units"""
    got, unit, topics = [], collections.Counter(), collections.Counter()
    for sec, n in PLACES.items():
        for i in range(n):
            ar = sec == 'A' and i < 2; can = collections.defaultdict(list)
            need = {u for u in told if unit[u] < told[u] - 1}; short = sum(math.ceil(told[u] - 1 - unit[u] - 1e-9) for u in need)   # units still under their marks
            if sec == 'A' and short > n - i: WHY['A cannot fill'] += 1; return None
            must = sec == 'A' and short == n - i
            for q in pool:
                if must and q.unit not in need: continue
                if q.sec != sec or q in got or sec == 'A' and (q.type == 'AR') != ar or left[q.topic] - topics[q.topic] <= keep: continue
                if any(unit[u] + m > told[u] + 1 for u, m in UM[q.uid]) or near(q, got) or twice(q, got): continue
                can[q.topic].append(q)
            if not can: WHY[f'no {sec} {i}'] += 1; return None
            ts = sorted(can); t = rng.choices(ts, [max(K.WEIGHT[sec][t], .05) * max(.02, told[K.TT[t][0]] - unit[K.TT[t][0]]) ** STEER for t in ts])[0]; q = rng.choice(sorted(can[t], key=lambda q: q.uid))
            got.append(q); topics[t] += 1; unit.update(dict(UM[q.uid]))
    lev = collections.Counter()
    for q in got: lev.update(LM[q.uid])
    WHY['units'] += any(abs(unit[u] - told[u]) > 1 for u in told); WHY['levels'] += any(abs(lev[l] / 70 - g) > .05 for l, g in GOAL.items()); WHY['full'] += 1
    if any(abs(unit[u] - told[u]) > 1 for u in told) or any(abs(lev[l] / 70 - g) > .05 for l, g in GOAL.items()): return None
    return got, unit, lev

def paper(seed, taken):
    pool = [q for q in good if q not in taken and not near(q, taken)]; left = collections.Counter(q.topic for q in free if q not in taken); rng = random.Random(seed)
    for n in range(1, LIMIT):
        r = draw(rng, pool, taken, left, 0 if n > 4000 else 1)   # after 4000 tries a topic may give its last question
        if r: return (*r, n)
    raise SystemExit(f'seed {seed}: no draw fits {WHY}')

def bank(taken, ban=()):
    """per topic: expected marks x 1.2, rounded up, 1 to 6; newest board question first, each size the topic has carried once before a second"""
    out, short = [], {}; used = list(kept)
    ord_ = lambda q: (q.kind == 'SQP', -q.year, q.kind != 'MAIN', int(q.no))
    for t, r in sorted(K.FC.items(), key=lambda x: int(x[1]['rank'])):
        want = min(6, max(1, math.ceil(float(r['marks_expected']) * 1.2 - 1e-9))); have = sorted([q for q in free if q.topic == t and q.uid != 'SQP2627-048-Q33' and not copy(q, used) and not near(q, taken) and not any(x.topic == q.topic and x.marks == q.marks for x in ban) and (q.crop or not q.fig and q.sec != 'D')], key=ord_); pick = []
        sizes = sorted({q.marks for q in have}, key=lambda m: ({3: 0, 5: 1, 1: 2, 2: 3, 4: 4}[m]))
        while have and len(pick) < want:                     # rounds over the sizes: 3 or 5 marks, MCQ, 2 marks, case
            for m in sizes:
                q = next((q for q in have if q.marks == m), None)
                if q and len(pick) < want:
                    have.remove(q)
                    if not copy(q, pick): pick.append(q)
        out += pick; used += pick
        if len(pick) < want: short[t] = (want, len(pick))
    return out, short

MEND = [('B', 17)]; TWIN = [('B', 30)]
if __name__ == '__main__':
    taken, plan = [], dict(mocks=K.MOCKS); plan['papers'] = {}
    for name, seed in (('A', 2027), ('B', 2028)):
        got, unit, lev, n = paper(seed, taken); taken += got; o = {s: sorted([q for q in got if q.sec == s], key=lambda q: q.uid) for s in SEC}; rng = random.Random(seed)
        order = []
        for s in 'ABCDE': x = o[s]; rng.shuffle(x); order += [q.uid for q in x]
        plan['papers'][name] = order
        print(f'paper {name}: seed {seed}, draw {n}, {len(order)} questions, marks to answer {sum(SEC[K.BY[u].sec][0] * SEC[K.BY[u].sec][2] / SEC[K.BY[u].sec][1] for u in order):.0f}, units off by at most {max(abs(unit[u] - told[u]) for u in told):.2f}, by level', {l: f'{100 * lev[l] / 70:.0f}%' for l in GOAL})
    for name, i in MEND:                                     # the check found it asking what another question of the paper asks: another draw for that place
        o = plan['papers'][name]; old = K.BY[o[i - 1]]; rest = [K.BY[u] for p in plan['papers'].values() for u in p if u != old.uid]; mine = [K.BY[u] for u in o if u != old.uid]
        can = [q for q in good if q.sec == old.sec and q.type == old.type and q.unit == old.unit and q not in taken and not near(q, rest) and not twice(q, mine) and not any(K.PART[K.POS[q.uid]][K.POS[x.uid]] >= .22 for x in mine)]
        o[i - 1] = random.Random(2030).choice(sorted(can, key=lambda q: q.uid)).uid; taken = [K.BY[u] for p in plan['papers'].values() for u in p]; print('mended', name, 'one place out of', len(can))
    ban = [K.BY[plan['papers'][n][i - 1]] for n, i in TWIN]; b, short = bank(taken, ban); plan['bank'] = [q.uid for q in b]
    allq = [u for p in plan['papers'].values() for u in p] + plan['bank']; assert len(allq) == len(set(allq))
    json.dump(plan, open(os.path.join(K.ROOT, 'instructor/predictions/2027/pe-plan.json'), 'w'), indent=0)
    print('bank', len(b), 'questions; sample paper', sum(q.kind == 'SQP' for q in b), '; by size', dict(collections.Counter(q.marks for q in b)), '; topics short of their number', len(short), 'by', sum(a - c for a, c in short.values()), '; topics with none', sum(c == 0 for _, c in short.values()))
