"""English Packs and Banks with 2022 to 2026, checked by code that shares nothing with the builder (eng_core, build_eng_units): questions
are joined by the miner's own relations and by equal words, not by the builder's text likeness; every number of the Priorities tables is
counted again, every labelled question of the Banks is held against the vault (words, scheme lines, marks), and every question of the vault
must stand in its Bank or be like one that is kept for a paper or mock. Prints counts and free questions only.
usage: python3 instructor/packs/checks-pe-english/counts/eng5.py [how many differences to show] [share of equal words from which two questions count as one]; JOIN=builder before it takes the builder's joins, so what still differs has another cause"""
import sys, re, glob, json, collections, os; sys.path[:0] = ['instructor/tools', 'tools']
import check_pe_eng as C, mi
V = C.vault('ENG'); num = C.num; REG = {r['code']: r for r in mi.load_table('ENG', 'j/REGISTRY.csv')}; CL = {c['instance_id']: c['code'] for c in mi.load_table('ENG', 'j/CLASSIFY.csv')}; SHOW = int(sys.argv[1]) if len(sys.argv) > 1 else 12; NEAR = float(sys.argv[2]) if len(sys.argv) > 2 else .6
NAME = {r['chapter']: r['chapter_name'] for r in V.syl.values() if r['status'] == 'IN'}; OK = [r for r in V.I if r['vi_alt'] != 'y' and r['syllabus_status'] == 'IN']
def slot(r):
    q, v = int(r['q_no']), int(r['chapter']) >= 20
    if r['year'] == '2022': return {1: 1, 2: 2, 3: 4, 4: {'JOB': 5, 'RPT': 6}.get(r['q_type']), 5: 10 + v, 6: 12 + v}[q]
    return 12 + v if r['year'] == '2023' and q in (12, 13) else q
def key(r):
    q = int(r['q_no']); alone = q in (5, 6) if r['year'] == '2022' else q in (10, 11); return (r['paper_id'], q, r['side'], r['part'].lower() if alone else '')
U = collections.OrderedDict()
for r in OK: U.setdefault(key(r), []).append(r)
def lab(k):
    r = U[k][0]; tail = f' · Q{k[1]}' + (f'({k[2]})' if k[2] else '') + (f'({k[3]})' if k[3] else '')
    if r['exam'] == 'SQP': return 'Sample paper 2026-27' + tail
    comp = r['exam'] == 'COMPT' or r['paper_id'].startswith('T2-2022C'); return f"{'Compartment' if comp else 'Board'} {r['year']}{' Term 2' if r['year'] == '2022' else ''} · {r['paper_code']}" + tail
BYL = {lab(k): k for k in U}; assert len(BYL) == len(U)
SLOT = {k: slot(v[0]) for k, v in U.items()}
def paid(k):
    """marks the paper itself prints for this question"""
    r = U[k][0]; m = num(r['q_marks_printed'])
    if SLOT[k] in (10, 11): return 2
    if r['year'] == '2022' and k[1] == 6: return m / 2
    return m
def chaps(k):
    s = {U[k][0]['chapter']}
    for r in U[k]: s |= set(re.findall(r'\d\d', (re.search(r'also_chapter=([^;]*)', r['extra'] or '') or [0, ''])[1]))
    return s
def root(r):
    seen = set()
    while r['rel'] != 'origin' and r['rel_to'] in V.by and r['instance_id'] not in seen: seen.add(r['instance_id']); r = V.by[r['rel_to']]
    return r
code = lambda r: REG.get(CL.get(r['instance_id']) or CL.get(root(r)['instance_id'], ''), {}); fam = lambda r: re.sub(r'^FAM-\S+\s*', '', code(r).get('family', '')); skill = lambda r: (re.search(r'skill=([\w -]+)', code(r).get('note', '')) or [0, '?'])[1].strip(); cap = lambda t: t[:1].upper() + t[1:]
lead = lambda t: re.sub(r'(Attempt|Answer) any (one )?(of the )?(two|following)[^.:]*[.:]', ' ', t, flags=re.I)
T = {k: set(C.toks(lead(' '.join(r['stem'] for r in rs)))) for k, rs in U.items()}
P = {k: k for k in U}
def f(x):
    while P[x] != x: x = P[x]
    return x
for k, rs in U.items():
    for r in rs:
        o = key(root(r))
        if o in U and o != k: P[f(k)] = f(o)
