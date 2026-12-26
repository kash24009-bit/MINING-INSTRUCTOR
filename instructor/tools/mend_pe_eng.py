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


# ---------------------------------------------------------------------------------------------- the reader's relations, all PE questions
def relations(sub):
    """{question: {question: 'S' or 'P'}} from the one reading of every question: S = the same demand or the same deciding fact stands in both, P = one demand is answered inside the other"""
    w = 'PE' if sub == 'PHE' else 'English'; ix = {r['part' if sub == 'PHE' else 'n']: r['uid'] for r in csv.DictReader(open(os.path.join(D, f'SECRET-parts-{w}.csv')))}; R = collections.defaultdict(dict); lost = 0
    eng = sub == 'ENG'; cnt = collections.Counter()
    def put(a, b, k):
        nonlocal lost
        x, y = (re.match(r'\d+', a), re.match(r'\d+', b)) if eng else (a, b); u, v = (ix.get(x[0]) if x else None, ix.get(y[0]) if y else None) if eng else (ix.get(a), ix.get(b))
        if not u or not v: lost += 1; return
        if u == v: return
        if eng and k == 'S' and (a[-1:].isalpha() or b[-1:].isalpha()):      # one part of an extract against one part or a short answer: two such parts and more make it the same question
            cnt[frozenset((u, v))] += 1; k = 'S' if cnt[frozenset((u, v))] >= 2 and a[-1:].isalpha() and b[-1:].isalpha() else 'P'
        if R[u].get(v) != 'S': R[u][v] = R[v][u] = k
    L = [l.split('|')[0].replace(',', ' ') for l in open(os.path.join(D, f'SECRET-relations-{w}.txt')) if l[:2] in ('S ', 'P ')]; of = {}
    for t in L:                                              # sets that share a member are one set
        if t[0] == 'S':
            x = set(t[2:].split()); x |= {z for y in list(x) if y in of for z in of[y]}
            for y in x: of[y] = x
    for x in {id(v): v for v in of.values()}.values(): x = sorted(x); [put(i, j, 'S') for n, i in enumerate(x) for j in x[:n]]
    for t in L:
        if t[0] == 'P' and '<' in t: x, y = t[2:].split('<')[:2]; [put(i, j, 'P') for a in x.split() for i in (of.get(a, {a}) if eng else {a}) for b in y.split() for j in (of.get(b, {b}) if eng else {b})]
    return R, lost

def part_marks():
    """{(kind, question, other question): marks of the first one's parts that the other one asks too}, from the reader's lines"""
    V = C.vault('PHE'); rows = list(csv.DictReader(open(os.path.join(D, 'SECRET-parts-PE.csv')))); ix = {r['part']: (r['uid'], r['instance']) for r in rows}; M = collections.defaultdict(set)
    def m(i): r = V.by[i]; return C.num(r['marks_part']) or sum(C.num(x['marks']) for x in V.steps(r)) or 1.
    for l in open(os.path.join(D, 'SECRET-relations-PE.txt')):
        t = l.split('|')[0].replace(',', ' ')
        if l.startswith('S '): x = [ix[z] for z in t[2:].split() if z in ix]; [M['S', a[0], b[0]].add(a[1]) for a in x for b in x if a[0] != b[0]]
        if l.startswith('P ') and '<' in t:
            x, y = ([ix[z] for z in q.split() if z in ix] for q in t[2:].split('<')[:2])
            for a in x:
                for b in y:
                    if a[0] != b[0]: M['P', a[0], b[0]].add(a[1]); M['P', b[0], a[0]].add(b[1] + '~')
    return M, lambda parts: sum(.5 * m(i[:-1]) if i.endswith('~') else m(i) for i in parts)
