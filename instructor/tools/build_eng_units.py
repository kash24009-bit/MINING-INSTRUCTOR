#!/usr/bin/env python3
"""build_eng_units.py - a Chapter Pack and a Chapter Bank for every English Core (301) chapter, one for reading, one for writing
(MI-00 D18 · 6, MI-07), by code. Ideas are the verified pattern families of the English vault. In front stands "Priorities": the levels
go to the kinds of question inside the chapter, never to the chapter. What stands in her prediction papers or mocks, or reads nearly
the same, is counted and never quoted. Years 2022 to 2026; a year counts only where its papers could ask (2022 was the Term 2 paper,
MI-00 D20, L-58). usage: python3 instructor/tools/build_eng_units.py [07 08 ... reading writing]"""
import collections, csv, json, os, re, sys, zlib
import eng_core as E, scheme_text as ST
import priority_eng as PE_                                   # examples and "words that earn" use the same reading of the schemes
TODAY = '2026-12-30'; YS = ('2022', '2023', '2024', '2025', '2026'); PLAN = json.load(open(os.path.join(E.ROOT, 'instructor/predictions/2027/eng-plan.json')))
SECRET = [E.BY[x] for p in PLAN['papers'].values() for v in p.values() for x in v] + [u for u in E.US if u.pid in PLAN['mocks'].values()]
def runs(r, n=5):
    w = re.findall(r'[a-z0-9]{2,}', re.sub(r"(attempt|answer) any (one )?of the (two|following)[^.:]*[.:]|choose the correct option|select the (correct|most appropriate)? ?option[^.:]*[.:]?|complete the (following )?(sentence|statement)[^.:]*[.:]|read the assertion.*?(?=assertion\s*:)", ' ', (r['stem'] + ' ' + (r['options'] or '')).lower().replace("’", "'"))); return {tuple(w[i:i + n]) for i in range(len(w) - n + 1)} or {tuple(w)}
def answer(u, i, n=5):
    """runs of five words of the scheme's content lines for part i; nothing when the answer is short (a letter, a word)"""
    w = re.findall(r'[a-z0-9]{2,}', ' '.join(ST.strip(s['step_text']) for s in u.steps[i] if s['step_kind'] not in ('accuracy', 'organisation', 'format')).lower().replace("’", "'").replace("'", '')); return {tuple(w[j:j + n]) for j in range(len(w) - n + 1)} if len(w) > 12 else set()
KEPT = collections.defaultdict(list); KEPT_A = collections.defaultdict(list)      # by chapter: what the kept questions print, and what their schemes pay for
for u in SECRET:
    for i, r in enumerate(u.rows): KEPT[r['chapter']].append(runs(r)); KEPT_A[r['chapter']].append(answer(u, i))
def alike(a, b):
    """share of equal content words of two literature questions of one chapter and one family"""
    if not set(a.ch) & set(b.ch) or E.code(a.rows[0]).get('family') != E.code(b.rows[0]).get('family'): return 0
    x, y = E._content(a), E._content(b); return len(x & y) / max(1, len(x | y))
def copied(u):
    """a part or question that reads like one of a kept question of the same chapter: three fifths of its runs of five words; an extract also when its answer does"""
    if u.exam != 'SQP' and u.q in (7, 8, 9) and any(len(a & b) >= max(6, .6 * min(len(a), len(b))) for i, r in enumerate(u.rows) for a in [answer(u, i)] for b in KEPT_A[r['chapter']]): return True
    return u.exam != 'SQP' and u.q > 2 and any(len(a & b) >= .6 * min(len(a), len(b)) for r in u.rows for a in [runs(r)] for b in KEPT[r['chapter']])
