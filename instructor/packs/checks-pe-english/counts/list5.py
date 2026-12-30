"""every number of 'English 2027 · What to learn first' (2022 to 2026) counted again from the vault with the separate reading of eng5.py.
usage: JOIN=builder python3 instructor/packs/checks-pe-english/counts/list5.py"""
import sys, re, collections, os; sys.argv = sys.argv[:1] + ['0', '.6']
exec(open('instructor/packs/checks-pe-english/counts/eng5.py').read().split('def outside')[0])
import pymupdf
D = pymupdf.open('instructor/predictions/2027/Kashvi · English 2027 · What to learn first.pdf'); POEM = {f'{i:02d}' for i in range(15, 20)}
SK2 = {'character': 'a character: traits, feelings, change', 'theme': 'the theme or message', 'incident': 'an incident: what happens and why', 'device': 'an image, symbol, irony or other device', 'comparison': 'a comparison', 'application': 'apply it to a new situation', 'evaluation': 'judge or evaluate'}
def name(k):
    q = SLOT[k]
    if q < 7: return kind(k)
    if q == 12:
        c = chaps(k); n = len(c & POEM); return ('one poem' if n else 'one prose text') if len(c) == 1 else 'two poems' if n > 1 else 'a poem and a prose text' if n else 'two prose texts'
    return SK2.get(skill(U[k][0]), skill(U[k][0]))
newest = lambda g: sorted(g, key=lambda k: (-int(U[k][0]['year']), U[k][0]['exam'] == 'COMPT' or 'C-' in k[0], k[0]))[0]; ok = bad = 0
for i, p in enumerate(D):
    q = i + 1; t = p.get_text(); rows = {m[0].replace('\n', ' '): m[1:] for m in re.findall(r'(?m)^([a-z][^\n]*)\n(\d+|–)\n(\d+|–)\n(\d+)\n(\d+)\n(\d+)\n(\d+)\n(\d+)%$', t)}; c = collections.defaultdict(collections.Counter); tot = collections.Counter()
    if q in (1, 2, 7, 8, 9):
        for k in U:
            if SLOT[k] == q and U[k][0]['exam'] != 'SQP':
                for r in U[k]:
                    if r['rel'] == 'origin': n = SK.get(skill(r), skill(r)); c[n][r['year']] += 1; tot[n] += 1
    else:
        for g in G.values():
            if SLOT[g[0]] == q:
                n = name(newest(g)); tot[n] += 1
                for y in {U[x][0]['year'] for x in g}: c[n][y] += 1
    n = sum(tot.values()); head = int(re.search(r'\((\d+) different questions', t)[1]); ok += head == n; bad += head != n
    if head != n: print('Q', q, 'printed', head, 'counted', n)
    for k, v in tot.items():
        want = [str(c[k][y]) for y in YRS] + [str(v), f'{100 * v / n:.0f}']; got = list(rows.get(k, [])); 
        if got and got[0] == '–' and want[0] == '0': want[0] = '–'
        e = sum(a == b for a, b in zip(got, want)); ok += e; bad += 7 - e
        if e < 7: print('Q', q, k, 'printed', got, 'counted', want)
    if set(rows) - set(tot): bad += 1; print('Q', q, 'printed only', set(rows) - set(tot))
print('list: numbers equal', ok, 'different', bad)