def pe_mend(write=True, tol=.05):
    import plan_pe as B
    K = B.K; BY = K.BY; PM, mk_ = part_marks(); P = plan('PHE'); R, lost = relations('PHE'); mock = {q.uid for q in K.QS if q.pid in K.MOCKS.values()}
    for k, v in judged('PHE').items():
        if v in ('SAME', 'PART'): a, b = tuple(k); R[a].setdefault(b, 'S' if v == 'SAME' else 'P'); R[b].setdefault(a, R[a][b])
    ix = {r['part']: r['uid'] for r in csv.DictReader(open(os.path.join(D, 'SECRET-parts-PE.csv')))}; XL = [[z.strip() for z in l[2:].split('|')] for l in open(os.path.join(D, 'SECRET-relations-PE.txt')) if l.startswith('X ')]
    BADQ = {ix[x[0]] for x in XL if x[0] in ix and (x[1] == 'wrong' or x[1] == 'doubtful' and BY[ix[x[0]]].sec == 'A')}; SOFT = {ix[x[0]] for x in XL if x[0] in ix} - BADQ       # a wrong key is out; a thin or doubtful one only where nothing better is free
    clash = lambda u, S: [R[u][x] for x in R[u] if x in S]; cost = lambda c: 100 * c.count('S') + 10 * c.count('P'); size = {}
    old = [(p, i, u) for p, L in P['papers'].items() for i, u in enumerate(L)]; A = {(p, i): u for p, i, u in old}
    def total(A):
        L = list(A.values()); c = collections.Counter()
        for n, u in enumerate(L): c['S'] += clash(u, mock).count('S') + clash(u, set(L[:n])).count('S'); c['P'] += clash(u, mock).count('P') + clash(u, set(L[:n])).count('P')
        return c['S'], c['P']
    print('relations lost', lost, '| before: the same demand', total(A)[0], 'times, one inside the other', total(A)[1])
    X = [k for k, u in A.items() if clash(u, mock) or u in BADQ]
    for k, u in A.items():
        if k not in X and any(x in R[u] and j not in X for j, x in A.items() if j != k and (j[0] != k[0] or True)) and k[0] == 'B': X.append(k)
    for k, u in A.items():
        if k not in X and any(x in R[u] and j not in X for j, x in A.items() if j != k): X.append(k)
    pool = [q for q in B.free if q.crop and not q.slip and q.kind != 'SQP' and q.uid not in B.DOUBT and q.uid not in BADQ and 'S' not in clash(q.uid, mock)]
    print('places to be changed', len(X), dict(sorted(collections.Counter(BY[A[k]].sec for k in X).items())), '| free questions that ask nothing a mock asks', dict(sorted(collections.Counter(q.sec for q in pool if not clash(q.uid, mock)).items())), 'that touch one', dict(sorted(collections.Counter(q.sec for q in pool if clash(q.uid, mock)).items())))
    # the best draw there is, found by a solver: first no demand asked twice, then no demand inside another, then as few changes as possible; ties fall by lot (seed 2031)
    from ortools.sat.python import cp_model
    told = B.told; rng = random.Random(2031); m = cp_model.CpModel(); inp = {u: k for k, u in A.items()}; Q = {q.uid: q for q in pool}; Q.update({u: BY[u] for u in inp if u not in BADQ}); x = {(p, u): m.new_bool_var(f'{p}{u}') for p in 'AB' for u in Q}
    for u in Q: m.add(x['A', u] + x['B', u] <= 1)
    for p in 'AB':
        for sec, n in B.PLACES.items(): m.add(sum(x[p, u] for u in Q if Q[u].sec == sec) == n)
        m.add(sum(x[p, u] for u in Q if Q[u].sec == 'A' and Q[u].type == 'AR') == 2)
        for c in told: e = sum(round(1000 * dict(B.UM[u]).get(c, 0)) * x[p, u] for u in Q); m.add(e <= round(1000 * (told[c] + 1))); m.add(e >= round(1000 * (told[c] - 1)))
        for l, g in B.GOAL.items(): e = sum(round(1000 * B.LM[u].get(l, 0)) * x[p, u] for u in Q); m.add(e <= round(70000 * (g + tol))); m.add(e >= round(70000 * (g - tol)))
        by = collections.defaultdict(list); bs = collections.defaultdict(list)
        for u in Q: by[Q[u].topic].append(u); bs[Q[u].sec, Q[u].topic].append(u)
        for t, L in by.items(): m.add(sum(x[p, u] for u in L) <= 3)
        for (sec, t), L in bs.items():
            if sec != 'A' and len(L) > 1: m.add(sum(x[p, u] for u in L) <= 1)
    use = {u: x['A', u] + x['B', u] for u in Q}; goal = []
    for u in Q:
        rs = set().union(*(PM['S', u, v] for v in mock)); rp = set().union(*(PM['P', u, v] for v in mock)) - rs; c = clash(u, mock)
        a_ = mk_(rs) or (Q[u].marks if 'S' in c else 0); b_ = mk_(rp) or (.5 * Q[u].marks if 'P' in c and not a_ else 0); goal.append(round(20000 * min(a_, Q[u].marks) + 1500 * min(b_, Q[u].marks)) * use[u]); goal.append((rng.randrange(20) + 900 * (u in SOFT)) * use[u])
        goal.append((0 if u not in inp else -100) * x[inp[u][0], u] if u in inp else 0)
        for v, k in R[u].items():
            if v in Q and u < v: y = m.new_bool_var(f'y{u}{v}'); m.add(y >= use[u] + use[v] - 1); w_ = min(mk_(PM[k, u, v]) or Q[u].marks, mk_(PM[k, v, u]) or Q[v].marks); goal.append(round((20000 if k == 'S' else 1500) * w_) * y)
    m.minimize(sum(goal)); sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = 45; sv.parameters.num_workers = 4; sv.parameters.random_seed = 2031; r = sv.solve(m)
    if r not in (cp_model.OPTIMAL, cp_model.FEASIBLE): raise SystemExit('no draw fits the unit marks')
    N = dict(A); new = {p: [u for u in Q if sv.value(x[p, u]) and not (u in inp and inp[u][0] == p)] for p in 'AB'}; [rng.shuffle(L) for L in new.values()]
    for k, u in A.items():
        if u not in Q or not sv.value(x[k[0], u]): L = new[k[0]]; v = next(v for v in L if BY[v].sec == BY[u].sec); L.remove(v); N[k] = v
    s = total(N); print('   the same demand by section', dict(collections.Counter(BY[u].sec for n, u in enumerate(N.values()) if 'S' in clash(u, mock) + clash(u, set(list(N.values())[:n]))))); um = lambda p, c: sum(dict(B.UM[u]).get(c, 0) for (q, i), u in N.items() if q == p); off = max(abs(um(p, c) - told[c]) for p in 'AB' for c in told); lo = max(abs(sum(B.LM[u].get(l, 0) for (q, i), u in N.items() if q == p) / 70 - g) for p in 'AB' for l, g in B.GOAL.items()); assert len(set(N.values())) == 74 and off <= 1.01 and lo <= tol + .001
    print(f'after ({"the best there is" if r == cp_model.OPTIMAL else "best found in 45 seconds"}): the same demand {s[0]} times, one inside the other {s[1]}; units off by at most {off:.2f}, levels by {100 * lo:.1f} in 100; changed', sum(N[k] != A[k] for k in A), 'of 74')
    for (p, i), u in N.items(): P['papers'][p][i] = u
    P['bank'] = pe_bank(B, P, R, mock, BADQ - {'SQP2627-048-Q02'}); L = [u for x in P['papers'].values() for u in x] + P['bank']; assert len(L) == len(set(L)) and not set(L) & mock
    if write: P['mended'] = '2026-12-26 mend_pe_eng.py, seed 2031'; keep('PHE', P)
    return {k: N[k] for k in A if N[k] != A[k]}