HID = set().union(*(E.TW[u.uid] for u in SECRET)) | {u.uid for u in SECRET} | {u.uid for u in E.US if copied(u)} | {u.uid for u in E.US if u.exam != 'SQP' and u.q >= 10 and any(alike(u, k) >= .42 for k in SECRET if k.q == u.q)}; NP = {y: len({u.pid for u in E.US if u.year == y and u.exam != 'SQP'}) for y in YS}; ALL = sum(NP.values()); T2CH = sorted(c for c in E._CHS['2022'] if c in E.CH and int(c) > 6); NAMES = [E.CH[c] for c in T2CH]
nyears = lambda n, m: f'{n} of {m} years'
one = lambda t: re.sub(r'\s+', ' ', t or '').strip(); fam = lambda r: re.sub(r'^FAM-\S+\s*', '', E.code(r).get('family', '')) or 'Other questions'; half = E.half
FORM = {7: 'poem extract', 8: 'extract', 9: 'extract', 10: 'short answer (2)', 11: 'short answer (2)', 12: 'long answer (5)', 13: 'long answer (5)', 1: 'part of the passage', 2: 'part of the passage', 3: 'notice (4)', 4: 'invitation or reply (4)', 5: 'letter (5)', 6: 'article or report (5)'}
cap = lambda t: t[:1].upper() + t[1:]
def stem(r): return one(re.sub(r'(Attempt|Answer) any (one )?of the (two|following)[^.:]*[.:]', '', r['stem'], flags=re.I) + (' ' + ' · '.join(o.strip() for o in r['options'].split(' | ')) if r['options'] else ''))
def lines(r, steps, notes=False):
    out = []
    for s in steps:
        t = one(ST.strip(s['step_text'])); t = re.sub(r'^Step\s*-?\d+\s*[:,]\s*', '', t); t = re.sub(r'\s*[\[(][^\[\]()]*\bon p\d+\b[^\[\]()]*[\])]?', '', t); n = E.num(s['marks']); a = ST.also(s['alt_accepted']) if s['alt_accepted'].strip() else ''; a = '; '.join(x for x in (a, ST.lent(s)) if x)
        t = re.sub(r'^(Format|Content|Expression|Organisation|Accuracy)\b[\s–-]*\d?(\.5)?\s*(marks?)?[\s:–-]*', lambda m: m[1] + ': ', t, flags=re.I); t = re.sub(r'^(Format|Content|Expression): (?:(?:FORMAT|EXPRESSION|Format|Expression|Content)\b[\s:–-]*(?:1[\s–-]+)?)+', r'\1: ', t)
        m = re.match(r'^(Format|Content|Expression|Organisation|Accuracy): \[\s*(.*?)\s*\]?$', t, re.S)
        if m and m[2].count('[') == m[2].count(']'): t = f'{m[1]}: {m[2]}'       # the scheme's square brackets around a whole line
        t = re.sub(r'^(Format|Expression|Content|Organisation|Accuracy): (?:(?:FORMAT|EXPRESSION|CONTENT|ORGANI[SZ]ATION|ACCURACY)\b\s*:?\s*[-–]?\s*(?:1\s*[-–])?\s*:?\s*)+(?=\S)', r'\1: ', t, flags=re.I)
        if t or n: out.append((s['step_kind'], t.strip(' :') if t.endswith(': ') else t, n, a))
    return out
def md(r, steps): return [f"{t}{f' **[{half(n)}]**' if n else ''}{f' *({a})*' if a and a.strip('() ').lower() not in t.lower() else ''}" for _, t, n, a in lines(r, steps)]
def short(t, n): return t if len(t) <= n else t[:n].rsplit(' ', 1)[0] + ' …'
FREE_AT = {q: {(u.year, u.pid.split('-')[-1]) for u in E.US if u.q == q} - {(u.year, u.pid.split('-')[-1]) for u in E.US if u.q == q and u.uid in HID} for q in range(1, 14)}
def refs_ok(clause, q):
    """a note on a pattern may tell about one paper: kept only when nothing of that paper's question of this number is kept for her"""
    m = re.findall(r'(20\d\d)[^;()]*?papers? ([\dS]{3}(?:(?:, | and )[\dS]{3})*)', clause); free = FREE_AT[q]
    return bool(m) and all((y, p) in free for y, ps in m for p in re.findall(r'[\dS]{3}', ps))

NOTE = re.compile(r'printed (?:p\d|once|beside|after|at the|in FL)|TRANSFERRED|FL-\w+|\bon p\d+\b|kind accuracy|never asked|letter and words|question cell|\(sic\)')
def once(tr):
    """the same trap told of several papers is one line, the papers behind it in one bracket"""
    d = collections.OrderedDict()
    for x in tr:
        m = re.match(r'^(.*\S)\s*\(([^()]*\d[^()]*)\)$', x, re.S); a, b = (m[1], m[2]) if m else (x, ''); L = d.setdefault(a[:1].lower() + a[1:], [a, []]); L[1] += [b] if b and b not in L[1] else []
    return [a + (f" ({'; '.join(b)})" if b else '') for a, b in d.values()]

