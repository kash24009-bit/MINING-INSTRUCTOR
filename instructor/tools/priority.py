#!/usr/bin/env python3
"""priority.py - the 2027 priority list (MI-00 D17, her order 37a part 2): "Kashvi · Physics 2027 · What to learn first".
Page 1 the map and the proof (five charts), then every topic by rank, then the same topics in NCERT order. Every number comes from
forecast.py's own functions, instructor/index/<subject>.csv and instructor/predictions/2027/<subject>-topics.csv / -kinds-in-topic.csv
(kinds.py). Mended on 25 Dec 2026 after the second-helper checks: kinds stand in their own topic with a chance tested for kinds, marks
are rounded once, the years are the vault's own, syllabus topics without a question are named, names read as English and maths.
usage: python3 instructor/tools/priority.py physics chemistry maths"""
import collections, csv, json, os, re, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..', '..')); sys.path[:0] = [HERE, os.path.join(ROOT, 'tools')]

from fcfix import fc                                     # her program, with one input date put right  # noqa: E402

import sheet                                             # noqa: E402
from sheet import esc                                    # noqa: E402
fc.IDX = os.path.join(ROOT, 'instructor', 'index'); PRED = os.path.join(ROOT, 'instructor', 'predictions', '2027')
NAME = dict(physics='Physics', chemistry='Chemistry', maths='Maths'); CODE = dict(physics='Physics (042)', chemistry='Chemistry (043)', maths='Mathematics (041)')
VAULT = dict(physics='PHY', chemistry='CHE', maths='MAT')
LINE = 'This is where to start, not what to leave out.'
# the marks the syllabus of 2026-27 gives its units, as (first chapter, last chapter, marks)
UNITS = {'physics': ((1, 3, 16), (4, 7, 17), (8, 10, 18), (11, 13, 12), (14, 14, 7)), 'chemistry': tuple((i + 1, i + 1, m) for i, m in enumerate((7, 9, 7, 7, 7, 6, 6, 8, 6, 7))),
         'maths': ((1, 2, 8), (3, 4, 10), (5, 9, 35), (10, 11, 14), (12, 12, 5), (13, 13, 8))}
TOLD = ((10, 14), (30, 36), (49, 49), (70, 66), (91, 81))   # her order 37a, 2a: chance told and what came, nine tests, three subjects
BLUE, ORANGE, AQUA, GREY, INK, SOFT, GRID = '#257de0', '#f47230', '#00b894', '#8a8a8a', '#191919', '#555555', '#e3e3e3'
LEVEL = dict(HIGH='#1757ac', MEDIUM='#84b9f3', LOW='#dfe3e8'); W = 249                       # a chart is 88 mm wide, one unit = one point
HEAT = ((0, '#ffffff'), (.5, '#cfe4fc'), (1, '#84b9f3'), (2, '#257de0'), (99, '#0e3d7e'))   # marks a paper: none, under ½, ½ to 1, 1 to 2, 2 and more
half = lambda x: ('½' if x == .5 else f'{int(x)}½' if x % 1 == .5 else f'{x:g}')
rd = lambda p: list(csv.DictReader(open(p, encoding='utf-8')))
few = lambda v: f'{v:.1f}' if v >= .05 else 'under 0.1'     # the marks as printed in the lists, rounded once
one = lambda t, *w: f'{t} mark' + ('' if t in ('½', '1') else 's')

# ------------------------------------------------------------------------------------------------ names as she reads them
CHAP = {'Applications of Derivatives': 'Application of Derivatives', 'Application of the Integrals': 'Application of Integrals', 'Three-dimensional Geometry': 'Three Dimensional Geometry'}   # NCERT's own names
SHORT = {'Semiconductor Electronics: Materials, Devices and Simple Circuits': 'Semiconductor Electronics', 'Electrostatic Potential and Capacitance': 'Potential and Capacitance', 'Dual Nature of Radiation and Matter': 'Dual Nature',
         'Moving Charges and Magnetism': 'Moving Charges', 'Ray Optics and Optical Instruments': 'Ray Optics', 'Electric Charges and Fields': 'Charges and Fields', 'Aldehydes, Ketones and Carboxylic Acids': 'Aldehydes, Ketones, Acids',
         'Continuity and Differentiability': 'Continuity, Differentiability', 'Inverse Trigonometric Functions': 'Inverse Trigonometry', 'Three Dimensional Geometry': '3D Geometry', 'Alcohols, Phenols and Ethers': 'Alcohols, Phenols, Ethers',
         'Haloalkanes and Haloarenes': 'Haloalkanes, Haloarenes'}
