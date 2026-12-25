"""control numbers of 'English 2027 · What to learn first', counted again from the vault by the miner's own relations (shuffle -> origin), not by the builder's text likeness"""
import sys, re, collections; sys.path[:0] = ['instructor/tools', 'tools']
import check_pe_eng as C, mi
V = C.vault('ENG'); REG = {r['code']: r for r in mi.load_table('ENG', 'j/REGISTRY.csv')}; CL = {c['instance_id']: c['code'] for c in mi.load_table('ENG', 'j/CLASSIFY.csv')}
B = [r for r in V.I if r['exam'] != 'SQP']; print('papers', len({r['paper_id'] for r in B}), dict(sorted(collections.Counter(r['year'] for r in {x['paper_id']: x for x in B}.values()).items())))
def root(r):
    s = set()
    while r['rel'] != 'origin' and r['rel_to'] in V.by and r['instance_id'] not in s: s.add(r['instance_id']); r = V.by[r['rel_to']]
    return r
code = lambda r: REG.get(CL.get(r['instance_id']) or CL.get(root(r)['instance_id'], ''), {})
skill = lambda r: (re.search(r'skill=([\w -]+)', code(r).get('note', '')) or [0, '?'])[1].strip()
SK = {'detail': 'find a fact or detail', 'inference': 'say what it suggests (inference)', 'word-meaning': 'meaning of a word or phrase', 'evidence-line': 'give the line or phrase that shows it', 'purpose': 'why the writer says or uses it', 'device': 'name or explain a device: image, symbol, irony', 'evaluation': 'judge or evaluate', 'character': 'a character: traits, feelings', 'application': 'apply it to a new example', 'tone': 'tone or mood', 'main-idea': 'the main idea', 'comparison': 'compare', 'data': 'read the table or chart'}
# units and their clusters by the miner's relation
key = lambda r: (r['paper_id'], int(r['q_no']), r['side'], r['part'].lower() if int(r['q_no']) in (10, 11) else ''); U = collections.defaultdict(list)
for r in B: U[key(r)].append(r)
P = {k: k for k in U}
def f(x):
    while P[x] != x: x = P[x]
    return x
for k, rs in U.items():
    for r in rs:
        o = key(root(r))
        if o in U and o != k: P[f(k)] = f(o)
groups = collections.defaultdict(list)
for k in U: groups[f(k)].append(k)
T = open('work/check/list-eng.txt').read(); pages = {}
for x in re.split(r'(?m)^--- page \d+\n', T)[1:]: q = int(re.search(r'Question (\d+) ·', x)[1]); pages[q] = x
ok = bad = 0
for q in range(1, 14):
    x = pages[q]; G = [g for g in groups if g[1] == q]
    if q in (1, 2, 7, 8, 9):
        O = [r for r in B if int(r['q_no']) == q and r['rel'] == 'origin']; c = collections.Counter(SK.get(skill(r), skill(r)) for r in O); y = collections.Counter((SK.get(skill(r), skill(r)), r['year']) for r in O); n = len(O)
        m = re.search(r'\((\d+) different questions, (\d+) (?:passages|extracts)', x); head = (int(m[1]), int(m[2])); mine = (n, len(G))
        print(f'Q{q}: printed {head}, counted again {mine}')
        for k, v in c.items():
            row = re.search(re.escape(k) + r'\n(\d+)\n(\d+)\n(\d+)\n(\d+)\n(\d+)%', x); want = [y[k, z] for z in ('2024', '2025', '2026')] + [v, round(100 * v / n)]; got = [int(a) for a in row.groups()] if row else None
            if got == want: ok += 5
            else: bad += 1; print('   differs', k, got, want)
        ty = collections.Counter(r['q_type'] for r in O); print('   forms', dict(ty), '| printed:', ' '.join(re.search(r'In which form\n(.*?)\nHow the scheme', x, re.S)[1].split())[:230])
    else:
        m = re.search(r'\((\d+) different questions', x); print(f'Q{q}: printed {m[1]} different questions, by the miner\'s relations {len(G)}, units {sum(k[1] == q for k in U)}')
print('table numbers equal', ok, 'rows that differ', bad)
