#!/usr/bin/env python3
"""build_eng_2027.py - English from eng-plan.json: the bank "The most likely questions" and the prediction papers A and B with their
KEYs (MI-00 D17 3 and 4). Questions are the board's own print, answers the scheme's lines. Prints counts only.
usage: python3 instructor/tools/build_eng_2027.py bank|papers|ledger"""
import collections, csv, json, os, re, sys
import eng_core as E, scheme_text as ST, sheet
from sheet import esc
PF = os.path.join(E.ROOT, 'instructor/predictions/2027/eng-plan.json'); PLAN = json.load(open(PF)) if os.path.exists(PF) else {}; BY = E.BY; TODAY = '2026-12-25'; LATER = '2026-12-30'   # LATER: the questions that came into the bank with 2022, 2023 and the papers without a text layer (D20)
CSS = '<style>.or{break-after:avoid;break-inside:avoid}.sec{break-inside:avoid}.q .crop{margin:0 -13mm 1.2mm 0}.q>.qn:has(+.crop){top:-.8mm}.q .crop img.cut{margin:0;break-inside:avoid}.q .crop img{max-width:none}.ans{margin:0 0 3.6mm}.ans .hd{break-after:avoid;font-family:Inter,sans-serif;font-size:9.6pt;margin-bottom:.6mm}.ans .hd .src{display:inline;margin-left:2mm}.part{font-weight:bold}.acc{font-size:9.6pt;color:#333;margin:.4mm 0 .6mm}.ans .note{break-before:avoid}.lead2{font-weight:bold;margin:0 0 2mm;break-after:avoid;position:relative;padding:0 13mm 0 9.5mm}.lead2 .qn{position:absolute;left:0}.lead2 .m{position:absolute;right:0}.kd{break-after:avoid}</style>'
LEAD = {3: 'Attempt any one of the two, (A) or (B), in about 50 words.', 4: 'Attempt any one of the two, (A) or (B), in about 50 words.', 5: 'Attempt any one of the two, (A) or (B), in 120 – 150 words.', 6: 'Attempt any one of the two, (A) or (B), in 120 – 150 words.',
        7: 'Read the following extracts and answer the questions for any one of the two, (A) or (B).', 8: 'Read the following extracts and answer the questions for any one of the two, (A) or (B).', 9: 'Read the following extracts and answer the questions for any one of the two, (A) or (B).',
        10: 'Answer any five of the following six questions in 40 – 50 words each.', 11: 'Answer any two of the following three questions in 40 – 50 words each.', 12: 'Answer any one of the following two questions in 120 – 150 words.', 13: 'Answer any one of the following two questions in 120 – 150 words.'}
PAY = {3: '4', 4: '4', 5: '5', 6: '5', 7: '6 × 1 = 6', 8: '4 × 1 = 4', 9: '6 × 1 = 6', 10: '5 × 2 = 10', 11: '2 × 2 = 4', 12: '5', 13: '5'}
SEC = {1: ('Section A', 'Reading Skills · 22 marks'), 3: ('Section B', 'Creative Writing Skills · 18 marks'), 7: ('Section C', 'Literature · 40 marks')}
ROM = 'i ii iii iv v vi'.split(); FULL = 163.0
def pic(u): return ST.cutview(os.path.join(E.CROPS, u.crop['file']), FULL / E._W[u.pid], os.path.join(E.CROPS, 'cut'))