one = [k for k in U if SLOT[k] in (3, 4, 5, 6, 10, 11, 12, 13) and U[k][0]['exam'] != 'SQP']; by_s = collections.defaultdict(list); [by_s[SLOT[k]].append(k) for k in one]
for L in by_s.values():
    for i, a in enumerate(L):
        for b in L[:i]:
            if f(a) != f(b) and len(T[a] & T[b]) >= NEAR * max(1, len(T[a] | T[b])): P[f(a)] = f(b)
plain = lambda k: f'{k[0]}-Q{k[1]:02d}{k[2]}' + (f'-{k[3]}' if k[3] else ''); BYU = {plain(k): k for k in U}
for a, b in re.findall(r"([^\s']+-Q\d\d[^\s']*)=([^\s']+-Q\d\d[^\s']*)", open('instructor/tools/eng_core.py').read()): P[f(BYU[a])] = f(BYU[b])      # pairs read by eye as one question: the only thing taken over from the builder, as a list
if os.environ.get('JOIN') == 'builder':                      # only to see whether any difference has another cause than which questions count as one
    import eng_core as E
    P = {k: k for k in U}; [P.__setitem__(f(BYU[u.uid]), f(BYU[g[0].uid])) for q in E.MARKS for g in E.groups([u for u in E.US if u.q == q and u.exam != 'SQP']) for u in g]
G = collections.defaultdict(list); [G[f(k)].append(k) for k in U if U[k][0]['exam'] != 'SQP']
YRS = ('2022', '2023', '2024', '2025', '2026'); can22 = {c for k in U if k[0].startswith('T2') for c in chaps(k)}; half = lambda x: {.25: '¼', .5: '½', 1.5: '1½', 2.5: '2½'}.get(x, f'{x:g}')
FORM = {10: 'short answer (2)', 11: 'short answer (2)', 12: 'long answer (5)', 13: 'long answer (5)', 3: 'notice (4)', 4: 'invitation or reply (4)', 5: 'letter (5)', 6: 'article or report (5)'}
SK = {'detail': 'find a fact or detail', 'inference': 'say what it suggests (inference)', 'word-meaning': 'meaning of a word or phrase', 'evidence-line': 'give the line or phrase that shows it', 'purpose': 'why the writer says or uses it', 'device': 'name or explain a device: image, symbol, irony', 'evaluation': 'judge or evaluate', 'character': 'a character: traits, feelings', 'application': 'apply it to a new example', 'tone': 'tone or mood', 'main-idea': 'the main idea', 'comparison': 'compare', 'data': 'read the table or chart'}
def kind(k):
    r = U[k][0]; q = SLOT[k]; F = code(r).get('family', '')
    return {3: 'notice: an event or meeting' if 'FAM-03-02' in F else 'notice: a request to readers' if 'FAM-03-03' in F else 'notice: a change, a service or a rule', 4: 'invitation' if r['q_type'] == 'INV' else 'reply: regret' if 'decline' in F else 'reply: acceptance', 5: 'letter to the editor' if r['q_type'] == 'EDT' else 'job application with bio-data', 6: 'article' if r['q_type'] == 'ART' else 'report'}[q]
plan = json.load(open('instructor/predictions/2027/eng-plan.json')); uid = lambda k: f'{k[0]}-Q{k[1]:02d}{k[2]}' + (f'-{k[3]}' if k[3] else ''); KEPT = {x for p in plan['papers'].values() for v in p.values() for x in v}; kept = [k for k in U if uid(k) in KEPT or k[0] in plan['mocks'].values()]
def like_kept(k):
    if any(f(k) == f(x) for x in kept): return True
    if SLOT[k] < 10 and SLOT[k] not in (3, 4, 5, 6): return any(len(set(C.toks(r['stem'] + ' ' + r['options'])) & set(C.toks(s['stem'] + ' ' + s['options']))) >= .5 * max(1, min(len(set(C.toks(r['stem'] + ' ' + r['options']))), len(set(C.toks(s['stem'] + ' ' + s['options']))))) for x in kept if SLOT[x] == SLOT[k] and chaps(x) & chaps(k) for r in U[k] for s in U[x])
    return any(len(T[k] & T[x]) >= .45 * max(1, min(len(T[k]), len(T[x]))) for x in kept if SLOT[x] in ((SLOT[k],) if SLOT[k] < 7 else (10, 11, 12, 13)))
def outside(t):
    o, d = [], 0
    for c in t:
        if c in '([': d += 1
        if d == 0: o.append(c)
        if c in ')]' and d: d -= 1
    return ''.join(o)
