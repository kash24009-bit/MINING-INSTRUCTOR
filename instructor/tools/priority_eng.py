#!/usr/bin/env python3
"""priority_eng.py - "Kashvi · English 2027 · What to learn first" (MI-00 D17, her order 37a 2e): one page for each of the 13
questions: what it asks, marks and words, the kinds of question it has brought and how often, the words the schemes pay for.
The chapters are never ranked: which chapter stands in which question can't be told. usage: python3 instructor/tools/priority_eng.py"""
import collections, json, os, re, sys
import eng_core as E, scheme_text, sheet
from sheet import esc
YS = ('2022', '2023', '2024', '2025', '2026'); SPAN = '2022 to 2026'; WID = ['72mm', *['13mm'] * 5, '14mm', '14mm']; LINE = 'This is where to start, not what to leave out. Every chapter must be ready.'
ASK = {1: ('Unseen passage', '10 questions on one passage: eight of 1 mark, two of 2 marks', 'one word to one line; about 40 words for a 2-mark answer', 'all compulsory'),
       2: ('Factual passage with data', '8 questions on a survey or study with a table or chart: six of 1 mark, two of 2 marks', 'one word to one line; about 40 words for a 2-mark answer', 'all compulsory'),
       3: ('Notice', 'one notice', 'about 50 words, in a box', 'one of two'), 4: ('Invitation or reply', 'one invitation card or one reply, formal or informal', 'about 50 words', 'one of two'),
       5: ('Letter', 'one letter: to an editor, or for a job with bio-data', '120 to 150 words', 'one of two'), 6: ('Article or report', 'one article or one report', '120 to 150 words', 'one of two'),
       7: ('Poem extract', 'one extract from a poem with 6 questions of 1 mark', 'one word to one line each', 'one of two extracts'), 8: ('Vistas extract', 'one extract from Vistas with 4 questions of 1 mark', 'one word to one line each', 'one of two extracts'),
       9: ('Flamingo prose extract', 'one extract from Flamingo prose with 6 questions of 1 mark', 'one word to one line each', 'one of two extracts'), 10: ('Short answers, Flamingo', 'five short answers of 2 marks, from prose and poems', '40 to 50 words each', 'any five of six'),
       11: ('Short answers, Vistas', 'two short answers of 2 marks', '40 to 50 words each', 'any two of three'), 12: ('Long answer, Flamingo', 'one long answer, since 2024 always on two texts together', '120 to 150 words', 'one of two'), 13: ('Long answer, Vistas', 'one long answer on Vistas', '120 to 150 words', 'one of two')}
SK = {'detail': 'find a fact or detail', 'inference': 'say what it suggests (inference)', 'word-meaning': 'meaning of a word or phrase', 'evidence-line': 'give the line or phrase that shows it', 'purpose': 'why the writer says or uses it', 'device': 'name or explain a device: image, symbol, irony', 'evaluation': 'judge or evaluate', 'character': 'a character: traits, feelings', 'application': 'apply it to a new example', 'tone': 'tone or mood', 'main-idea': 'the main idea', 'comparison': 'compare', 'data': 'read the table or chart'}
TY = {'MCQ': 'choose the option', 'OBJ': 'complete the sentence, true or false', 'INF': 'answer in a line', 'VOC': 'find a word', 'DVC': 'answer in a line', 'SAQ': 'answer in about 40 words', 'AR': 'assertion and reason', 'GRF': 'read the chart'}
STOP = set('assertion reason true false correct incorrect explanation option options statement himself herself themselves always above everything came come last late third accepted wants wanted felt better leads paid mark marks step least printed used using help helps person people others someone something things thing lesson chapter work place both whole towards during again every still well being need needs brings bring shown given just even among also different difference'.split()) | set('the a an of and or to in is are was were be been being for its it as by on with that this from at he she his her they their them him who which what how why not no into but his own one two any three point points text each both also has have had will would can could than then so such very more most all other others only life about out up do does did when while where we our us you your i my me if after before because through over even'.split()) | set('content expression answer relevant any inputs given question included suggested value reference extract poem poet story author writer speaks shows show see make makes made way sense feel feels real like take takes give gives due towards become becomes'.split())