chapter = lambda n: CHAP.get(n, n)
short = lambda n: SHORT.get(chapter(n), chapter(n))
TOPIC = {'Methods of Preparation of Diazonium Salts, Chemical Reactions, Chemical Reactions (sic) Importance of Diazonium Salts in Synthesis of Aromatic Compounds': 'Diazonium salts: preparation, chemical reactions, importance in the synthesis of aromatic compounds',
         'Nomenclature Structure of Carboxyl Group (sic), Methods of Preparation of Carboxylic Acids': 'Nomenclature and structure of the carboxyl group, preparation of carboxylic acids',
         "Werner's Theory of Coordination Compound (sic)": "Werner's theory of coordination compounds", 'Physical Propeties (sic) (diazonium salts)': 'Physical properties (diazonium salts)', 'Simple problems': 'Simple problems from real-life situations'}
PROPER = re.compile(r"^\W*(Werner|Nernst|Kohlrausch|Gibbs|EMF|SN[12]|D-L|C-X|Periodic|Table)\b")


def tname(s, raw):
    """a topic's name as HTML: the syllabus words, without the miner's notes, in one spelling; formulas set as maths"""
    t = TOPIC.get(raw, raw).replace(' [sub-topic, not printed]', '')
    if s == 'chemistry' and raw not in TOPIC:
        ws = t.split(' '); t = ' '.join(w if PROPER.match(w) else w.lower() for w in ws).replace('sn1', 'SN1').replace('sn2', 'SN2')
    t = t[:1].upper() + t[1:] if not t.startswith('p-n') else t
    if s == 'maths' and re.search(r'\bint \(|\^-1|\bdy/dx', t):
        t = esc(t)
        t = re.sub(r'sin\^-1 x, cos\^-1 x and tan\^-1 x', r'<tex>\\sin^{-1}x</tex>, <tex>\\cos^{-1}x</tex> and <tex>\\tan^{-1}x</tex>', t)
        t = re.sub(r'dy/dx \+ py = q', r'<tex>\\dfrac{dy}{dx}+py=q</tex>', t); t = re.sub(r'dx/dy \+ px = q', r'<tex>\\dfrac{dx}{dy}+px=q</tex>', t)
        t = re.sub(r'int \((dx|px \+ q)\)/(sqrt)?\(([^()]*)\)( dx)?', lambda m: '<tex>\\displaystyle\\int\\!\\dfrac{%s}{%s}%s</tex>' % (m[1], ('\\sqrt{%s}' if m[2] else '%s') % m[3].replace('+/-', '\\pm '), '\\,dx' if m[4] else ''), t)
        t = re.sub(r'int sqrt\(([^()]*)\) dx', lambda m: '<tex>\\displaystyle\\int\\!\\sqrt{%s}\\,dx</tex>' % m[1].replace('+/-', '\\pm '), t); assert 'int ' not in re.sub('<tex>.*?</tex>', '', t), t
        t = t.replace('</tex>, ', ',</tex> ')                # a comma never opens a line
        return f'<span style="line-height:2.15">{t}</span>' if '\\int' in t else t
    return esc(t)


def kname(k):
    return esc(k.replace('(A-R)', '(assertion-reason)').replace('A-R)', 'assertion-reason)'))