def pe_bank(B, P, R, mock, out_=(), strict=('S',)):
    """the bank by its old rule (expected marks x 1.2, newest first, each size once before a second), with nothing in it that a paper, a mock or another bank question asks in the same or in other words. A smaller demand that stands inside a bigger answer elsewhere (P) stays: without them PE would keep 26 questions"""
    K = B.K; taken = set(mock) | {u for x in P['papers'].values() for u in x}; out = []; short = 0; ord_ = lambda q: (q.kind == 'SQP', -q.year, q.kind != 'MAIN', int(q.no))
    for t, r in sorted(K.FC.items(), key=lambda x: int(x[1]['rank'])):
        want = min(6, max(1, math.ceil(float(r['marks_expected']) * 1.2 - 1e-9))); have = sorted([q for q in B.free if q.topic == t and q.uid not in taken and q.uid not in out_ and q.uid != 'SQP2627-048-Q33' and not any(R[q.uid].get(x) in strict for x in taken) and (q.crop or not q.fig and q.sec != 'D')], key=ord_); pick = []; sizes = sorted({q.marks for q in have}, key=lambda m: ({3: 0, 5: 1, 1: 2, 2: 3, 4: 4}[m]))
        while have and len(pick) < want:
            for m in sizes:
                q = next((q for q in have if q.marks == m), None)
                if q and len(pick) < want:
                    have.remove(q)
                    if not any(R[q.uid].get(x) in strict for x in out + [p.uid for p in pick]): pick.append(q)
        out += [q.uid for q in pick]; short += want - len(pick)
    was = set(P['bank']); print('bank', len(out), 'questions, before', len(was), '; the same as before', len(was & set(out)), '; short of its rule by', short, '; topics without one', sum(not any(K.BY[u].topic == t for u in out) for t in K.FC)); return out