def plain(u): return [scheme_text.strip(t['step_text']) for st in u.steps for t in st if t['step_kind'] not in ('accuracy', 'format', 'organisation')] + [scheme_text.also(t['alt_accepted']) for st in u.steps for t in st if t['alt_accepted'] and t['step_kind'] not in ('accuracy', 'format', 'organisation')]
def table(head, rows, cls='list', w=None):
    return f'<table class="{cls}" style="{"width:auto" if w and w[0] == WID[0] else ""}"><thead><tr>' + ''.join(f'<th style="{"text-align:right;" if i and h[0].isdigit() or h in ("in all", "asked", "share") else ""}{f"width:{w[i]}" if w and w[i] else ""}">{h}</th>' for i, h in enumerate(head)) + '</tr></thead><tbody>' + ''.join('<tr>' + ''.join(f'<td class="{"n" if isinstance(c, int) or re.fullmatch(r"\d+%|–", str(c)) else ""}">{c if isinstance(c, int) else c}</td>' for c in r) + '</tr>' for r in rows) + '</tbody></table>'
def span(ys):
    """2023, 2024, 2025, 2026 -> 2023-26"""
    out = []
    for y in map(int, ys):
        if out and out[-1][1] == y - 1: out[-1][1] = y
        else: out.append([y, y])
    return ', '.join(f'{a}' if a == b else f'{a}, {b}' if b == a + 1 else f'{a}–{b % 100}' for a, b in out)
def by_year(gs, key):
    c = collections.defaultdict(collections.Counter)
    for g in gs:
        for y in {u.year for u in g}: c[key(g[0])][y] += 1
    n = collections.Counter(key(g[0]) for g in gs); could = lambda k, y: y != '2022' or E.could(y, next(E.slot(g[0]) for g in gs if key(g[0]) == k))      # a dash where that year's papers couldn't ask it
    return [(k, [c[k][y] if could(k, y) else '–' for y in YS], n[k]) for k in sorted(n, key=lambda k: (-n[k], str(k)))]
def parts(q):
    """origin parts of the reading and extract questions: (skill, year) and (type, year)"""
    R = [r for r in E.V.I if E.now(r) == q and r['rel'] == 'origin' and r['exam'] != 'SQP']; out = []; no22 = q > 6
    for f, name in ((lambda r: E.skill(r), SK), (lambda r: r['q_type'], TY)):
        c = collections.Counter(name.get(f(r), f(r)) for r in R); y = collections.Counter((name.get(f(r), f(r)), r['year']) for r in R); out.append([(k, ['–' if no22 and z == '2022' else y[k, z] for z in YS], n) for k, n in c.most_common()])
    return out, len(R)
def split(q):
    c = collections.Counter()
    for g in E.groups([u for u in E.US if u.q == q and u.exam != 'SQP' and u.year >= '2024']):      # 2022 and 2023 paid other totals
        k = [(t['step_kind'], E.num(t['marks'])) for t in g[0].steps[0] if E.num(t['marks'])]; m = collections.OrderedDict()
        for a, b in k: a = {'accuracy': 'expression', 'organisation': 'organisation'}.get(a, a); m[a] = m.get(a, 0) + b
        c[(tuple(m.items()), g[0].year)] += 1
    return c
def splits(q):
    c = split(q); s = collections.defaultdict(collections.Counter)
    for (k, y), n in c.items(): s[k][y] += n
    top = sorted(s, key=lambda k: -sum(s[k].values()))[:2]; sq = next(u for u in E.US if u.q == q and u.exam == 'SQP'); m = collections.OrderedDict()
    for t in sq.steps[0]:
        if E.num(t['marks']): a = {'accuracy': 'accuracy (spelling, grammar)', 'organisation': 'organisation'}.get(t['step_kind'], t['step_kind']); m[a] = m.get(a, 0) + E.num(t['marks'])
    f = lambda k: '5 for the whole answer: three points, language and order' if dict(k) == {'other': 5.} else '2 for the whole answer' if dict(k) == {'point': 2.} else ' + '.join(f'{a} {E.half(b)}' for a, b in k); return [f'{f(k)} <span class="soft">({", ".join(y for y in YS if s[k][y])})</span>' for k in top] + [f'{f(m.items())} <span class="soft">(new sample paper)</span>']