LOSE = {1: 'One right point for 1 mark; two separate points for 2 marks.', 3: 'A missing format item costs half the format mark. Irrelevant content costs the whole format mark too.', 7: 'One mark a part: the one right point in a line, no story around it.', 10: 'Half of the 2 marks is content, half is how you write it: two or three clean sentences that answer the question asked.', 12: 'Three points of content, one from each text at least, then language and order.', 13: 'Three points of content, each with its proof from the text, then language and order.'}
LOSE.update({2: LOSE[1], 4: LOSE[3], 5: LOSE[3], 6: LOSE[3], 8: LOSE[7], 9: LOSE[7], 11: LOSE[10]})
def options(r): return {m[1].upper(): m[2].strip() for o in (r['options'] or '').split(' | ') for m in [re.match(r'\s*\(?([A-Da-d])\)\s*(.*)', o)] if m}
def answer(u):
    out = []
    for r, st in zip(u.rows, u.steps):
        lab = f'<span class="part">({esc(r["part"].lower())})</span> ' if len(u.rows) > 1 else ''; om = options(r)
        for s in st:
            t = ST.strip(s['step_text']); t = re.sub(r'^Step\s*-?\d+\s*[:,]\s*', '', t); mk = E.num(s['marks'])
            if s['step_kind'] in ('format', 'content', 'accuracy', 'organisation'): t = re.sub(r'^((?:Format|Content|Expression|Organisation|Accuracy)[\w &]*)\s*[-–:]?\s*\d?(?:\.5)?\s*(?:marks?)?\s*[:\-–]?\s*', lambda m: m[1].strip() + ': ', t, flags=re.I); t = t.strip(' :') if t.rstrip().endswith(':') else t
            t = re.sub(r'^(Format|Expression|Content): (?:(?:FORMAT|Format|EXPRESSION|Expression|Content)\b\s*:?\s*[-–]?\s*(?:1\s*[-–])?\s*:?\s*)+', r'\1: ', t)
            m = re.match(r'^\(?([A-Da-d])\)?(?=[\s.):]|$)', t)
            if om and m and om.get(m[1].upper()) and om[m[1].upper()].lower()[:10] not in t.lower(): t = f'({m[1].upper()}) {om[m[1].upper()]}' if len(t) < 5 else t
            t = re.sub(r'\[\s*|\s*\]$', '', t) if t.count('[') == t.count(']') else t; t = re.sub(r'^(Format|Expression|Content|Organisation|Accuracy): (?:(?:FORMAT|EXPRESSION|CONTENT|ORGANI[SZ]ATION|ACCURACY)\b\s*:?\s*[-–]?\s*(?:1\s*[-–])?\s*:?\s*)+(?=\S)', r'\1: ', t, flags=re.I); t = t[:1].upper() + t[1:]
            if not t and not mk: continue
            out.append(f'<div class="step"><div class="t">{lab}{esc(t)}</div><div class="mk">{E.half(mk) if mk else ""}</div></div>'); lab = ''; a = ST.also(s['alt_accepted']) if s['alt_accepted'].strip() else ''
            if a and a.strip('() ').lower() not in t.lower(): out.append(f'<div class="acc">{esc(a)}</div>')
            if ST.lent(s): out.append(f'<div class="acc">({esc(ST.lent(s))})</div>')
    return ''.join(out)
def names(u): return ' and '.join(E.CH[c] for c in u.ch) if u.q > 6 else ''
def block(u, no, m=None):
    a = answer(u); i = a.find('</div></div>') + 12; return f'<div class="ans"><div class="keep"><div class="hd"><b>{no}</b> · {m or u.marks} marks<span class="src">{esc(u.src)}{" · " + esc(names(u)) if names(u) else ""}</span></div>{a[:i]}</div>{a[i:]}<div class="note small">{esc(LOSE[u.q])}</div></div>'

def papers():
    for p, got in PLAN['papers'].items(): whole(f'Prediction paper English {p}', f'Prediction paper English {p} · probabilities, not promises', got, 'papers/predictions-2027')