ok = bad = 0; tot = collections.Counter(); D = []; B = collections.Counter(); lost = []
for pf in sorted(glob.glob('packs/English *Chapter Pack.md')):
    t = open(pf).read(); b = re.sub(r'^English (Flamingo Poem|Flamingo Ch|Vistas Ch) \d\d | Chapter Pack\.md$', '', os.path.basename(pf)); ch = next((c for c, n in NAME.items() if n.lower() == b.lower() and int(c) > 6), None); qs = range(7, 14) if ch else (1, 2) if 'Reading' in pf else (3, 4, 5, 6)
    I = collections.defaultdict(lambda: [0, 0., set(), 0]); mine = [g for g in G.values() if SLOT[g[0]] in qs and (not ch or any(ch in chaps(x) for x in g))]
    for g in mine:
        q = SLOT[g[0]]; new = sorted(g, key=lambda k: (-int(U[k][0]['year']), U[k][0]['exam'] == 'COMPT' or 'C-' in k[0], k[0]))[0]
        if q in FORM: d = I[(cap(fam(U[new][0])) if ch else cap(kind(new)), FORM[q])]; d[0] += 1; d[1] += paid(new); d[2] |= {U[x][0]['year'] for x in g}
        else:
            for k in g:
                for r in U[k]:
                    if root(r) is r: d = I[(cap(fam(r)), 'part of an extract (1)') if ch else (cap(SK.get(skill(r), skill(r))), f'question {q}: part (1 or 2)')]; d[0] += 1; d[1] += sum(num(x['marks']) for x in V.steps(r)) or 1; d[2].add(r['year'])
    for n_ in [n_ for n_ in I if n_[1] == FORM[12]]:           # one text or two
        newest = [sorted(g, key=lambda k: (-int(U[k][0]['year']), U[k][0]['exam'] == 'COMPT' or 'C-' in k[0], k[0]))[0] for g in mine if SLOT[g[0]] == 12]; two = {len(chaps(x)) > 1 for x in newest if (cap(fam(U[x][0])), FORM[12]) == n_}
        if len(two) == 1: I[(n_[0], FORM[12] + (', with another text' if two == {True} else ', on this text alone'))] = I.pop(n_)
    S = sum(x[1] for x in I.values()); seen = set()
    for a, form, mk, n, ny, of, ys, lv, sh, pp, al in re.findall(r'(?m)^\| (?!Kind of|---|Year|\d{4})(.+?) \| (.+?) \| (.+?) \| (\d+) questions? in (\d) of (\d) years \((.*?)\) \| \*\*(HIGH|MEDIUM|LOW)\*\* · (\d+)% of the marks here, (\d+) of (\d+) papers \|$', t):
        d = I.get((a, form)); seen.add((a, form)); tot['rows'] += 1
        if not d: bad += 1; D.append((b[:16], a[:46], form, 'not in my count')); continue
        ask22 = not ch and form[:6] not in ('notice',) and a not in ('Article', 'Letter to the editor') or ch in can22 and 'extract' not in form; want = (half(d[1]), str(d[0]), str(len(d[2])), str(4 + bool(ask22)), ', '.join(sorted(d[2])), f'{100 * d[1] / S:.0f}', str(75 + 18 * bool(ask22)))
        for w, x, y in zip(('marks', 'questions', 'years', 'of years', 'which', 'share', 'papers in all'), (mk, n, ny, of, ys, sh, al), want):
            if x == y: ok += 1
            else: bad += 1; D.append((b[:16], a[:46], form, w, 'printed', x, 'mine', y))
    for k in I:
        if k not in seen: bad += 1; D.append((b[:16], 'no row for', k, I[k][0]))
    bf = pf.replace('Pack.md', 'Bank.md'); bt = open(bf).read(); shown = set()
    for x in re.split(r'(?m)^\*\*(?=(?:Board|Compartment|Sample paper) )', bt)[1:]:
        h, _, body = x.partition('\n'); m = re.match(r'(.*?) · ([\d½¼¾]+) marks', h); k = BYL.get(m[1]) if m else None; B['questions'] += 1
        if not k: B['label unknown'] += 1; D.append(('label', h[:80])); continue
        shown.add(f(k)); body = re.split(r'(?m)^## ', body)[0]; W = set(C.words(body)); big = re.sub(r'[^a-z0-9]', '', C.fold(body)); st = [s for r in U[k] for s in V.steps(r)]
        miss = [y for r in U[k] for y in C.words(lead(C.bare(r['stem'])) + ' ' + C.bare(r['options'])) if not C.near_word(y, W, big)]
        if miss: B['words of the question missing'] += 1; D.append(('question', lab(k), miss[:6]))
        a = [y for s in st for y in C.words(outside(s['step_text'])) if y not in ('ans', 'step', 'marks', 'mark', 'total', 'printed') and not C.near_word(y, W, big)]
        if len(a) > 2: B['words of the scheme missing'] += 1; D.append(('scheme', lab(k), a[:8]))
        if abs(C.val(m[2]) - paid(k)) > 1e-6: B['marks of the question wrong'] += 1; D.append(('marks', lab(k), m[2], paid(k)))
        pr, vm = sum(C.val(z) or 0 for z in re.findall(r'\*\*\[([\d½¼¾]+)\]\*\*', body)), sum(num(s['marks']) for s in st)
        if abs(pr - vm) > 1e-6: B['marks of the lines wrong'] += 1; D.append(('line marks', lab(k), pr, vm))
    for g in mine:
        if f(g[0]) not in shown: B['not in the Bank'] += 1; (B.update(['like a kept one']) if any(like_kept(k) for k in g) else lost.append((b[:16], lab(sorted(g)[0]))))