# ------------------------------------------------------------------------------------------------ the numbers
def proof(s, Y=2026):
    """the numbers of the charts for year Y, told only from the years before it"""
    P, T, K = fc.load(s); ct = {t: v[0] for t, v in T.items()}; sc, ch, n = fc.tell(s, P, ct, Y, 1)
    M, F = fc.table(s, P, 1); true = {c: M[('MAIN', Y)].get(c, 0) for c in sc}; names = sorted(sc); rng = np.random.default_rng(1)
    A, B = (lambda c: (int((c < .6).sum()) + 1, int((c < .85).sum()) + 1))(np.cumsum([sc[c] for c in fc.order(sc)]) / fc.TOT[s])
    rnd = [{c: rng.random() for c in names} for _ in range(100)]
    steps = sorted({*range(5, len(names), 5), len(names)})
    line = {'list': [], 'random': [], 'perfect': []}
    for N in steps:
        line['list'].append(100 * fc.test(s, P, sc, Y, 1, N)); line['perfect'].append(100 * fc.test(s, P, true, Y, 1, N))
        line['random'].append(100 * fc.mean([fc.test(s, P, r, Y, 1, N) for r in rnd]))
    C = fc.table(s, P, 3)[0]; chap = sorted(set(ct.values())); cname = {v[0]: v[1] for v in T.values()}
    told = {c: fc.mean([C[('MAIN', y)].get(c, 0) for y in range(2023, Y)]) for c in chap}; came = {c: C[('MAIN', Y)].get(c, 0) for c in chap}
    old = {v[2] for p in P.values() if p['year'] < Y or p['kind'] == 'SQP' for q in p['q'].values() for v in q['parts']}
    new = 100 * fc.mean([1 - fc.held(s, p, old, 2) / fc.TOT[s] for p in P.values() if p['kind'] == 'MAIN' and p['year'] == Y])
    ph = json.load(open(os.path.join(PRED, 'proof.json')))[s][str(Y)]
    marks, _, _ = fc.tell(s, P, ct, 2027, 1); first = min(p['year'] for p in P.values() if p['kind'] == 'MAIN')
    return dict(steps=steps, line=line, told=told, came=came, cname=cname, new=new, papers=sum(p['kind'] == 'MAIN' and p['year'] == Y for p in P.values()), A=A, B=B, marks=marks, first=first,
                year={t: [M.get(('MAIN', y), {}).get(t, 0) for y in (2023, 2024, 2025, 2026)] for t in T}, npapers=collections.Counter(p['kind'] for p in P.values()), **ph)


def usual(s):
    """the marks a kind usually carries in its topic: the commonest size of its questions in main and compartment papers (copies counted
    once a year); a second size is named when it came at least half as often. Only in VI or sample papers: that is said"""
    m = collections.defaultdict(lambda: collections.defaultdict(collections.Counter)); seen = set()
    for r in rd(os.path.join(fc.IDX, s + '.csv')):
        if r['deleted_syllabus'] == 'y' or not float(r['marks'] or 0) or (r['family'], r['year'], r['paper_kind']) in seen:
            continue
        seen.add((r['family'], r['year'], r['paper_kind'])); base = 'board' if r['paper_kind'] in ('MAIN', 'COMPT') else 'VI' if r['paper_kind'] == 'VI' else 'SQP27' if r['year'] == '2027' else 'SQP'
        for k in ((r['topic_id'], r['pattern_code']), ('', r['pattern_code'])):
            m[k][base][float(r['marks'])] += 1
    out = {}
    for k, c in m.items():
        base = next(b for b in ('board', 'VI', 'SQP27', 'SQP') if c.get(b)); top = c[base].most_common(); a = top[0]; b = [x for x in top[1:] if x[1] >= .5 * a[1]][:1]
        out[k] = one(' or '.join(half(x) for x in sorted([a[0]] + [x[0] for x in b]))) + {'board': '', 'VI': ', papers for the visually impaired only', 'SQP27': ', new sample paper only', 'SQP': ', sample paper only'}[base]
    return out


def units(s, T):
    """the syllabus's own marks by unit beside this list's, in one sentence"""
    m = collections.defaultdict(float)
    for t in T:
        m[int(t['chapter'])] += t['m']
    L = [(f'{a}' if a == b else f'{a} and {b}' if b == a + 1 else f'{a} to {b}', w, sum(m[c] for c in range(a, b + 1))) for a, b, w in UNITS[s]]; assert sum(w for _, w, _ in L) == fc.TOT[s], s
    far = max(abs(round(x, 1) - w) for _, w, x in L)
    if far < .25 and all(a == b for a, b, _ in UNITS[s]):
        return 'The syllabus gives the chapters ' + ', '.join(str(w) for _, w, _ in L[:-1]) + f' and {L[-1][1]} marks; no bar is more than {max(far, .1):.1f} away from that.'
    return 'By units, the syllabus gives and this list expects: Chapters ' + ' · '.join(f'{k}: {w} and {x:.1f}' for k, w, x in L) + '.'