def whole(name, title, got, o):
    """one paper and its KEY: got = {question number: [uids in order]}"""
    if True:
        b = [sheet.front(title, 'English Core (301) · Class 12', '3 hours', '80'), '<p class="note">This paper has 13 questions in three sections, as the sample paper 2026-27. All questions are compulsory; the choices are printed inside them.</p>']; tot = 0
        k = [f'<h1>KEY · {esc(title)}</h1><p class="note">For your teacher: attach with your photographed answers. Don\'t open it before.</p><p class="note">Every line is the board\'s own marking scheme with its marks. “Also paid” lists other points the scheme accepts.</p>']
        for q in range(1, 14):
            us = [BY[x] for x in got[str(q)]]; assert all(u.ok and u.q == q for u in us)
            if q in SEC: b.append(f'<div class="sec">{SEC[q][0]}<small>{SEC[q][1]}</small></div>'); k.append(f'<h2>{SEC[q][0]} · {SEC[q][1]}</h2>')
            tot += {10: 5, 11: 2}.get(q, 1) * us[0].marks
            if q < 3: b.append(f'<div class="q long" data-id="{q}"><span class="qn">{q}.</span>{pic(us[0])}</div>'); k.append(block(us[0], q)); continue
            b.append(f'<div class="lead2"><span class="qn">{q}.</span>{LEAD[q]}<span class="m">{PAY[q]}</span></div>')
            for i, u in enumerate(us):
                lab = f'({ROM[i]})' if q in (10, 11) else f'({"AB"[i]})'
                if q not in (10, 11) and i: b.append('<div class="or">OR</div>')
                b.append(f'<div class="q{" long" if q in (7, 8, 9) else ""}" data-id="{q}{lab}"><span class="qn">{lab}</span>{pic(u)}</div>'); k.append(block(u, f'{q} {lab}'))
        assert tot == 80
        for r in sheet.pdfs([dict(body=CSS + ''.join(b), out=f'{o}/{name}.pdf', kind='paper', left=title, right='Kashvi'), dict(body=CSS + ''.join(k), out=f'{o}/{name} KEY.pdf', kind='key', left=f'KEY · {title}', right='Kashvi')]): sheet.require(r)
        print(f'{name}: 13 questions, {tot} marks, paper and KEY rendered, no fault')