# every line of a Pack that names its source: its words must stand in that source (question, options, passage, scheme)
PAT = re.compile(r"(?:Board|Compartment) \d{4}(?: Term 2)? · [\w/]+ · Q\d+(?:\([ABivxa-f]+\))?|Sample paper 2026-27 · Q\d+(?:\([ABivxa-f]+\))?"); FIG = collections.defaultdict(str); [FIG.__setitem__(x['instance_id'], FIG[x['instance_id']] + ' ' + x['description']) for x in mi.load_table('ENG', 'l1/FIGURES.csv')]; VC = {}; Pq = collections.Counter(); badl = []
LAY = set('whole this alone another text also paid any mark marks board compartment sample term short long answer question questions bank its scheme line lines more with and in the of or from first asking times time years year watch medium high low kept every free full here extract poem prose texts two part parts one all his her last lesson lost spring deep water rattrap indigo poets pancakes interview going places mother sixty six keeping quiet thing beauty roadside stand aunt jennifer tigers third level tiger king journey end earth enemy face memories childhood notice invitation reply letter article report'.split())
def vocab(k):
    t = ' '.join(' '.join([r['stem'], r['options'], r['extra'] or '', FIG[r['instance_id']], V.case.get(r['case_id'], {}).get('context', ''), ' '.join(s['step_text'] + ' ' + s['alt_accepted'] for s in V.steps(r))]) for r in U[k]); return set(C.words(t)), re.sub(r'[^a-z0-9]', '', C.fold(t))
for pf in sorted(glob.glob('packs/English *Chapter Pack.md')):
    L = open(pf).read().split('\n')
    for i, l in enumerate(L):
        S_ = [x for x in dict.fromkeys(PAT.findall(l))]
        if not S_ or l.startswith('|'): continue
        Pq['lines with a source'] += 1; S_ = [y for x in S_ for y in ([x] if x in BYL else [z for z in BYL if re.fullmatch(re.escape(x) + r'\([A-Ba-f]\)', z)] or [x])]; un = [x for x in S_ if x not in BYL]
        if un: Pq['source unknown'] += 1; badl.append(('source', un[:2])); continue
        block = [l]
        if 'Model question' in l:
            j = i + 1
            while j < len(L) and L[j].startswith('    '): block.append(L[j]); j += 1
        body = ' '.join(block); W, B_ = set(), ''
        for x in S_:
            if x not in VC: VC[x] = vocab(BYL[x])
            W |= VC[x][0]; B_ += VC[x][1]; body = body.replace(x, ' ').replace(re.sub(r'\([A-Ba-f]\)$', '', x), ' ')
        fw = [y for y in C.words(re.sub(r'\*\*[^*]*\*\*|\*\([^)]*\)\*', ' ', body)) if len(y) > 2 and y not in LAY and not re.fullmatch(r'20\d\d', y) and not C.near_word(y, W, B_)]
        if fw: Pq['with a word its source does not have'] += 1; badl.append((os.path.basename(pf)[8:30], S_[0], fw[:8], l.strip()[:120]))
print('Pack quotes:', dict(Pq)); [print('  ', x) for x in badl[:SHOW]]
print('Priorities tables:', tot['rows'], 'rows, numbers equal', ok, 'different', bad); print('Banks:', dict(B), '| neither in the Bank nor like a kept one:', len(lost)); [print('  ', d) for d in (D + lost)[:SHOW]]
