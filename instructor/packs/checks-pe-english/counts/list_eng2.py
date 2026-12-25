import sys, re, json, collections; sys.path[:0] = ['instructor/tools', 'tools']
exec(open('work/check/list_eng.py').read().split("ok = bad = 0")[0])
toks = lambda k: set(C.toks(' '.join(re.sub(r'(Attempt|Answer) any (one )?of the (two|following)[^.:]*[.:]', '', r['stem'], flags=re.I) for r in U[k])))
POEM = {f'{i:02d}' for i in range(15, 20)}
def kind(k):
    r = U[k][0]; q = k[1]; fam = code(r).get('family', ''); t = r['q_type']
    if q == 3: return 'notice: an event or meeting' if 'FAM-03-02' in fam else 'notice: a request to readers' if 'FAM-03-03' in fam else 'notice: a change, a service or a rule'
    if q == 4: return 'invitation' if t == 'INV' else 'reply: regret' if 'decline' in fam else 'reply: acceptance'
    if q == 5: return 'letter to the editor' if t == 'EDT' else 'job application with bio-data'
    if q == 6: return 'article' if t == 'ART' else 'report'
    if q == 12: n = sum(c in POEM for c in C.chap(V, f'{k[0]}-Q12{k[2]}')); return 'two poems' if n >= 2 else 'a poem and a prose text' if n else 'two prose texts'
    return {'character': 'a character: traits, feelings, change', 'theme': 'the theme or message', 'incident': 'an incident: what happens and why', 'device': 'an image, symbol, irony or other device', 'comparison': 'a comparison', 'application': 'apply it to a new situation', 'evaluation': 'judge or evaluate'}.get(skill(r), skill(r))
for q in (3, 4, 5, 6, 10, 11, 12, 13):
    G = [g for g in groups.values() if g[0][1] == q]; W = [toks(sorted(g)[0]) for g in G]; par = list(range(len(G)))
    def ff(i):
        while par[i] != i: i = par[i]
        return i
    for i in range(len(G)):
        for j in range(i):
            if len(W[i] & W[j]) >= .75 * max(1, len(W[i] | W[j])): par[ff(i)] = ff(j)
    H = collections.defaultdict(list); [H[ff(i)].extend(g) for i, g in enumerate(G)]; n = len(H); y = collections.defaultdict(collections.Counter); c = collections.Counter()
    for g in H.values():
        k = kind(sorted(g)[0]); c[k] += 1
        for z in {x[0][:4] for x in g}: y[k][z] += 1
    x = pages[q]; pr = int(re.search(r'\((\d+) different questions', x)[1]); print(f'Q{q}: printed {pr}, counted {n}')
    for k, v in c.most_common():
        row = re.search(re.escape(k) + r'\n(\d+)\n(\d+)\n(\d+)\n(\d+)\n(\d+)%', x); got = [int(a) for a in row.groups()] if row else None; want = [y[k][z] for z in ('2024', '2025', '2026')] + [v, round(100 * v / n)]
        print('   ', k, 'printed', got, 'counted', want, '' if got == want else '<<<')