# ---------------------------------------------------------------------------------------------------------------- English
def lines_shared(L):
    """extracts and passages that print the same lines: {uid: {uid: share of the shorter one's runs of four words}}, read by OCR from the cut pictures (kept in work/check/ocr-crops.json)"""
    from concurrent.futures import ThreadPoolExecutor
    from PIL import Image
    F = os.path.join(ROOT, 'work/crops/ENG'); J = json.load(open(os.path.join(F, 'crops.json'))); G = os.path.join(C.OUT, 'ocr-crops.json'); T = json.load(open(G)) if os.path.exists(G) else {}; need = [u for u in L if u not in T and u in J]
    with ThreadPoolExecutor(4) as ex: T.update(zip(need, ex.map(lambda u: C.ocr([Image.open(os.path.join(F, J[u]['file'])).convert('L')]), need)))
    json.dump(T, open(G, 'w')); sh = {}
    for u in L: w = C.words(T.get(u, '')); w = w[:len(w) if re.search(r'-Q0[12]', u) else 140]; sh[u] = {tuple(w[i:i + 4]) for i in range(len(w) - 3)}
    R = collections.defaultdict(dict)
    for i, u in enumerate(L):
        for v in L[:i]:
            r = len(sh[u] & sh[v]) / max(1, min(len(sh[u]), len(sh[v])))
            if r >= .2: R[u][v] = R[v][u] = r
    return R