def group_units(chs, qs): return [u for u in E.US if u.q in qs and (not chs or any(c in chs for c in u.ch))]
def build(key, full=99, asks=14, tail=0, cut=1.):
    """full: how many ideas get their model answer in the Pack (the others point to the Bank); asks: how many askings are listed;
    tail: how many of the least-asked ideas get one line instead of a section; cut: how long value points and traps may be"""
    if key == 'reading': title, qs, chs, fname = 'Reading · the two unseen passages (questions 1 and 2)', (1, 2), None, 'English Reading Unseen Passages'
    elif key == 'writing': title, qs, chs, fname = 'Writing · notice, invitation and reply, letter, article and report (questions 3 to 6)', (3, 4, 5, 6), None, 'English Writing Creative Writing Skills'
    else:
        book = 'Vistas' if key in E.VISTAS else 'Flamingo'; no = int(key) - 19 if book == 'Vistas' else int(key) - 6 if key in E.PROSE else int(key) - 14; bk = book if key not in E.POEM else 'Flamingo Poem'; title = f'{book} · {"Poem" if key in E.POEM else "Chapter"} {no} · {E.CH[key]}'; qs, chs = range(7, 14), [key]; fname = f'English {bk}{" Ch" if key not in E.POEM else ""} {no:02d} {E.CH[key]}'
    L = group_units(chs, qs); G = E.groups([u for u in L if u.exam != 'SQP' and u.year in YS]); sq = [u for u in L if u.exam == 'SQP']; free = lambda g: [u for u in g if u.uid not in HID]; used = []; P = []; w = P.append
    ideas = collections.OrderedDict()                        # (name, form) -> [(group, row index or None, marks)]
    for g in G:
        u = g[0]
        if u.q in (1, 2, 7, 8, 9):
            seen = set()
            for x in g:                                      # sets 2 and 3 bring a new part or two
                for i, r in enumerate(x.rows):
                    o = r['instance_id'] if r['rel'] == 'origin' else r['rel_to']
                    if o in seen: continue
                    seen.add(o); k = (cap(PE_.SK.get(E.skill(r), E.skill(r))) if u.q < 3 else cap(fam(r)), 'part of an extract (1)' if u.q > 2 else f'question {u.q}: part (1 or 2)'); ideas.setdefault(k, []).append((x, r, sum(E.num(t['marks']) for t in E.V.scheme(r)[0]) or 1))
        else: ideas.setdefault((cap(fam(u.rows[0])) if u.q > 6 else cap(u.kind), FORM[u.q]), []).append((u, None, u.marks))
    for k in [k for k, v in ideas.items() if k[1] == FORM[12] and v[0][0].q == 12]:         # one text or two: the paper has changed (see "At a glance")
        s = {len(u.ch) > 1 for u, _, _ in ideas[k]}
        if len(s) == 1: ideas[(k[0], FORM[12] + (', with another text' if s == {True} else ', on this text alone'))] = ideas.pop(k)
    base = {k: [y for y in YS if any(E.could(y, E.slot(u), chs) for u, _, _ in v)] for k, v in ideas.items()}; npap = {k: sum(NP[y] for y in b) for k, b in base.items()}
    tot = {k: sum(m for _, _, m in v) for k, v in ideas.items()}; order = sorted(ideas, key=lambda k: (-tot[k], k)); S = sum(tot.values()); lev = {}; cum = 0
    for k in order: lev[k] = 'HIGH' if cum < .6 * S else 'MEDIUM' if cum < .85 * S else 'LOW'; cum += tot[k]
    yr = lambda v: sorted({y for u, r, _ in v for y in ({E.BY[x].year for x in E.TW[u.uid] if E.BY[x].exam != 'SQP'} if r is None else {u.year})}); pap = lambda v: len({x for u, _, _ in v for x in E.TW[u.uid] for x in [E.BY[x].pid] if E.BY[[y for y in E.TW[u.uid] if E.BY[y].pid == x][0]].exam != 'SQP'})
    t2note = '2022 was the Term 2 paper, half the syllabus: ' + (('it could ask this chapter, but no extract' if E.could('2022', 'answer', chs) else 'it left this chapter out') if chs else 'its two passages paid 8 and 6 marks, not 12 and 10' if key == 'reading' else 'no notice, no letter to an editor and no article') + '.'
    w(f'# English Core (301) · {title} · Chapter Pack\n')
    w(f"*Built by the Mining Instructor on {TODAY}; every number computed by `instructor/tools/build_eng_units.py` from the English vault with its corrections: {ALL} board papers of 2022 to 2026 (main and compartment sets) and the 2026-27 sample paper. {t2note} A year counts only where its papers could ask. A question that stands in several sets counts once. Questions and scheme lines are the board's words; the mine's notes are left out. {'Extracts and passages' if key != 'writing' else 'Advertisements in letter tasks'} are kept only in short: read them in the {'book' if chs else 'paper'}.*\n")
    w('## Priorities\n'); w(('*Every kind of question this chapter has brought, the most marks first. HIGH, MEDIUM and LOW rank the kinds inside the chapter only' if chs else '*Every kind of question, the most marks first. HIGH, MEDIUM and LOW rank the kinds against each other') + ': HIGH down to 60% of the marks carried, MEDIUM down to 85%, LOW the rest: probabilities, never promises.' + (' The chapter itself is never ranked: which chapter stands in which question can\'t be told, so every chapter must be ready.*\n' if chs else ' This is where to start, not what to leave out.*\n'))
    w('| Kind of question | How it is asked | Marks carried | How often, which years | 2027 inside this ' + ('chapter' if chs else 'part') + ' |'); w('|---|---|---|---|---|')
    for k in order: v = ideas[k]; w(f"| {k[0]} | {k[1]} | {half(tot[k])} | {len(v)} question{'s' if len(v) > 1 else ''} in {nyears(len(yr(v)), len(base[k]))} ({', '.join(yr(v))}) | **{lev[k]}** · {100 * tot[k] / S:.0f}% of the marks here, {pap(v)} of {npap[k]} papers |")
    w(''); w('## At a glance\n')
    if chs:
        w('| Year | Papers | Papers that ask it | Extracts | Short answers | Long answers |'); w('|---|---|---|---|---|---|')
        for y in YS:
            if not E.could(y, None, chs): w(f'| {y} | {NP[y]} | could not ask it (Term 2) | – | – | – |'); continue
            gy = [g for g in G if g[0].year == y]; w(f"| {y}{' (Term 2)' if y == '2022' else ''} | {NP[y]} | {len({u.pid for u in L if u.year == y and u.exam != 'SQP'})} | {sum(g[0].q in (7, 8, 9) for g in gy) if E.could(y, 'extract') else '–'} | {sum(g[0].q in (10, 11) for g in gy)} | {sum(g[0].q in (12, 13) for g in gy)} |")
        w('')
    if chs and set(chs) <= set(E.PROSE + E.POEM):
        a = [u for u in E.US if u.q == 12 and u.exam != 'SQP' and u.year >= '2024']; assert all(len(u.ch) > 1 for u in a)
        w(f"- **The long answer has changed.** 2022 and most of 2023 asked about one text. All {len(a)} long answers from Flamingo of 2024 to 2026, and both of the new sample paper, join two. So an idea marked “on this text alone” is ready only when it is learnt with a partner text; the partners stand in the last section.")
    w('- **New sample paper 2026-27:** ' + (', '.join(sorted({f'Q{u.q}' + (f'({u.side})' if u.side else '') + (f'({u.part})' if u.part else '') for u in sq})) or 'does not ask it') + '.')
    w('- **Her papers and mocks:** some board questions are kept for them. They are counted in every number and quoted nowhere, so she meets them unseen. A kind without a quoted question says nothing about them: this Pack leaves others out too.')
    quiet = lambda k: len(ideas[k]) < 3 and zlib.crc32(f'{key}|{k[0]}|{k[1]}'.encode()) % 5 == 0      # shown without a question although there are free ones, so that an empty place tells nothing about her papers
    if chs: ws = PE_.earn([[g[0]] for g in G if g[0].q > 6 and free(g)], 14); w('- **Words that came back in the scheme answers:** ' + (', '.join(f'{x} ({n})' for x, n in ws) or 'too few to say') + '.'); w('- **NCERT lines:** the book is not in a repository, so its lines and pages are not quoted; what the board itself quoted stands below.')
    w('')
    exq = [g for g in G if g[0].q in (1, 2, 7, 8, 9)]; n = 0
    if exq:
        n += 1; w(f"## {n} · {'The passages' if key == 'reading' else 'The extracts'}\n"); fr = [free(g)[0] for g in exq if free(g)]
        w(f"1. **Weight:** {len(exq)} {'passages' if key == 'reading' else 'extracts'} in {nyears(len({g[0].year for g in exq}), sum(E.could(y, 'reading' if key == 'reading' else 'extract', chs) for y in YS))}, each {'12 marks (question 1) or 10 marks (question 2) today; 2023 paid 10 and 10, 2022 paid 8 and 6' if key == 'reading' else f'{exq[0][0].marks} marks'}.")
        w('2. **Some of them** (in short, newest first):')
        for u in fr[:max(1, min(8, len(exq) - 1))]: used.append(u); w(f"    - {u.src}: {short(one(ST.context(u.context)), 230)}")
        w('3. **What the parts ask, with one real part each and the line that was paid:**')
        for k in [k for k in order if 'part' in k[1]][:12]:
            c = [(u, r) for u, r, _ in ideas[k] if u.uid not in HID]; c = sorted(c, key=lambda x: ('[' in x[1]['stem'], len(x[1]['options']) > 260, -int(x[0].year)))
            if c: u, r = c[0]; used.append(u); w(f"    - **{k[0]}** ({len(ideas[k])}): {short(stem(r), 330)} → {short('; '.join(md(r, E.V.scheme(r)[0])), 260)} *({u.src} {r['part'].lower()})*")
        if fr:
            u = max(fr[:4], key=lambda u: (int(u.year), u.exam != 'COMPT')); w(f"4. **Model:** every part of {u.src} with its scheme line (*{short(one(ST.context(u.context)), 260)}*)")
            for r, st in zip(u.rows, u.steps): w(f"    - ({r['part'].lower()}) {short(stem(r), 300)}"); [w(f'        - {x}') for x in md(r, st)]
        w('')
    WH = [k for k in order if 'part' not in k[1]]; pt = lambda u: ' · '.join(t for kd, t, _, _ in lines(u.rows[0], u.steps[0]) if kd not in ('accuracy', 'organisation', 'format') and not re.fullmatch(r'(content|CONTENT)?[\s:\[\]–-]*(\(any [^()]*\))?[\s\].]*', t, re.I))
    for no_, k in enumerate(WH[:len(WH) - tail]):
        v = ideas[k]; n += 1; us = [u for u, _, _ in v]; fr = sorted([min(free(g), key=lambda u: (-int(u.year), u.exam == 'COMPT', u.pid)) for g in E.groups(us) if free(g)] , key=lambda u: (-int(u.year), u.exam == 'COMPT', u.uid)); w(f'## {n} · {k[0]} · {k[1]}\n')
        w(f"1. **Weight:** asked {len(v)} time{'s' if len(v) > 1 else ''} in {nyears(len(yr(v)), len(base[k]))} ({', '.join(yr(v))}), {half(tot[k])} marks, {pap(v)} of {npap[k]} papers.")
        if not fr or quiet(k): w(f'2. No question of it is quoted in this Pack. **2027 watch inside this {"chapter" if chs else "part"}: {lev[k]}.**\n'); continue
        cv = collections.Counter(one(re.split(';', u.rows[0]['command_verb'])[0]) for u in fr if u.rows[0]['command_verb'] and len(u.rows[0]['command_verb']) < 45); w('2. **The board\'s words:** ' + (', '.join(f'"{x}"' + (f' ({c})' if c > 1 else '') for x, c in cv.most_common(6)) or 'no command word') + '.')
        m = fr[0]; used.append(m); w('3. **Value points** (content lines of the schemes):' if len(fr) > 1 else '3. **Value points:** see the model question.')
        for u in fr[1:3 if key == 'writing' else 5]: used.append(u); w(f"    - {u.src}: " + short(pt(u), int(330 * cut)))
        if key == 'writing': fm = [t for u in fr for kd, t, _, _ in lines(u.rows[0], u.steps[0]) if kd == 'format']; w('    - **Format line of the scheme:** ' + short(max(fm[:8], key=len), int(420 * cut)))
        w('4. **Other askings** (newest first):' if len(fr) > 1 else '4. **Other askings:** none quoted here.')
        for u in fr[1:asks + 1]: used.append(u); two = [E.CH[c] for c in u.ch if chs and c not in chs]; w(f"    - {u.src}: {short(stem(u.rows[0]), 240 if u.q < 12 else 330)}" + (f' *(with {", ".join(two)})*' if two else ''))
        if len(fr) > asks + 1: w('    - … and more in the Bank.')
        w(f"5. **Model question** · {m.src} [{m.marks}]: {stem(m.rows[0])}"); [w(f'    - {x}') for x in md(m.rows[0], m.steps[0])] if no_ < full else w('    - its scheme lines stand in the Bank.')
        codes = collections.Counter(E.code(u.rows[0]).get('code') for u in fr); tr = []
        for c, _ in codes.most_common(3): tr += [x.strip().rstrip('.') for x in re.split(r';\s*(?![^()]*\))', E.REG.get(c, {}).get('traps', '')) if x.strip() and not NOTE.search(x) and refs_ok(x, m.q)]
        tr = once(tr)
        while len(tr) > 1 and len('; '.join(tr)) > 700 * cut: tr.pop()
        w('6. **Traps:** ' + (cap('; '.join(tr)) + '.' if tr else 'half of a short answer is language; a long answer on two texts needs a point from each.' if m.q > 9 else 'a missing format item costs half the format mark.'))
        w(f"7. **2027 watch inside this {'chapter' if chs else 'part'}: {lev[k]}** · asked in {nyears(len(yr(v)), len(base[k]))}.\n")
    if tail:
        n += 1; w(f'## {n} · The other kinds, one line each: their full scheme lines stand in the Bank\n')
        for k in WH[len(WH) - tail:]:
            v = ideas[k]; fr = sorted([u for u, _, _ in v if u.uid not in HID], key=lambda u: (-int(u.year), u.exam == 'COMPT', u.uid)); w(f"- **{k[0]}** · {k[1]} · {len(v)} time{'s' if len(v) > 1 else ''} in {nyears(len(yr(v)), len(base[k]))} ({', '.join(yr(v))}) · 2027 watch: {lev[k]}." + (f" {fr[0].src}: {short(stem(fr[0].rows[0]), 210)} → {short(pt(fr[0]), 170)}" if fr and not quiet(k) else ' No question of it is quoted in this Pack.')); used += [] if quiet(k) else fr[:1]
        w('')
    if chs:
        qt = collections.OrderedDict()
        for g in G:
            for u in free(g)[:1]:
                for r in u.rows:
                    for q in re.findall(r"[“\"‘']((?:[^“”\"‘’']|['’](?=[a-z])){18,}?)[”\"’'](?![a-z])", r['stem']):
                        if len(q.split()) >= 4 and not any(q.strip(' .,').lower().endswith(t.lower()) for t in E.CH.values()): qt.setdefault(re.sub(r'\W+', ' ', q.lower()).strip(), (q.strip(' ,'), u.src))
        w('## Lines of the text the board has quoted in its questions\n'); [w(f'- “{q}” *({s})*') for q, s in list(qt.values())[:14]]; 
        if not qt: w('None in the questions quoted here.')
        lo = collections.Counter(E.CH[c] for g in G if g[0].q in (12,) for c in g[0].ch if c not in chs)
        if lo: w('\n**Its partners in the long answer** (question 12 almost always joins two texts): ' + ', '.join(f'{a} {b}' for a, b in lo.most_common()) + '. Learn it beside them.')
        w('')
    B = [f'# English Core (301) · {title} · Chapter Bank\n', f"*The board questions of 2022 to 2026 and of the 2026-27 sample paper, each once, with the marks its own paper paid, with its scheme lines word for word; built {TODAY} by `instructor/tools/build_eng_units.py`. What is kept for her papers and mocks stands nowhere here.*\n"]
    for q in qs:
        gs = [free(g) for g in E.groups([u for u in L if u.q == q])]; gs = sorted([g for g in gs if g], key=lambda g: (g[0].exam == 'SQP', -int(g[0].year), g[0].exam == 'COMPT', g[0].uid))
        if not gs: continue
        B.append(f"## Question {q} · {PE_.ASK[q][0]} ({len(gs)})\n")
        for g in gs:
            u = g[0]; used.append(u); two = [E.CH[c] for c in u.ch if chs and c not in chs]; B.append(f"**{u.src} · {u.marks} marks{f' (any {u.marks} of its {len(u.rows)} parts)' if u.term2 and u.q < 3 and len(u.rows) > u.marks and u.total() == len(u.rows) else ''}**{' · with ' + ', '.join(two) if two else ''}\n")
            if len(u.rows) > 1:
                B.append(f'*In short: {one(ST.context(u.context))}*\n')
                for r, st in zip(u.rows, u.steps): B.append(f"- ({r['part'].lower()}) {stem(r)}"); B += [f'    - {x}' for x in md(r, st)]
            else: B.append(stem(u.rows[0]) + '\n'); B += [f'- {x}' for x in md(u.rows[0], u.steps[0])]
            B.append('')
    return fname, '\n'.join(P) + '\n', '\n'.join(B) + '\n', list({u.uid: u for u in used}.values()), len(G)