def earn(gs, n=8):
    """words that stand in the scheme answers of the most different questions"""
    c = collections.Counter(); cap = collections.Counter(); all_ = collections.Counter(); form = collections.defaultdict(collections.Counter)
    for g in gs:
        W = set()
        for w in re.findall(r"[A-Za-z][a-z'’-]{3,}", ' '.join(plain(g[0]))):
            l = w.lower().strip("'’-"); b = re.sub(r"('s|ing|ed|es|s)$", '', l)
            if l in STOP or b in STOP or len(b) < 4: continue
            if w[0].isupper(): cap[b] += 1
            all_[b] += 1; W.add(b); form[b][l] += 1
        c.update(W)
    return [(form[b].most_common(1)[0][0], k) for b, k in sorted(c.items(), key=lambda x: (-x[1], x[0])) if k >= 2 and cap[b] < .6 * all_[b]][:n]   # names left out
def points(gs, n=9):
    """value points the schemes name most often, for the writing tasks"""
    c = collections.Counter(); form = {}
    for g in gs:
        t = re.sub(r'^.*?(?:value points?|Bio-Data/ Resume / CV)\s*:', '', ' ; '.join(plain(g[0])), flags=re.I | re.S); seen = set()
        for p in re.split(r'[;/\]\[•]|,(?= )| – ', t):
            p = re.sub(r'^CV:\s*-?\s*', '', re.sub(r'\([^()]*\)', '', p).strip(' .-()')); k = re.sub(r'[^a-z ]', '', p.lower()).strip(); k = {'dates': 'date', 'timing': 'time', 'timings': 'time', 'place': 'venue'}.get(k, k)
            if 3 < len(k) < 45 and k not in STOP and not re.search(r'^(suggested value|note|introduce|media|resume|bio.?data$)|any (one|two|three|four|other)|inputs given|content|step \d|print|mention event', k): seen.add(k); form.setdefault(k, p)
        c.update(seen)
    return [(form[k], v) for k, v in c.most_common(n) if v >= 2]

def examples(q, G):
    """for each kind one real question and what its scheme paid for, the newest that is in none of her papers"""
    import build_eng_units as B; OPEN = {u.uid for u in E.US if u.uid not in B.HID}; out = []         # nothing of her papers or mocks, nor what reads like it, stands on this list
    if q in (1, 2, 7, 8, 9):
        L = [(E.skill(r), u, r, st) for g in G for u in g if u.uid in OPEN for r, st in zip(u.rows, u.steps)]; order = [k for k, _ in collections.Counter(E.skill(r) for r in E.V.I if E.now(r) == q and r['rel'] == 'origin').most_common(5 if q > 6 else 9)]
        for k in order:
            c = [x for x in L if x[0] == k and len(x[2]['stem']) < 210 and not re.search(r'\[|\.\.\.|…|___', x[2]['stem']) and not x[2]['options'] and len(x[3]) == 1]; c = c or [x for x in L if x[0] == k and len(x[2]['stem']) < 230 and '[' not in x[2]['stem'] and '...' not in x[2]['stem'] and not x[2]['options']]
            if c: _, u, r, st = min(c, key=lambda x: (-int(x[1].year), x[1].uid)); out.append((SK.get(k, k), r['stem'], '; '.join(scheme_text.strip(t['step_text']) for t in st), u.src + (f' {r["part"]}' if r['part'] else '')))
    else:
        for k in dict.fromkeys(x[0] for x in by_year(G, lambda u: u.kind) if x[0][:4] != 'one '):      # a long answer on one Flamingo text is no longer asked
            c = [u for g in G if g[0].kind == k for u in g[:1] if u.uid in OPEN and len(u.text) < 260 and not re.search(r'\.\.\.|…', u.text)]
            if c: u = min(c, key=lambda u: (-int(u.year), u.uid)); out.append((E.SK.get(k, k), u.text.strip(), '; '.join(x for x in [re.sub(r'^(Step \d+: *)?Content[\s–-]*[123]?( marks?)?[\s:–-]*', '', scheme_text.strip(t['step_text'])) for t in u.steps[0] if t['step_kind'] not in ('accuracy', 'organisation')] if len(x) > 8), u.src))
    cutw = lambda t, n: t if len(t) <= n else t[:n].rsplit(' ', 1)[0] + ' …'
    return '<h3>One real question of each kind, and what the scheme paid for</h3>' + ''.join(f'<p class="ex"><b>{esc(k[0].upper() + k[1:])}.</b> {esc(re.sub(r" +", " ", a))} <span class="soft">{esc(s)}</span><br><span class="pd">Paid for: {esc(cutw(b, 190 if q >= 10 else 260))}</span></p>' for k, a, b, s in out[:{1: 6, 2: 7, 7: 4, 8: 4, 9: 4, 10: 3, 11: 4, 12: 4, 13: 3}.get(q, 9)])