# ------------------------------------------------------------------------------------------------ the charts (one unit = one point)
def text(x, y, t, size=7.8, fill=INK, anchor='start', weight='400'):
    return f'<text x="{x:.1f}" y="{y:.1f}" font-family="Inter" font-size="{size}" fill="{fill}" text-anchor="{anchor}" font-weight="{weight}">{esc(t)}</text>'


svg = lambda h, o: f'<svg viewBox="0 0 {W} {h:.0f}" width="100%" style="display:block">{"".join(o)}</svg>'


def chart_held(p, h=184):
    """share of the 2026 papers held after the first N topics: this list, topics at random, a perfect list"""
    L, R, T, Bm = 27, 56, 14, 27; X = lambda n: L + (W - L - R) * n / p['topics']; Y = lambda v: T + (h - T - Bm) * (1 - v / 100); o = []
    for v in (0, 25, 50, 75, 100):
        o.append(f'<line x1="{L}" x2="{W - R}" y1="{Y(v):.1f}" y2="{Y(v):.1f}" stroke="{GRID if v else SOFT}" stroke-width=".7"/>' + text(L - 4, Y(v) + 2.8, f'{v}%', 7.6, SOFT, 'end'))
    for n in range(0, p['topics'] + 1, 20 if p['topics'] > 60 else 10):
        o.append(text(X(n), h - Bm + 11, n, 7.6, SOFT, 'middle'))
    o.append(text((L + W - R) / 2, h - 4, 'topics learnt', 7.8, SOFT, 'middle'))
    for k, col, wd in (('random', GREY, 1.6), ('perfect', AQUA, 1.6), ('list', BLUE, 2.2)):
        pts = [(0, 0)] + list(zip(p['steps'], p['line'][k])); o.append('<polyline fill="none" stroke-linejoin="round" stroke-linecap="round" stroke="%s" stroke-width="%s" points="%s"/>' % (col, wd, ' '.join(f'{X(a):.1f},{Y(b):.1f}' for a, b in pts)))
    A = p['A']; at = lambda k: float(np.interp(A, [0] + p['steps'], [0] + p['line'][k]))
    o.append(f'<line x1="{X(A):.1f}" x2="{X(A):.1f}" y1="{Y(0):.1f}" y2="{Y(100):.1f}" stroke="{SOFT}" stroke-width=".9" stroke-dasharray="3.5 2.6"/>')
    for k, col in (('random', GREY), ('list', BLUE), ('perfect', AQUA)):
        o.append(f'<circle cx="{X(A):.1f}" cy="{Y(at(k)):.1f}" r="3.3" fill="{col}" stroke="#fff" stroke-width="1.4"/>')
    o.append(text(X(A) + 6, Y(at('list')) + 9.5, f"{p['high_held']}%", 9, INK, weight='600'))
    o.append(text(X(A) + 6, Y(at('random')) + 9, f"{p['random_high']}%", 7.8, SOFT)); o.append(text(X(A) - 5, Y(at('perfect')) - 4, f"{p['best_high']}%", 7.8, SOFT, 'end'))
    o.append(text(X(A), T - 5, f'the {A} HIGH topics', 7.8, SOFT, 'middle')); ly = T + 34
    for k, col, t in (('perfect', AQUA, 'perfect list'), ('list', BLUE, 'this list'), ('random', GREY, 'at random')):
        o.append(f'<line x1="{W - R + 4}" x2="{W - R + 12}" y1="{ly:.1f}" y2="{ly:.1f}" stroke="{col}" stroke-width="2.2"/>' + text(W - R + 15, ly + 2.7, t, 7.6)); ly += 12
    return svg(h, o)


def bar(x, y, w, h, col, r=1.8):
    r = min(r, w / 2); return f'<path d="M{x:.1f},{y:.1f} h{w - r:.1f} q{r:.1f},0 {r:.1f},{r:.1f} v{h - 2 * r:.1f} q0,{r:.1f} -{r:.1f},{r:.1f} h-{w - r:.1f} z" fill="{col}"/>'


