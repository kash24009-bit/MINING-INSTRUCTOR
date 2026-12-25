#!/usr/bin/env python3
"""build_pe_2027.py - PE from pe-plan.json: the bank "The most likely questions" and the prediction papers A and B with their KEYs
(MI-00 D17 parts 3 and 4). Questions are the board's own print; answers the scheme's lines. Prints counts only.
usage: python3 instructor/tools/build_pe_2027.py bank|papers|ledger"""
import collections, csv, json, math, os, re, sys
import pe_core as K, sheet
from sheet import esc
PLAN = json.load(open(os.path.join(K.ROOT, 'instructor/predictions/2027/pe-plan.json'))); BY = K.BY; TODAY = '2026-12-25'
SECT = dict(A=('Section A', 'Questions 1 to 18 · 1 mark each · all compulsory', ''), B=('Section B', 'Questions 19 to 24 · 2 marks each, 60 to 90 words · attempt any 5', ''), C=('Section C', 'Questions 25 to 30 · 3 marks each, 100 to 150 words · attempt any 5', ''),
            D=('Section D', 'Questions 31 to 33 · 4 marks each, case studies · all compulsory; a choice inside a question is printed there', ''), E=('Section E', 'Questions 34 to 37 · 5 marks each, 200 to 300 words · attempt any 3', ''))
RULES = '<p class="note" style="margin:0 0 3mm">This paper has 37 questions in five sections, as the sample paper 2026-27. Section A: 18 × 1 mark. Section B: any 5 of 6, 2 marks each. Section C: any 5 of 6, 3 marks each. Section D: 3 × 4 marks. Section E: any 3 of 4, 5 marks each. Total 70 marks.</p>'
WORDS = dict(MCQ='MCQ', AR='assertion-reason', DEF='define or name', CON='explain', PRD='benefits or effects', TST='test (purpose, procedure)', ASN='asana (procedure, benefits)', CMP='compare', APP='apply to a case', NUM='calculate', DGM='draw', FIX='make a fixture', GRF='read a table')

def paper(name, title, order, out_dir, kind='Prediction paper'):
    """paper and KEY; the paper is laid out four ways (cases whole or cut between their parts, wide or narrow gaps) and the shortest one
    is kept; returns the marks the scheme pays"""
    import pymupdf, tempfile
    k = [f'<h1>KEY · {esc(title)}</h1><p class="note">For your teacher: attach with your photographed answers. Don\'t open it before.</p><p class="note">Every line is the board\'s own marking scheme with its marks. “Also paid” lists other points the scheme accepts.</p>']; sec = None; total = 0
    for no, u in enumerate(order, 1):
        q = BY[u]
        if q.sec != sec: sec = q.sec; k.append(f'<h2>{SECT[sec][0]}</h2>')
        assert abs(q.total() - q.marks) < 1e-6 and q.crop; total += q.marks * K.SEC[sec][2] / K.SEC[sec][1]; k.append(K.key_block(q, no))
    assert [sum(BY[u].sec == s for u in order) for s in 'ABCDE'] == [18, 6, 6, 3, 4] and round(total) == 70
    def body(whole, gap):
        K.WHOLE = whole; b = [sheet.front(title, 'Physical Education (048) · Class 12', '3 hours', '70'), RULES, f'<style>.q{{margin-bottom:{gap}mm}}</style>']; sec = None
        for no, u in enumerate(order, 1):
            q = BY[u]
            if q.sec != sec: sec = q.sec; b.append(f'<div class="sec">{SECT[sec][0]}<small>{SECT[sec][1]}</small></div>')
            b.append(f'<div class="q{" long" if K.tall(q) else ""}" data-id="{no}"><span class="qn">{no}.</span>{K.picture(q)}</div>')
        return ''.join(b)
    P = f'{out_dir}/{name}.pdf'; Q = f'{out_dir}/{name} KEY.pdf'; best = None; tmp = os.path.join(tempfile.mkdtemp(), 'x.pdf'); keep = K.WHOLE
    for w, g in ((236, 4.6), (236, 3.2), (150, 4.6), (150, 3.2)):
        h = body(w, g); sheet.require(sheet.pdf(K.PCSS + h, tmp, 'paper', left=title, right='Kashvi')); d = pymupdf.open(tmp); last = max([i['bbox'][3] for i in d[-1].get_image_info()] or [0]); n = len(d) - (.4 if last > 300 else 0)      # a last page with a few lines only counts as a bad end
        if best is None or n < best[0]: best = (n, h)
    K.WHOLE = keep
    for r in sheet.pdfs([dict(body=K.PCSS + best[1], out=P, kind='paper', left=title, right='Kashvi'), dict(body=K.PCSS + ''.join(k), out=Q, kind='key', left=f'KEY · {title}', right='Kashvi')]): sheet.require(r)
    print(f'{name}: {len(order)} questions, {round(total)} marks to answer, {len(pymupdf.open(os.path.join(K.ROOT, P)))} pages, scheme lines for every question; paper and KEY rendered, no fault'); return P, Q