def eng_mend(write=True):
    import eng_core as E
    R, lost = relations('ENG'); P = plan('ENG'); old_near = E.near; ex = sorted({u.uid for u in E.US if u.q in (7, 8, 9) and u.exam != 'SQP' and u.crop and min(E.TW[u.uid]) == u.uid} | {u.uid for u in E.US if u.uid in {x for p in P['papers'].values() for v in p.values() for x in v} | set(P['bank']) and u.q in (7, 8, 9)} | {u.uid for u in E.US if u.pid in P['mocks'].values() and u.q in (7, 8, 9)}); LS = lines_shared(ex)
    for u, d in LS.items():
        for v in d: R[u].setdefault(v, 'S' if d[v] >= .5 else 'P')
    rep = {}                                                 # a relation read on one copy holds for all of them
    for u in E.US: rep[u.uid] = E.TW[u.uid]
    def rel(u, v): return next((R[a][b] for k in 'SP' for a in rep[u] for b in rep[v] if R.get(a, {}).get(b) == k), None)
    hit = lambda u, L: [k for v in L if v != u for k in [rel(u, v)] if k]
    E.near = lambda u, S: old_near(u, S) or any(rel(u.uid, x.uid) for x in S)
    import plan_eng as B
    mock = [u.uid for u in E.US if u.pid in P['mocks'].values()]; BY = E.BY; rng = random.Random(2031); X11 = {l.split('|')[0][2:].strip() for l in open(os.path.join(D, 'SECRET-relations-English.txt')) if l.startswith('X ')}; ix = {r['n']: r['uid'] for r in csv.DictReader(open(os.path.join(D, 'SECRET-parts-English.csv')))}; BADQ = {ix[re.match(r'\d+', x)[0]] for x in X11 if re.match(r'\d+', x) and re.match(r'\d+', x)[0] in ix}
    L = [(p, q, i, u) for p, g in P['papers'].items() for q, v in g.items() for i, u in enumerate(v)]; now = {(p, q, i): u for p, q, i, u in L}
    def total(N):
        x = list(N.values()); h = [k for n, u in enumerate(x) for k in hit(u, mock) + hit(u, x[:n])]; return h.count('S'), h.count('P')
    print('relations lost', lost, '| before: the same demand', total(now)[0], 'times, one inside the other', total(now)[1]); go = [k for k, u in now.items() if hit(u, mock) or u in BADQ]
    for k, u in reversed(list(now.items())):
        if k not in go and any(rel(u, v) and j not in go for j, v in now.items() if j != k): go.append(k)
    print('places to be changed', len(go), dict(sorted(collections.Counter(int(q) for _, q, _ in go).items()))); N = {k: u for k, u in now.items() if k not in go}; left = 0; other = 0
    for p, q, i in sorted(go, key=lambda k: (-int(k[1]), k)):
        o = BY[now[p, q, i]]; have = [BY[u] for u in N.values()]; same_q = [BY[u] for (a, b, j), u in N.items() if a == p and b == q]; can = [u for u in B.good if u.q == o.q and u.uid not in BADQ and u.uid not in N.values() and not E.near(u, have) and (o.q not in (3, 4, 5, 6) or u.side == o.side and u.kind == o.kind) and (o.q not in (7, 8, 9, 10, 11, 13) or not any(set(u.ch) & set(x.ch) for x in same_q))]
        if o.q == 10: can = [u for u in can if (u.ch[0] in E.POEM) == (o.ch[0] in E.POEM)]
        c = [u for u in can if o.q > 6 and set(u.ch) & set(o.ch)] or can; other += bool(can) and not [u for u in can if set(u.ch) & set(o.ch)] and o.q > 6
        if not c: left += 1; N[p, q, i] = o.uid; continue
        g = E.groups(c); N[p, q, i] = min(rng.choice(sorted(g, key=lambda x: x[0].uid)), key=B.rank).uid
    s = total(N); print(f'after: the same demand {s[0]} times, one inside the other {s[1]}; changed', sum(N[k] != now[k] for k in now), 'of', len(now), '; without another question', left, '; on another chapter', other)
    for (p, q, i), u in N.items(): P['papers'][p][q][i] = u
    def bank(taken):
        """plan_eng.bank's rule (ten different questions for every kind, spread over the chapters, newest first), and nothing in it twice across the kinds either"""
        out, note = [], []; pool = [u for u in B.good if u.uid not in BADQ and not E.near(u, taken)]; ks = collections.OrderedDict()
        for u in sorted(B.good, key=lambda u: u.q): ks.setdefault((u.q, u.kind if (u.q, u.kind) not in ((10, 'evaluation'), (11, 'evaluation'), (11, 'application')) else 'other'), 0)
        for q, k in ks:
            L = [min(g, key=B.rank) for g in E.groups([u for u in pool if u.q == q and (u.kind == k or k == 'other' and u.kind in ('evaluation', 'application'))])]; c = collections.Counter(); pick = []
            while L and len(pick) < 10:
                u = min(L, key=lambda u: (sum(c[x] for x in u.ch) / len(u.ch) if q > 2 else 0, B.rank(u), u.uid)); L.remove(u)
                if old_near(u, out + pick) or any(rel(u.uid, x.uid) == 'S' for x in out + pick): continue      # inside the bank a short answer may be one point of a long one
                pick.append(u); c.update(u.ch if q > 6 else [])
            out += pick; note.append((q, k, len(pick)))
        return out, note
    b, note = bank([BY[u] for u in N.values()]); was = set(P['bank']); P['bank'] = [u.uid for u in b if u.uid not in BADQ]; allu = list(N.values()) + P['bank']; assert len(allu) == len(set(allu)); inside = sum(rel(u, v) == 'S' for i, u in enumerate(P['bank']) for v in P['bank'][:i])
    print('bank', len(P['bank']), 'questions, before', len(was), '; the same as before', len(was & set(P['bank'])), '; asked twice inside it', inside, '; kinds under ten', sum(x[2] < 10 for x in note), 'of', len(note))
    if write: P['mended'] = '2026-12-26 mend_pe_eng.py, seed 2031'; keep('ENG', P)

if __name__ == '__main__':
    c = sys.argv[1]
    if c == 'eng': eng_mend(write='--dry' not in sys.argv)
    if c == 'pe-pairs': pe_pairs()
    if c == 'pe-bank':                                       # the bank alone, on the plan as it stands
        import plan_pe as B
        P = plan('PHE'); R, _ = relations('PHE'); mock = {q.uid for q in B.K.QS if q.pid in B.K.MOCKS.values()}; ix = {r['part']: r['uid'] for r in csv.DictReader(open(os.path.join(D, 'SECRET-parts-PE.csv')))}
        for k, v in judged('PHE').items():
            if v == 'SAME': a, b = tuple(k); R[a][b] = R[b][a] = 'S'
        X = [[z.strip() for z in l[2:].split('|')] for l in open(os.path.join(D, 'SECRET-relations-PE.txt')) if l.startswith('X ')]; bad = {ix[x[0]] for x in X if x[1] == 'wrong' or x[1] == 'doubtful' and B.K.BY[ix[x[0]]].sec == 'A'} - {'SQP2627-048-Q02'}
        P['bank'] = pe_bank(B, P, R, mock, bad); keep('PHE', P)
    if c == 'pe': pe_mend(write='--dry' not in sys.argv, tol=float(sys.argv[sys.argv.index('--tol') + 1]) if '--tol' in sys.argv else .05)