def size(pk):
    """KB of a Pack without its front page "Priorities" (the rule of MI-07)"""
    return len(re.sub(r'(?ms)^## Priorities\n.*?(?=^## )', '', pk).encode()) / 1024
def gate(pk, bk, used):
    f = []; t = pk + bk; lab = {u.src for u in E.US if u.uid in HID}
    if any(u.uid in HID for u in used): f.append('a kept question is quoted')
    hit = [l for l in lab if re.search(re.escape(l) + r'(?![\w(])', t)]
    if hit: f.append(f'{len(hit)} labels of kept questions')
    m = re.search(r'.{0,50}(?:printed (?:p\d|once|beside|after|at the|in FL)|TRANSFERRED|FL-\w+|\bon p\d+\b|kind accuracy|never asked|letter and words|question cell).{0,40}', t); f += [f'{x[:60]} twice in a row' for x in re.findall(r'\n    - (.{60,})\n(?:.*\n)?.*\1', pk)][:2]
    if m: f.append('note: ' + m[0])
    if size(pk) > 34: f.append(f'{size(pk):.0f} KB')
    return f

if __name__ == '__main__':
    keys = sys.argv[1:] or E.PROSE + E.POEM + E.VISTAS + ['reading', 'writing']; LED = os.path.join(E.ROOT, 'instructor/ledgers/incoming/pe-english-pack_used.csv'); old = [r for r in list(csv.reader(open(LED)))[1:] if not r[1].startswith('English')] if os.path.exists(LED) else []; new = []
    for k in keys:
        n, pk, bk, used, tot = build(k); big = size(pk) > 32
        # over 32 KB: the least-asked ideas send her to the Bank for their model answer, then they shrink to a line each
        for a in ((99, 5), (99, 4), (99, 3), (99, 3, 0, .8), (99, 2, 0, .7), (9, 2, 0, .7), (8, 2, 0, .7), (8, 2, 0, .6), (7, 2, 0, .6)) if k == 'writing' else ((14, 10), (11, 8), (9, 7), (8, 5), (8, 5, 3), (8, 4, 5), (8, 4, 7), (8, 4, 8), (8, 4, 9, .9), (8, 4, 10, .85), (7, 3, 11, .85), (7, 3, 12, .85), (6, 3, 13, .8), (5, 3, 14, .8), (4, 3, 15, .7), (4, 3, 16, .7), (4, 2, 17, .7), (4, 2, 18, .6)):
            if size(pk) <= 32: break
            n, pk, bk, used, tot = build(k, *a)
        f = gate(pk, bk, used); print('PASS' if not f else 'FAIL', n, a if big else 'whole', f'Pack {size(pk):.1f} KB + Priorities, Bank {len(bk.encode()) / 1024:.1f} KB, {len(used)} quoted, {tot} in all', f)
        for x, s in ((pk, 'Pack'), (bk, 'Bank')): open(os.path.join(E.ROOT, 'packs', f'{n} Chapter {s}.md'), 'w').write(x)
        new += [[TODAY, n, r['instance_id']] for u in used for r in u.rows]
    if len(sys.argv) == 1:
        with open(LED, 'w', newline='') as h: w = csv.writer(h); w.writerow(['date', 'pack', 'uid']); w.writerows(old + new)