def typeset(q):
    """a sample-paper question (its PDF is not in a repository): the vault's words"""
    rows = q.rows; r = rows[0]; st = re.sub(r'\s*\((sic)[^()]*\)', '', r['stem'])
    if len(rows) > 1:                                        # the mine split the question; each row keeps the other parts in brackets
        nz = lambda t: re.sub(r'[^a-z0-9]+', ' ', t.lower()).strip(); full = re.sub(r'\s+', ' ', re.sub(r'[()]', '', st)).strip(); st = full
        for x in rows[1:]:
            c = K.asked(x)
            if nz(c) not in nz(st) and nz(re.sub(r'[()]', '', x['stem'])) != nz(full): st += ' ' + c
    if ' | Column II' in st: h, a, b = re.match(r'(.*?)Column I: (.*?) \| Column II: (.*)', st).groups(); st = h + ''.join(f'<br>Column {n}: ' + x for n, x in (('I', a), ('II', b)))
    o = K.options(r); ho = '<div class="opts">' + ''.join(f'<div><b>({a})</b>{esc(t)}</div>' for a, t in o.items()) + '</div>' if o else ''
    st = re.sub(r'\s*((?:Assertion \(A\)|Reason \(R\))\s*:|In (?:the )?context of the above)', r'<br>\1', esc(st)).replace('&lt;br&gt;', '<br>'); return f'<p>{st}</p>{ho}'

