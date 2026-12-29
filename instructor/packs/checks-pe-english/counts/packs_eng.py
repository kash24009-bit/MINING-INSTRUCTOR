"""English Packs: every number of the Priorities tables and the year tables counted again by the miner's own relations"""
import sys, re, glob, collections, io, contextlib; sys.path[:0] = ['instructor/tools', 'tools']
with contextlib.redirect_stdout(io.StringIO()): exec(open('work/check/list_eng2.py').read().split("for q in (3, 4, 5, 6, 10")[0])
uid = lambda k: f'{k[0]}-Q{k[1]:02d}{k[2]}' + (f'-{k[3]}' if k[3] else ''); CHAP = {k: C.chap(V, uid(k)) for k in U}
# questions of one answer (3 to 6, 10 to 13): clusters by relation, joined when three quarters of the words agree
CLU = {}
for q in (3, 4, 5, 6, 10, 11, 12, 13):
    G = [g for g in groups.values() if g[0][1] == q]; W = [toks(sorted(g)[0]) for g in G]; par = list(range(len(G)))
    def ff(i):
        while par[i] != i: i = par[i]
        return i
    for i in range(len(G)):
        for j in range(i):
            if len(W[i] & W[j]) >= .75 * max(1, len(W[i] | W[j])): par[ff(i)] = ff(j)
    H = collections.defaultdict(list); [H[ff(i)].extend(g) for i, g in enumerate(G)]; CLU[q] = list(H.values())
FAM = lambda r: re.sub(r'^FAM-\S+\s*', '', code(r).get('family', '')) or 'Other questions'; cap = lambda t: t[:1].upper() + t[1:]; MARK = {3: 4, 4: 4, 5: 5, 6: 5, 10: 2, 11: 2, 12: 5, 13: 5}
FORM = {10: 'short answer (2)', 11: 'short answer (2)', 12: 'long answer (5)', 13: 'long answer (5)', 3: 'notice (4)', 4: 'invitation or reply (4)', 5: 'letter (5)', 6: 'article or report (5)'}
ok = bad = 0; tot = collections.Counter(); D = []
half = lambda x: {.25: '¼', .5: '½', 1.5: '1½', 2.5: '2½'}.get(x, f'{x:g}')
NAME = {r['chapter']: r['chapter_name'] for r in V.syl.values()}
for f in sorted(glob.glob('packs/English *Chapter Pack.md')):
    t = open(f).read(); b = re.sub(r"^English (Flamingo Poem|Flamingo Ch|Vistas Ch) \d\d | Chapter Pack\.md$", '', f.split('/')[-1]); ch = next((c for c, n in NAME.items() if n.lower() == b.lower() and int(c) > 6), None)
    T = collections.defaultdict(lambda: [0, 0., set()]); qs = range(7, 14) if ch else (1, 2) if 'Reading' in f else (3, 4, 5, 6)
    for q in qs:
        if q in CLU:
            for g in CLU[q]:
                k = sorted(g)[0]
                if ch and not any(ch in CHAP[x] for x in g): continue
                r = U[k][0]; n = (cap(FAM(r)) if ch else cap(kind(k)), FORM[q]); T[n][0] += 1; T[n][1] += MARK[q]; T[n][2] |= {x[0][:4] for x in g}
        else:
            for r in B:
                if int(r['q_no']) == q and r['rel'] == 'origin' and (not ch or r['chapter'] == ch):
                    m = sum(C.num(x['marks']) for x in V.steps(r)) or 1; n = (cap(FAM(r)), 'part of an extract (1)') if ch else (cap(SK.get(skill(r), skill(r))), f'question {q}: part (1 or 2)'); T[n][0] += 1; T[n][1] += m; T[n][2].add(r['year'])
    rows = re.findall(r'(?m)^\| (?!Kind of|---|Year|\d{4})(.+?) \| (.+?) \| (.+?) \| (\d+) questions? in (\d) of 3 years \((.*?)\) \| \*\*(HIGH|MEDIUM|LOW)\*\* · (\d+)% of the marks here, (\d+) of 57 papers \|$', t); S = sum(x[1] for x in T.values()); seen = set()
    for a, form, mk, n, ny, ys, lv, sh, pp in rows:
        d = T.get((a, form)); seen.add((a, form))
        if not d: bad += 1; D.append((b[:18], a[:50], form, 'not in my count')); continue
        want = (half(d[1]), str(d[0]), str(len(d[2])), ', '.join(sorted(d[2])), f'{100 * d[1] / S:.0f}'); got = (mk, n, ny, ys, sh)
        for i, (x, y) in enumerate(zip(got, want)):
            if x == y: ok += 1
            else: bad += 1; D.append((b[:18], a[:40], form, ['marks', 'questions', 'years', 'which', 'share'][i], x, y))
    miss = [k for k in T if k not in seen]; tot['rows'] += len(rows); tot['ideas of mine without a row'] += len(miss)
    for k in miss: D.append((b[:18], 'missing', k, T[k][0]))
print('numbers right', ok, 'wrong', bad, dict(tot)); print(collections.Counter(d[3] if len(d) > 4 else d[1] for d in D)); [print(d) for d in D[:int(sys.argv[1]) if len(sys.argv) > 1 else 14]]
