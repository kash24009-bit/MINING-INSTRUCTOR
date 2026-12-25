#!/usr/bin/env python3
"""mend_pe_eng.py - swaps after the second look of 26 Dec 2026 (MI-00 D17 part 5): a question of a prediction paper or of the bank that
asks what a mock, the other paper or the bank already asks, in the same or in other words, gives its place to another real board
question of the same size, kind and unit, drawn by code (seed 2031). The plan files are changed in place, so plan_pe.py and
plan_eng.py are not to be run again. Verdicts of the reader: instructor/packs/checks-pe-english/SECRET-pairs-*.csv, with the uids.
Prints counts only.   usage: mend_pe_eng.py pe-pairs | pe | eng-pairs | eng"""
import collections, csv, json, math, os, random, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..', '..')); sys.path[:0] = [HERE, os.path.join(ROOT, 'tools')]
import check_pe_eng as C
D = os.path.join(ROOT, 'instructor/packs/checks-pe-english'); PLANF = {'PHE': 'pe-plan.json', 'ENG': 'eng-plan.json'}
def plan(sub): return json.load(open(os.path.join(ROOT, 'instructor/predictions/2027', PLANF[sub])))
def keep(sub, P): json.dump(P, open(os.path.join(ROOT, 'instructor/predictions/2027', PLANF[sub]), 'w'), indent=0)
def judged(sub):
    """{frozenset of two uids: verdict}, the strictest word when a pair was read twice"""
    J = {}; rank = {'NO': 0, 'NEAR': 1, 'PART': 2, 'SAME': 3}
    for f in sorted(os.listdir(D)):
        if f.startswith('SECRET-judged-' + ('PE' if sub == 'PHE' else 'English')):
            for r in csv.DictReader(open(os.path.join(D, f))): k = frozenset((r['a'], r['b'])); J[k] = max(J.get(k, 'NO'), r['verdict'], key=rank.get)
    return J

class Score:
    """the likeness of two questions, demand by demand, as check_pe_eng.twice measures it"""
    def __init__(s, sub, uids):
        s.V = C.vault(sub); s.A = {u: C.asks(s.V, u) for u in uids}; s.df = collections.Counter(); s.n = 0
        for u in s.A:
            for d in s.A[u]: s.n += 1; s.df.update(set(d[0] + d[1]))
    def idf(s, w): return math.log((s.n + 1) / (s.df[w] + .5))
    def cos(s, a, b):
        a, b = set(a), set(b)
        if not a or not b: return 0, 0
        x, y, z = (sum(s.idf(w) ** 2 for w in t) for t in (a & b, a, b)); return x / math.sqrt(y * z), x / min(y, z)
    def __call__(s, u1, u2):
        best = (0, 0, 0)
        for j, x in enumerate(s.A[u1]):
            for k, y in enumerate(s.A[u2]):
                c, inc = s.cos(x[4], y[4]); co, _ = s.cos(x[0], y[0]); an, _ = s.cos(x[1], y[1]); v = max(c, co, .9 * inc if min(len(set(x[4])), len(set(y[4]))) > 1 else 0, an if min(len(set(x[1])), len(set(y[1]))) > 2 else 0)
                if v > best[0]: best = (v, j, k)
        return best

# ---------------------------------------------------------------------------------------------------------------- PE
def pe_state():
    import plan_pe as B
    P = plan('PHE'); K = B.K; mock = [q.uid for q in K.QS if q.pid in K.MOCKS.values()]; J = judged('PHE'); S = Score('PHE', [q.uid for q in K.QS]); bad = ('SAME', 'PART')
    pool = [q for q in B.free if q.crop and not q.slip and q.kind != 'SQP' and q.uid not in B.DOUBT]
    return B, K, P, mock, J, S, bad, pool

def pe_hit(J, bad, u, L): return [x for x in L if J.get(frozenset((u, x))) in bad]

def pe_places(P, mock, J, bad):
    """the places of A and B whose question asks what a mock or the other paper asks (of two papers only one gives way)"""
    A, B_ = P['papers']['A'], P['papers']['B']; out = {(p, i) for p, L in (('A', A), ('B', B_)) for i, u in enumerate(L) if pe_hit(J, bad, u, mock)}
    for p, L in (('A', A), ('B', B_)):
        for i, u in enumerate(L):
            for j, v in enumerate(L[:i]):
                if J.get(frozenset((u, v))) in bad and (p, i) not in out and (p, j) not in out: out.add((p, i))
    for i, u in enumerate(A):
        for j, v in enumerate(B_):
            if J.get(frozenset((u, v))) in bad and ('A', i) not in out and ('B', j) not in out: out.add(('B', j))
    return sorted(out)

def pe_pairs():
    """what must still be read: every question that could take a place, against mocks and papers"""
    B, K, P, mock, J, S, bad, pool = pe_state(); X = pe_places(P, mock, J, bad); inp = [u for L in P['papers'].values() for u in L]; BY = K.BY; need = collections.Counter(BY[P['papers'][p][i]].sec for p, i in X); stay = [u for p, L in P['papers'].items() for i, u in enumerate(L) if (p, i) not in X]
    todo = []; clean = collections.Counter(); open_ = collections.Counter(); dead = collections.Counter()
    for q in pool:
        if q.uid in inp: continue
        L = [(x, S(q.uid, x)) for x in mock + stay]; L = [(x, v) for x, v in L if v[0] >= .42]
        if pe_hit(J, bad, q.uid, [x for x, _ in L]): dead[q.sec] += 1; continue
        un = [(x, v) for x, v in L if frozenset((q.uid, x)) not in J]; (open_ if un else clean)[q.sec] += 1; todo += [(q.uid, x, v) for x, v in un]
    print('places to be changed', len(X), dict(sorted(need.items())), '| free questions already clean', dict(sorted(clean.items())), 'with pairs unread', dict(sorted(open_.items())), 'out', dict(sorted(dead.items())), '| pairs to read', len(todo))
    with open(os.path.join(C.OUT, 'SECRET pairs PE 2.txt'), 'w') as f, open(os.path.join(C.OUT, 'SECRET pairs PE 2.csv'), 'w') as g:
        w = csv.writer(g); w.writerow(['pair', 'a', 'b'])
        for n, (a, b, v) in enumerate(todo, 1):
            x, y = S.A[a][v[1]], S.A[b][v[2]]; w.writerow([n, a, b]); f.write(f'### pair {n} | {a} part {v[1] + 1} | {b} part {v[2] + 1} | {v[0]:.2f}\n1: {x[2][:420]}\n   -> {x[3][:260]}\n2: {y[2][:420]}\n   -> {y[3][:260]}\n')

if __name__ == '__main__': {'pe-pairs': pe_pairs}[sys.argv[1]]()