def page(q):
    name, what, words, choice = ASK[q]; G = E.groups([u for u in E.US if u.q == q and u.exam != 'SQP']); sec = 'A' if q < 3 else 'B' if q < 7 else 'C'; tot = {10: 10, 11: 4}.get(q, E.MARKS[q])
    b = [f'<div class="{"newpage" if q > 1 else ""}"><h1>Question {q} · {name}</h1><p class="lead">Section {sec} · <b>{tot} marks</b> · {what}. {words[0].upper() + words[1:]}. {choice[0].upper() + choice[1:]}.</p>']
    if q in (1, 2, 7, 8, 9):
        (sk, ty), n = parts(q); rows = [(k, *y, t, f'{100 * t / n:.0f}%') for k, y, t in sk]; b.append(f'<h3>What its questions have asked ({n} different questions, {len(G)} {"passages" if q < 3 else "extracts"}, {SPAN})</h3>' + table(['kind of question', *YS, 'in all', 'share'], rows, w=WID))
        b.append('<h3>In which form</h3><p>' + ' · '.join(f'{k} <b>{t}</b>' for k, _, t in ty) + '</p>')
    if q in (3, 4, 5, 6, 10, 11, 12, 13):
        nm = lambda u: E.SK.get(u.kind, u.kind); rows = [(k, *y, t, f'{100 * t / len(G):.0f}%') for k, y, t in by_year(G, nm)]; kinds_ = f'<h3>The kinds it has brought ({len(G)} different questions, {SPAN})</h3>' + table(['kind of question', *YS, 'in all', 'share'], rows, w=WID); b.append(kinds_ + (f'<p><b>The question has changed.</b> 2022 and most of 2023 asked about one text. All {sum(u.q == 12 and u.year >= "2024" and u.exam != "SQP" for u in E.US)} questions of 2024 to 2026 and both of the new sample paper join two. Learn each text with its partners.</p>' if q == 12 else ''))
    b.append('<h3>How the scheme pays</h3>')
    if q in (1, 2): b.append('<p>1 mark: the one right point, or the right option; half marks are rare. 2 marks: two points of 1 mark each, so write two separate points, not one long one.</p>')
    elif q in (7, 8, 9): b.append('<p>1 mark for each part, for the one right point. Answer in the words of the extract where it asks for a line, a phrase or a word.</p>')
    else: b.append('<ul>' + ''.join(f'<li>{x}</li>' for x in splits(q)) + '</ul><p>“Expression” is grammar, spelling, punctuation, organisation and coherence of ideas.' + (' No format mark at all if the content is irrelevant or missing.' if q < 7 else ' At least one point from each text, or content marks are lost.' if q == 12 else '') + '</p>')
    if q in (3, 4, 5, 6):
        b.append('<h3>The words the schemes pay for</h3>')
        for k in dict.fromkeys(g[0].kind for g in sorted(G, key=lambda g: g[0].kind)):
            gs = [g for g in G if g[0].kind == k]; fm = collections.Counter(re.sub(r'^(Step \d+:\s*)?Format\s*[-–]?\s*1?\s*(mark)?\s*', '', scheme_text.strip(t['step_text']), flags=re.I) for g in gs for t in g[0].steps[0] if t['step_kind'] == 'format')
            if k == 'invitation': fm = collections.Counter({x: n for x, n in fm.items() if re.search('card', x, re.I)}) or fm
            f = max((re.sub(r'(; )?(No mark for|Full credit|Partial credit).*$', '', x) for x, _ in fm.most_common(6)), key=lambda x: (len(x) < 175) * len(x)) if fm else ''; f = re.sub(r'(; )?(No mark for|Full credit|Partial credit).*$', '', f.strip('[] ')).strip('; .'); f = re.sub(r'^(Format:?\s*[-–]?\s*(1\s*-\s*)?|FORMAT\s*[-–]\s*)', '', f)
            b.append(f'<p><b>{esc(k[0].upper() + k[1:])}.</b> Format: {esc(re.sub(r"^(Step 1: *|Format *-? *1? *(mark)? *|INVITATION CARD; |1 *-|[ :;-])+", "", f, flags=re.I))}. Content points named most often: ' + ' · '.join(f'{esc(p)} <span class="soft">{v}</span>' for p, v in points(gs)) + '</p>')
        cd = collections.Counter(E.code(g[0].rows[0]).get('code') for g in G); import build_eng_units as B; tr = B.once([y.strip().rstrip('.') for c, _ in cd.most_common(6) if c for y in re.split(r';\s*(?![^()]*\))', E.REG[c]['traps']) if y.strip() and not B.NOTE.search(y) and B.refs_ok(y, q)])[:7]; tr = [x[:1].upper() + x[1:] for x in tr]
        if tr: b.append('<div class="slip"><b>Where marks were lost or saved.</b> ' + esc('. '.join(tr) + '.') + '</div>')
    if q in (1, 2) or q >= 7: b.append(examples(q, G))
    if q >= 7:
        chs = {7: E.POEM, 8: E.VISTAS, 9: E.PROSE, 10: E.PROSE + E.POEM, 11: E.VISTAS, 12: E.PROSE + E.POEM, 13: E.VISTAS}[q]; rows = []
        for c in chs:
            gs = [g for g in G if c in g[0].ch]; ys = sorted({u.year for g in gs for u in g}); src = [g for g in E.groups([u for u in E.US if c in u.ch and u.q == q and u.exam != 'SQP'])]
            rows.append((esc(E.CH[c]), len(gs), span(ys) or 'not in ' + SPAN, ' · '.join(esc(w) for w, _ in earn(src, 6)) or '<span class="soft">too few answers to say</span>'))
        b.append('<h3>Every chapter, in the order of the book, and the words that came back in its scheme answers</h3>' + table(['chapter', 'asked', 'in', 'words in two or more of its answers'], rows, w=['44mm', '12mm', '27mm', '']))
        b.append('<div class="slip"><b>No chapter is more likely than another.</b> Taken over the whole paper, the chapters of the years before said next to nothing about those of 2026. The counts show how much practice there is, not what will come. Every chapter must be ready for this question.</div>')
    return ''.join(b) + '</div>'