QN = {1: 'Unseen passage', 2: 'Factual passage with data', 3: 'Notice', 4: 'Invitation or reply', 5: 'Letter', 6: 'Article or report', 7: 'Poem extract', 8: 'Vistas extract', 9: 'Flamingo prose extract', 10: 'Short answers, Flamingo', 11: 'Short answers, Vistas', 12: 'Long answer, Flamingo', 13: 'Long answer, Vistas'}
def bank():
    title = 'English 2027 · The most likely questions'; L = [BY[x] for x in PLAN['bank']]; oth = lambda u: 'judge it, or apply it to a new situation' if u.kind in ('evaluation', 'application') and u.q < 13 else E.SK.get(u.kind, u.kind); star = {}
    for u in L: star[u.uid] = len({BY[x].year for x in E.TW[u.uid]}) >= 3
    kinds = sorted(dict.fromkeys((u.q, oth(u)) for u in L), key=lambda k: k[0]); n = 0; lastq = None; last = None; stars = sum(star.values())
    b = [f'<h1>Kashvi · {title}</h1><p class="lead">{len(L)} real questions: up to ten for every kind the 13 questions have brought, spread over all chapters. Nothing here is promised to come. The form of each question is certain, the chapter is not, so no chapter stands before another. The answers are the second half, from page … on.</p>',
         f'<p class="note">Every question is the board\'s own print, cut from its 93 papers of 2022 to 2026. Some kinds have fewer than ten: the board asks them less often, or its other questions of that kind ask the same as one that stands here, or are left for your papers and mocks. Which of these it is, stands nowhere.' + (f' <span class="star">★</span> marks a wording asked in three different years ({stars} here).' if stars else ' No wording has come back in three different years, so no question carries a star.') + '</p>']; a = ['<h1 class="newpage">The answers</h1><p class="note">Every line of the board\'s marking scheme with its marks.</p>']
    for u in sorted(L, key=lambda u: (kinds.index((u.q, oth(u))), u.ch if u.q > 6 else [], -int(u.year))):
        k = (u.q, oth(u))
        if u.q != lastq: b.append(f'<h2 class="{"newpage" if lastq else ""}" style="font-size:15pt">Question {u.q} · {QN[u.q]}</h2>'); a.append(f'<h2>Question {u.q} · {QN[u.q]}</h2>')
        if u.q != lastq and u.q == 12: b.append('<p class="note">Since 2024 every long answer from Flamingo joins two texts, so only those stand here. The board\'s questions of 2022 and 2023 on one text alone are in the chapter Banks: good practice for one half of the answer.</p>')
        if k != last and sum(x[0] == u.q for x in kinds) > 1: h = f'<div class="topic kd"><b>{esc(k[1][0].upper() + k[1][1:])}</b><div class="meta">{sum((x.q, oth(x)) == k for x in L)} question{"s" if sum((x.q, oth(x)) == k for x in L) > 1 else ""}</div></div>'; b.append(h)
        lastq, last = u.q, k; n += 1; yrs = len({BY[x].year for x in E.TW[u.uid]})
        b.append(f'<div class="q{" long" if u.q in (1, 2, 7, 8, 9) else ""}" data-id="{n}"><span class="qn">{n}.</span>{pic(u)}<div class="src">{"<span class=star>★ asked in " + str(yrs) + " years</span> · " if star[u.uid] else ""}{esc(u.src)} · {u.marks} marks{" · " + esc(names(u)) if names(u) else ""}</div></div>'); a.append(block(u, n))
    out = f'instructor/predictions/2027/Kashvi · {title}.pdf'; doc = lambda f: dict(body=CSS + f + ''.join(b[1:] + a), out=out, kind='bank', left=f'Kashvi · {title}', right='likely, never certain')
    import pymupdf
    sheet.pdfs([doc(b[0])]); d = pymupdf.open(os.path.join(E.ROOT, out)); pg = next(i for i, p in enumerate(d, 1) if re.search(r'^The answers$', p.get_text(), re.M)); r = sheet.pdfs([doc(b[0].replace('page …', f'page {pg}'))])[0]; sheet.require(r)
    print('bank', n, 'questions,', len(kinds), 'kinds, starred', stars, ', answers from page', pg, 'of', d.page_count)

def ledger():
    D = os.path.join(E.ROOT, 'instructor/ledgers/incoming'); L = [('bank 2027 English', x) for x in PLAN['bank']] + [(f'Prediction paper English {p}', x) for p, g in PLAN['papers'].items() for v in g.values() for x in v]
    f = os.path.join(D, 'pe-english-served.csv'); old = [r for r in list(csv.reader(open(f)))[1:] if 'English' not in r[1]] if os.path.exists(f) else []
    with open(f, 'w', newline='') as h: w = csv.writer(h); w.writerow('date,paper,uid,label,marks,her result'.split(',')); w.writerows(old); w.writerows([LATER if x in PLAN.get('bank_added', []) else TODAY, p, r['instance_id'], BY[x].src, E.num(r['marks_part']) or (BY[x].marks if len(BY[x].rows) == 1 else ''), ''] for p, x in L for r in BY[x].rows)
    g = os.path.join(D, 'pe-english-figures.csv'); old = [r for r in list(csv.reader(open(g)))[1:] if not r[0].startswith('ENG-')] if os.path.exists(g) else []
    with open(g, 'w', newline='') as h:
        w = csv.writer(h); w.writerow('figure_id,file sha256,page,crop box,date'.split(',')); w.writerows(old)
        for _, x in L: c = BY[x].crop; w.writerow([f'ENG-{x}', c['sha256'], c['boxes'][0][0], ' + '.join('p%d:(%s)' % (y[0], ','.join(map(str, y[1:]))) for y in c['boxes']) + ' pt', LATER if x in PLAN.get('bank_added', []) else TODAY])
    print('ledger lines for', len(L), 'questions')

if __name__ == '__main__': {'bank': bank, 'papers': papers, 'ledger': ledger}[sys.argv[1]]()