def bank():
    title = 'PE 2027 · The most likely questions'; order = [BY[u] for u in PLAN['bank']]; T = K.FC; n = 0; by = collections.defaultdict(list)
    for q in order: by[q.topic].append(q)
    star = {q.uid: len(K.wording(q)) >= 3 for q in order}; stars = sum(star.values()); sq = sum(q.kind == 'SQP' for q in order); none = [t for t in T if not by[t]]; want = sum(min(6, max(1, math.ceil(float(r['marks_expected']) * 1.2 - 1e-9))) for r in T.values())
    b = [f'<h1>Kashvi · {title}</h1><p class="lead">{len(order)} real questions, topic by topic, the topic that brings the most marks first. Nothing here is promised to come: a topic is likely, a single question never is. All the answers stand in the second half, from page … on.</p>',
         f'<p class="note">Every question is the board\'s own print, cut from its paper; {sq} come from the sample paper 2026-27 and are typed from it. <span class="star">★</span> marks a wording the board has asked in three or more different years ({stars} here). '
         f'By the rule (expected marks × 1.2, one to six a topic) the bank would hold {want}; PE has one main paper a year, and what your prediction papers and mocks ask is left out here, in other words too. So it holds {len(order)} real questions, and {len(none)} of the {len(T)} topics are left to the Pack.</p>']; a = ['<h1 class="newpage">The answers</h1><p class="note">Every line of the board\'s marking scheme with its marks, then what usually loses marks.</p>']
    for t, r in sorted(T.items(), key=lambda x: int(x[1]['rank'])):
        lv = r['level']; b.append(f'<div class="topic"><span class="chip {lv}">{lv}</span> <b>{r["rank"]} · {esc(K.FP_name(t))}</b><div class="meta">Unit {K.ROMAN[r["chapter"]]} · {float(r["marks_expected"]):.1f} marks expected · chance on the paper {r["chance_on_one_paper"]} · asked in {r["years_asked"]} of {r["of_years"]} years</div></div>')
        if not by[t]: b.append('<p class="note">Learn this topic from the Pack.</p>')
        for q in by[t]:
            n += 1; body = K.picture(q) if q.crop else typeset(q); m = '' if q.crop else f'<span class="m">{q.marks}</span>'
            b.append(f'<div class="q{" long" if q.crop and K.tall(q) else ""}" data-id="{n}"><span class="qn">{n}.</span>{m}{body}<div class="src">{"<span class=star>★ asked in " + str(len(K.wording(q))) + " years</span> · " if star[q.uid] else ""}{esc(q.src)} · {q.marks} mark{"s" if q.marks > 1 else ""} · {"case" if q.sec == "D" else WORDS.get(q.type, q.type)}</div></div>'); a.append(K.key_block(q, n))
    out = f'instructor/predictions/2027/Kashvi · {title}.pdf'; docs = lambda b0: dict(body=K.PCSS + ''.join([b0] + b[1:] + a), out=out, kind='bank', left=f'Kashvi · {title}', right='likely, never certain')
    r = sheet.pdfs([docs(b[0])])[0]; import pymupdf                 # the page on which the answers begin, read from the first print
    pg = next(i for i, p in enumerate(pymupdf.open(os.path.join(K.ROOT, out)), 1) if p.get_text().strip().startswith('The answers') or '\nThe answers\n' in p.get_text())
    r = sheet.pdfs([docs(b[0].replace('page …', f'page {pg}'))])[0]; sheet.require(r); print('bank', len(order), 'questions', len(T) - len(none), 'topics; starred', stars, '; answers from page', pg)

def ledger():
    """lines for the first session, with the ledgers' own columns"""
    D = os.path.join(K.ROOT, 'instructor/ledgers/incoming'); f = os.path.join(D, 'pe-english-served.csv'); old = [r for r in csv.reader(open(f)) if not r[1].startswith(('bank 2027 PE', 'Prediction paper PE'))][1:] if os.path.exists(f) else []
    new = [[TODAY, 'bank 2027 PE', i] for i in PLAN['bank']] + [[TODAY, f'Prediction paper PE {p}', i] for p, o in PLAN['papers'].items() for i in o]
    with open(f, 'w', newline='') as h: w = csv.writer(h); w.writerow('date,paper,uid,label,marks,her result'.split(',')); w.writerows(old); w.writerows([[d, p, r['instance_id'], BY[u].src, BY[u].marks if len(BY[u].rows) == 1 else '', ''] for d, p, u in new for r in BY[u].rows])
    g = os.path.join(D, 'pe-english-figures.csv'); old = [r for r in csv.reader(open(g)) if not r[0].startswith('PHE-')][1:] if os.path.exists(g) else []
    with open(g, 'w', newline='') as h:
        w = csv.writer(h); w.writerow('figure_id,file sha256,page,crop box,date'.split(',')); w.writerows(old)
        for _, _, u in new:
            c = BY[u].crop
            if c: w.writerow([f'PHE-{u}', c['sha256'], c['boxes'][0][0], ' + '.join('p%d:(%s)' % (x[0], ','.join(map(str, x[1:]))) for x in c['boxes']) + ' pt', TODAY])
    print('ledger lines', len(new), 'questions')

if __name__ == '__main__':
    w = sys.argv[1]
    if w == 'bank': bank()
    if w == 'papers':
        for p, o in PLAN['papers'].items(): paper(f'Prediction paper PE {p}', f'Prediction paper PE {p} · probabilities, not promises', o, 'papers/predictions-2027')
    if w == 'ledger': ledger()