if __name__ == '__main__':
    css = '<style>.ex{font-size:8.4pt;margin:0 0 1.6mm;break-inside:avoid}.pd{color:#0e3d7e}ul{margin:0 0 1.5mm;padding-left:5mm}.soft{color:#666}table.list td,table.list th{padding-top:.8mm;padding-bottom:.8mm}h1{font-size:16pt}.slip{font-size:8.6pt;margin-top:3mm}h3{margin-top:4mm}</style>'
    title = 'English 2027 · What to learn first'; np_ = len({u.pid for u in E.US if u.exam != 'SQP'}); intro = f'<h1 style="font-size:19pt">Kashvi · {title}</h1><p class="lead">English Core (301) always has the same 13 questions, so the form is certain. The chapter is not. One page for each question: what it asks, what it has brought in {np_} board papers of {SPAN}, and what the marking schemes pay for. A question printed in several sets counts once. 2022 was the Term 2 paper, half the syllabus: a dash stands where it could not ask.</p>'
    out = f'instructor/predictions/2027/Kashvi · {title}.pdf'; rep = sheet.pdf(css + intro + ''.join(page(q) for q in range(1, 14)), out, kind='list', left=f'Kashvi · {title}', right=LINE); sheet.require(rep)
    import pymupdf; print('English list', pymupdf.open(os.path.join(E.ROOT, out)).page_count, 'pages for 13 questions')
    if '--pictures' in sys.argv: sheet.pictures(out, sys.argv[-1], dpi=75, per=3)