def chart_map(rows, row_h, label_w=104):
    """where the marks of 2027 are expected: one bar a chapter, split into the marks of its HIGH, MEDIUM and LOW topics"""
    top = 17; big = max(sum(v) for _, v in rows); X = lambda v: (W - label_w - 24) * v / big; o = []; x = label_w
    for k in ('HIGH', 'MEDIUM', 'LOW'):
        o.append(f'<rect x="{x}" y="2" width="8" height="8" rx="1.6" fill="{LEVEL[k]}"/>' + text(x + 11, 9, k, 7.4)); x += 34 if k == 'HIGH' else 48
    for i, (n, v) in enumerate(rows):
        y = top + i * row_h; hh = min(row_h - 4, 9.5); o.append(text(label_w - 5, y + hh / 2 + 2.8, n, 7.8, INK, 'end')); x = label_w
        for a, k in zip(v, ('HIGH', 'MEDIUM', 'LOW')):
            if X(a) > .7:
                o.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{max(X(a) - 1, .5):.1f}" height="{hh:.1f}" fill="{LEVEL[k]}"/>'); x += X(a)
        o.append(text(x + 3, y + hh / 2 + 2.8, f'{sum(v):.1f}', 7.6, SOFT))
    return svg(top + row_h * len(rows), o)


def bars(rows, label_w, row_h=17, vmax=None, unit=''):
    """pairs of horizontal bars, told and came, the value at each tip"""
    top = 17; vmax = vmax or max(max(a, b) for _, a, b in rows); X = lambda v: (W - label_w - 26) * v / vmax; o = []
    for i, (t, c) in enumerate((('told', BLUE), ('came', ORANGE))):
        o.append(f'<rect x="{label_w + 40 * i}" y="2" width="8" height="8" rx="1.6" fill="{c}"/>' + text(label_w + 40 * i + 11, 9, t, 7.6))
    bh = (row_h - 4.4) / 2
    for i, (n, a, b) in enumerate(rows):
        y = top + i * row_h; o.append(text(label_w - 5, y + bh + 3, n, 7.8, INK, 'end'))
        for j, (v, c) in enumerate(((a, BLUE), (b, ORANGE))):
            yy = y + j * (bh + .8); ww = max(X(v), .8); o.append(bar(label_w, yy, ww, bh, c) + text(label_w + ww + 3, yy + bh / 2 + 2.4, f'{v:g}{unit}' if unit else f'{v:.1f}', 7, SOFT))
    h = top + row_h * len(rows); o.append(f'<line x1="{label_w}" x2="{label_w}" y1="{top - 1}" y2="{h - 2}" stroke="{SOFT}" stroke-width=".7"/>')
    return svg(h, o)


def strip(v):
    return '<span class="strip">' + ''.join(f'<i style="background:{next(c for top, c in HEAT if (x <= 0 if not top else x < top))}"></i>' for x in v) + '</span>'


CSS = """<style>.kind{font-size:7.7pt;color:#333;margin-top:.35mm;padding-left:2.4mm;text-indent:-2.4mm}.kind:before{content:"– "}.soft{color:#666;font-weight:400}table.big tbody.t{break-inside:avoid}table.big tr.k td{border-top:0;padding-top:0;padding-bottom:1.5mm}
table.big td{padding-bottom:.5mm}.strip{white-space:nowrap}.strip i{display:inline-block;width:3.1mm;height:3.1mm;border:.18mm solid #9db6d3;border-radius:.5mm;margin-right:.5mm;vertical-align:-.45mm}.chap{break-inside:avoid;margin-top:4.5mm}.chap h3{margin:0 0 1mm}
.two{display:grid;grid-template-columns:1fr 1fr;gap:1.6mm 8mm;margin-top:1.5mm}.two h3{margin:1.4mm 0 1mm;font-size:9.6pt}.two p{font-size:8.6pt;margin:.8mm 0 0;line-height:1.35}th.y{white-space:nowrap}</style>"""


def build(s):
    from milib import Vault
    p = proof(s); T = rd(os.path.join(PRED, s + '-topics.csv')); kinds = collections.defaultdict(list); us = usual(s); title = f'{NAME[s]} 2027 · What to learn first'; kp = json.load(open(os.path.join(PRED, 'kinds-proof.json')))[s]
    for t in T:
        t['m'] = p['marks'][t['topic_id']]; assert f"{t['m']:.2f}" == t['marks_expected'], t['topic_id']
    for k in rd(os.path.join(PRED, s + '-kinds-in-topic.csv')):
        kinds[k['topic_id']].append(k)
    n = collections.Counter(t['level'] for t in T); tot = {l: sum(t['m'] for t in T if t['level'] == l) for l in n}; chaps = sorted(p['told'])
    rows = [(short(p['cname'][c]), p['told'][c], p['came'][c]) for c in chaps]; low = 100 - p['high_medium_held']; miss = {r[0]: round(abs(r[1] - r[2]), 2) for r in rows}
    far = [r for r in rows if miss[r[0]] == max(miss.values())]; same = len({(f'{r[1]:.1f}', f'{r[2]:.1f}') for r in far}) == 1
    farthest = (' and '.join(esc(r[0]) for r in far) + (' were' if len(far) > 1 else ' was') + f' furthest off, told {far[0][1]:.1f} and came {far[0][2]:.1f}') if same else ' and '.join(f'{esc(r[0])} (told {r[1]:.1f}, came {r[2]:.1f})' for r in far) + ' were furthest off'
    map27 = [(short(p['cname'][c]), [sum(t['m'] for t in T if t['chapter'] == c and t['level'] == l) for l in ('HIGH', 'MEDIUM', 'LOW')]) for c in chaps]
    kt = [(f'told {a}%', a, c) for a, c, _ in kp['told_came_n']]; sure = kp['told_came_n'][-1]; rh = 11.2 if len(chaps) > 12 else 14.5
    syl = Vault(VAULT[s]).syl.values(); none = [x for x in syl if x['status'] == 'IN' and x['topic_id'] not in p['marks']]
    b = [f'<h1>Kashvi · {title}</h1><p class="lead" style="margin-bottom:1mm">Every topic of {CODE[s]}, in the order that brings the most marks first. It counts what the board really asked from {p["first"]} to 2026 and in the new sample paper, '
         'and it was tested by hiding the papers of 2026 and telling them only from the years before.</p>',
         '<div class="two"><div>',
         f'<h3>The map of 2027: the {fc.TOT[s]} marks, chapter by chapter</h3>{chart_map(map27, rh)}<p>Each bar is the marks expected from a chapter, split into its HIGH, MEDIUM and LOW topics. {units(s, T)}</p></div><div>',
         f'<h3>The papers of 2026: how much the list held</h3>{chart_held(p)}<p>The first {p["A"]} topics, out of {p["topics"]}, held <b>{p["high_held"]}%</b> of the marks of 2026; the same number at random held {p["random_high"]}%, a perfect list {p["best_high"]}%.</p></div><div>',
         f'<h3>Every chapter in 2026: marks told and came</h3>{bars(rows, 104, row_h=15.4 if len(rows) > 12 else 18.5)}<p>Told is the plain average of the main papers of 2023 to 2025. A chapter was missed by {p["chapter_miss"]:g} marks on average; {farthest}.</p></div><div>',
         f'<h3>Chance of a topic: told, and how often it came</h3>{bars([(f"told {a}%", a, c) for a, c in TOLD], 44, 17, vmax=100, unit="%")}<p>Physics, Chemistry and Maths together, tests of 2024 to 2026: topics told as 70% sure came in 66 papers of 100.</p>',
         f'<h3>Chance of a kind of question ({NAME[s]})</h3>{bars(kt, 44, 17, vmax=100, unit="%")}<p>Single kinds are far less sure than topics: the surest group was told {sure[0]}% and came {sure[1]}%.</p></div></div>',
         f'<div class="slip" style="margin-top:3mm;font-size:9.2pt"><b>What it missed.</b> {low}% of the marks of 2026 came from topics it had called LOW, and {round(p["new"])}% from kinds of question that stand in none of the papers of {p["first"]} to 2025. So LOW is learnt last, never left out.</div>',
         f'<p class="small" style="margin-top:2mm"><span class="chip HIGH">HIGH</span> the first {n["HIGH"]} topics, {tot["HIGH"]:.0f} of the {fc.TOT[s]} marks &nbsp; <span class="chip MEDIUM">MEDIUM</span> the next {n["MEDIUM"]}, {tot["MEDIUM"]:.0f} marks &nbsp; '
         f'<span class="chip LOW">LOW</span> the last {n["LOW"]}, {tot["LOW"]:.0f} marks. <b>Marks expected</b> is an average over many papers: a topic told 1.7 marks may bring 0 in one paper and 3 in another. <b>Chance</b> is the chance to stand on one given main paper.</p>',
         '<h2 class="newpage">Every topic, the most marks first</h2>',
         '<p class="small">Under each topic stand the first three kinds of question it brings, each with its usual marks and its own chance to stand on one paper. The four squares are the main papers of 2023, 2024, 2025 and 2026: '
         f'{strip([0])}not asked &nbsp;{strip([.2])}under ½ mark a paper &nbsp;{strip([.7])}½ to 1 &nbsp;{strip([1.5])}1 to 2 &nbsp;{strip([3])}2 and more.</p>']
    b.append('<table class="list big"><thead><tr><th class="n">rank</th><th>topic, and its first kinds of question</th><th>chapter</th><th class="n">marks<br>expected</th><th class="n">chance on<br>one paper</th><th class="y">main papers<br>2023 to 2026</th><th class="n">years<br>asked</th><th></th><th></th></tr></thead>')
    for t in T:
        ks = ''.join(f'<div class="kind">{kname(k["kind"])} <span class="soft">· {us.get((k["topic_id"], k["pattern_code"])) or us.get(("", k["pattern_code"]), "")} · {k["chance_on_one_paper"]}</span></div>' for k in kinds[t['topic_id']][:3])
        b.append(f'<tbody class="t"><tr><td class="n"><b>{t["rank"]}</b></td><td><b>{tname(s, t["topic"])}</b></td><td>{int(t["chapter"])} · {esc(short(t["chapter_name"]))}</td><td class="n"><b>{few(t["m"])}</b></td>'
                 f'<td class="n">{t["chance_on_one_paper"]}</td><td>{strip(p["year"][t["topic_id"]])}</td><td class="n">{t["years_asked"]} of {t["of_years"]}</td><td><span class="chip {t["level"]}">{t["level"]}</span></td><td><span class="box"></span></td></tr>'
                 f'<tr class="k"><td></td><td colspan="8">{ks}</td></tr></tbody>')
    b.append('</table>')
    if none:
        b.append('<div class="slip keep" style="margin-top:4mm;font-size:8.9pt"><b>In the syllabus, but with no question in any paper read:</b> ' + '; '.join(f'{tname(s, x["topic"])} (Chapter {int(x["chapter"])})' for x in none) + '. They can still be asked: read them once in NCERT.</div>')
    b.append('<h2 class="newpage">The same topics in NCERT order</h2>'); by = collections.defaultdict(list); order = {r['topic_id']: [int(x) for x in r['section_no'].split('.')] for r in rd(os.path.join(PRED, 'ncert-order.csv')) if r['subject'] == VAULT[s]}
    for t in T:
        by[t['chapter']].append(t)
    for c in sorted(by):
        ts = sorted(by[c], key=lambda t: (order[t['topic_id']], t['topic_id'])); m = sum(t['m'] for t in ts)
        b.append(f'<div class="chap"><h3>Chapter {int(c)} · {esc(chapter(ts[0]["chapter_name"]))} <span class="soft">· {m:.1f} marks expected</span></h3><table class="list"><thead><tr><th>topic</th><th class="n">marks expected</th><th class="n">chance</th><th class="n">rank</th><th></th><th></th></tr></thead><tbody>')
        b += [f'<tr><td>{tname(s, t["topic"])}</td><td class="n" style="width:20mm">{few(t["m"])}</td><td class="n" style="width:13mm">{t["chance_on_one_paper"]}</td><td class="n" style="width:12mm">{t["rank"]}</td>'
              f'<td style="width:19mm;padding-left:3mm"><span class="chip {t["level"]}">{t["level"]}</span></td><td style="width:6mm"><span class="box"></span></td></tr>' for t in ts]
        b.append('</tbody></table></div>')
    out = f'instructor/predictions/2027/Kashvi · {title}.pdf'
    rep = sheet.pdf(CSS + ''.join(b), out, kind='list', left=f'Kashvi · {title}', right=LINE); sheet.require(rep)
    print(s, f'{len(T)} topics', dict(n), 'expected', {k: round(v, 1) for k, v in tot.items()}, f'2026: {p["A"]} HIGH held {p["high_held"]}%, random {p["random_high"]}%, best {p["best_high"]}%, new kinds {p["new"]:.1f}%, chapter miss {p["chapter_miss"]}, {p["papers"]} papers, from {p["first"]}, never asked {len(none)}')
    return out


if __name__ == '__main__':
    for s in sys.argv[1:]:
        build(s)
