#!/usr/bin/env python3
"""priority_base.py - the first edition of priority.py, kept for the PE list (priority_pe.py), which was built and looked at with it; its proof numbers stand in proof-pe.json.
priority.py - the 2027 priority list (MI-00 D17, her order 37a part 2): "Kashvi · Physics 2027 · What to learn first".
Page 1 the proof (three charts), then every topic by rank, then the same topics in NCERT order. Every number comes from
forecast.py's own functions, instructor/index/<subject>.csv and instructor/predictions/2027/<subject>-topics.csv / -kinds.csv.
usage: python3 instructor/tools/priority.py physics chemistry maths"""
import collections, csv, json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..', '..')); sys.path.insert(0, HERE)
_av, sys.argv = sys.argv, ['forecast.py']                # forecast.py reads its options at import
import forecast as fc                                    # noqa: E402
sys.argv = _av
import sheet                                             # noqa: E402
from sheet import esc                                    # noqa: E402
fc.IDX = os.path.join(ROOT, 'instructor', 'index'); PRED = os.path.join(ROOT, 'instructor', 'predictions', '2027')
NAME = dict(physics='Physics', chemistry='Chemistry', maths='Maths'); CODE = dict(physics='Physics (042)', chemistry='Chemistry (043)', maths='Mathematics (041)')
LINE = 'This is where to start, not what to leave out.'
TOLD = ((10, 14), (30, 36), (49, 49), (70, 66), (91, 81))   # her order 37a, 2a: chance told and what came, nine tests
BLUE, ORANGE, AQUA, GREY, INK, SOFT, GRID = '#257de0', '#f47230', '#00b894', '#8a8a8a', '#191919', '#555555', '#e3e3e3'
half = lambda x: ('½' if x == .5 else f'{int(x)}½' if x % 1 == .5 else f'{x:g}')
rd = lambda p: list(csv.DictReader(open(p, encoding='utf-8')))


def proof(s, Y=2026):
    """the numbers of the three charts for year Y, told only from the years before it"""
    P, T, K = fc.load(s); ct = {t: v[0] for t, v in T.items()}; sc, ch, n = fc.tell(s, P, ct, Y, 1)
    M, F = fc.table(s, P, 1); true = {c: M[('MAIN', Y)].get(c, 0) for c in sc}; names = sorted(sc); rng = np.random.default_rng(1)
    A, B = (lambda c: (int((c < .6).sum()) + 1, int((c < .85).sum()) + 1))(np.cumsum([sc[c] for c in fc.order(sc)]) / fc.TOT[s])
    rnd = [{c: rng.random() for c in names} for _ in range(20)]
    steps = sorted({*range(5, len(names), 5), len(names)})
    line = {'list': [], 'random': [], 'perfect': []}
    for N in steps:
        line['list'].append(100 * fc.test(s, P, sc, Y, 1, N)); line['perfect'].append(100 * fc.test(s, P, true, Y, 1, N))
        line['random'].append(100 * fc.mean([fc.test(s, P, r, Y, 1, N) for r in rnd]))
    C = fc.table(s, P, 3)[0]; chap = sorted(set(ct.values())); cname = {v[0]: v[1] for v in T.values()}
    told = {c: fc.mean([C[('MAIN', y)].get(c, 0) for y in range(2023, Y)]) for c in chap}; came = {c: C[('MAIN', Y)].get(c, 0) for c in chap}
    old = {v[2] for p in P.values() if p['year'] < Y or p['kind'] == 'SQP' for q in p['q'].values() for v in q['parts']}
    new = 100 * fc.mean([1 - fc.held(s, p, old, 2) / fc.TOT[s] for p in P.values() if p['kind'] == 'MAIN' and p['year'] == Y])
    ph = json.load(open(os.path.join(PRED, 'proof-pe.json')))[s][str(Y)]
    return dict(steps=steps, line=line, told=told, came=came, cname=cname, new=new, papers=sum(p['kind'] == 'MAIN' and p['year'] == Y for p in P.values()), A=A, B=B, **ph)


def text(x, y, t, size=7.6, fill=INK, anchor='start', weight='400'):
    return f'<text x="{x:.1f}" y="{y:.1f}" font-family="Inter" font-size="{size}" fill="{fill}" text-anchor="{anchor}" font-weight="{weight}">{esc(t)}</text>'


def chart_held(p, w=330, h=236):
    """share of the 2026 papers held after the first N topics: this list, topics at random, a perfect list"""
    L, R, T, Bm = 26, 62, 10, 26; X = lambda n: L + (w - L - R) * n / p['topics']; Y = lambda v: T + (h - T - Bm) * (1 - v / 100); o = []
    for v in (0, 25, 50, 75, 100):
        o.append(f'<line x1="{L}" x2="{w - R}" y1="{Y(v):.1f}" y2="{Y(v):.1f}" stroke="{GRID if v else SOFT}" stroke-width=".8"/>' + text(L - 4, Y(v) + 2.6, f'{v}%', 7, SOFT, 'end'))
    step = 20 if p['topics'] > 60 else 10
    for n in range(0, p['topics'] + 1, step):
        o.append(text(X(n), h - Bm + 11, n, 7, SOFT, 'middle'))
    o.append(text((L + w - R) / 2, h - 3, 'topics learnt', 7.4, SOFT, 'middle'))
    for k, col, wd in (('random', GREY, 1.8), ('perfect', AQUA, 1.8), ('list', BLUE, 2.4)):
        pts = [(0, 0)] + list(zip(p['steps'], p['line'][k])); o.append('<polyline fill="none" stroke-linejoin="round" stroke-linecap="round" stroke="%s" stroke-width="%s" points="%s"/>' % (col, wd, ' '.join(f'{X(a):.1f},{Y(b):.1f}' for a, b in pts)))
    A = p['A']; at = lambda k: float(np.interp(A, [0] + p['steps'], [0] + p['line'][k]))
    o.append(f'<line x1="{X(A):.1f}" x2="{X(A):.1f}" y1="{Y(0):.1f}" y2="{Y(100):.1f}" stroke="{SOFT}" stroke-width="1" stroke-dasharray="4 3"/>')
    for k, col, val in (('random', GREY, p['random_high']), ('list', BLUE, p['high_held']), ('perfect', AQUA, p['best_high'])):
        o.append(f'<circle cx="{X(A):.1f}" cy="{Y(at(k)):.1f}" r="3.6" fill="{col}" stroke="#fff" stroke-width="1.6"/>')
    o.append(text(X(A) + 6, Y(at('list')) + 9, f"{p['high_held']}%", 8.4, INK, weight='600'))
    o.append(text(X(A) + 6, Y(at('random')) + 9, f"{p['random_high']}%", 7.6, SOFT)); o.append(text(X(A) - 5, Y(at('perfect')) - 4, f"{p['best_high']}%", 7.6, SOFT, 'end'))
    o.append(text(X(A), T - 2.5, f'the {A} HIGH topics', 7, SOFT, 'middle'))
    ly = T + 30
    for k, col, t in (('list', BLUE, 'this list'), ('perfect', AQUA, 'a perfect list'), ('random', GREY, 'at random')):
        o.append(f'<line x1="{w - R + 4}" x2="{w - R + 13}" y1="{ly:.1f}" y2="{ly:.1f}" stroke="{col}" stroke-width="2.4"/>' + text(w - R + 16, ly + 2.6, t, 7, INK)); ly += 12
    return f'<svg viewBox="0 0 {w} {h}" width="100%">{"".join(o)}</svg>'


def bars(rows, w, label_w, row_h=17.5, top=16, vmax=None, unit=''):
    """pairs of horizontal bars, told and came, the value at each tip"""
    vmax = vmax or max(max(a, b) for _, a, b in rows); X = lambda v: (w - label_w - 24) * v / vmax; o = []; h = top + row_h * len(rows) + 2
    for i, (t, c) in enumerate((('told', BLUE), ('came', ORANGE))):
        o.append(f'<rect x="{label_w + 44 * i}" y="2" width="8" height="8" rx="2" fill="{c}"/>' + text(label_w + 44 * i + 11, 9, t, 7.4))
    for i, (n, a, b) in enumerate(rows):
        y = top + i * row_h; o.append(text(label_w - 5, y + 9.4, n, 7.2, INK, 'end'))
        for j, (v, c) in enumerate(((a, BLUE), (b, ORANGE))):
            yy = y + j * 7; ww = max(X(v), .8); r = min(2, ww / 2)
            o.append(f'<path d="M{label_w},{yy} h{ww - r:.1f} q{r},0 {r},{r} v{6 - 2 * r} q0,{r} -{r},{r} h-{ww - r:.1f} z" fill="{c}"/>' + text(label_w + ww + 3, yy + 5.5, f'{v:.1f}{unit}' if unit == '' else f'{v:g}{unit}', 6.4, SOFT))
    o.append(f'<line x1="{label_w}" x2="{label_w}" y1="{top - 1}" y2="{h - 3}" stroke="{SOFT}" stroke-width=".8"/>')
    return f'<svg viewBox="0 0 {w} {h}" width="100%">{"".join(o)}</svg>'


SHORT = {'Semiconductor Electronics: Materials, Devices and Simple Circuits': 'Semiconductors', 'Electrostatic Potential and Capacitance': 'Potential and Capacitance', 'Dual Nature of Radiation and Matter': 'Dual Nature',
         'Moving Charges and Magnetism': 'Moving Charges', 'Ray Optics and Optical Instruments': 'Ray Optics', 'Electric Charges and Fields': 'Charges and Fields', 'Aldehydes, Ketones and Carboxylic Acids': 'Aldehydes, Ketones, Acids',
         'Continuity and Differentiability': 'Continuity, Differentiability', 'Inverse Trigonometric Functions': 'Inverse Trigonometry', 'Applications of Derivatives': 'Uses of Derivatives', 'Application of Derivatives': 'Uses of Derivatives', 'Application of the Integrals': 'Uses of Integrals',
         'Application of Integrals': 'Uses of Integrals', 'Three-dimensional Geometry': '3D Geometry', 'Three Dimensional Geometry': '3D Geometry', 'Alcohols, Phenols and Ethers': 'Alcohols, Phenols, Ethers', 'Haloalkanes and Haloarenes': 'Haloalkanes, Haloarenes'}
short = lambda n: SHORT.get(n, n)
def clean(t):
    t = t.replace(' [sub-topic, not printed]', '').replace('Propeties (sic)', 'Properties').replace(' (sic)', '')
    t = {'Simple problems': 'Simple problems from real-life situations'}.get(t, t)
    return t[:1].upper() + t[1:] if not t.startswith('p-n') else t


few = lambda v: f'{v:.1f}' if v >= .05 else 'under 0.1'     # the marks as printed in the lists


def usual(s):
    """the marks a kind usually carries: the commonest size of its own questions on regular papers (copies counted once)"""
    m = collections.defaultdict(collections.Counter); seen = set()
    for r in rd(os.path.join(fc.IDX, s + '.csv')):
        if r['deleted_syllabus'] == 'y' or r['paper_kind'] == 'SQP' and r['year'] != '2027' or (r['family'], r['year']) in seen or not float(r['marks'] or 0):
            continue
        seen.add((r['family'], r['year'])); m[r['pattern_code']][float(r['marks'])] += 1
    out = {}
    for k, c in m.items():
        top = c.most_common(); a = top[0]; b = [x for x in top[1:] if x[1] >= .6 * a[1]][:1]
        out[k] = ' or '.join(half(x) for x in sorted([a[0]] + [x[0] for x in b]))
    return out


def carry(u):
    return 'new sample paper only' if not u else f"{u} mark{'s' if u.split(' or ')[-1] not in ('½', '1') else ''}"


def build(s):
    p = proof(s); T = rd(os.path.join(PRED, s + '-topics.csv')); kinds = collections.defaultdict(list); us = usual(s); title = f'{NAME[s]} 2027 · What to learn first'
    for k in rd(os.path.join(PRED, s + '-kinds.csv')):
        kinds[k['topic_id']].append(k)
    n = collections.Counter(t['level'] for t in T); tot = {l: sum(float(t['marks_expected']) for t in T if t['level'] == l) for l in n}
    rows = [(short(p['cname'][c]), p['told'][c], p['came'][c]) for c in p['told']]; big = max(rows, key=lambda r: abs(r[1] - r[2])); low = 100 - p['high_medium_held']
    b = [f'<h1>Kashvi · {title}</h1><p class="lead">Every topic of {CODE[s]}, in the order that brings the most marks first. It counts what the board really asked from 2022 to 2026 and in the new sample paper. '
         f'It was tested by hiding the papers of 2026 and telling them only from the years before.</p>',
         '<div style="display:grid;grid-template-columns:1fr 1fr;gap:3mm 8mm;margin-top:3mm"><div>',
         f'<h3>The papers of 2026: how much the list held</h3>{chart_held(p)}<p>The first {p["A"]} topics of the list, out of {p["topics"]}, held <b>{p["high_held"]}%</b> of the marks of 2026. The same number picked at random held {p["random_high"]}%, a perfect list {p["best_high"]}%.</p>',
         f'<h3>Chance told, and how often the topic came</h3>{bars([(f"told {a}%", a, c) for a, c in TOLD], 330, 48, vmax=100, unit="%")}<p>Topics told as 70% sure came in 66 papers of 100, so the chances can be trusted. The small gaps at both ends are already corrected in this list.</p>',
         f'</div><div><h3>Every chapter in 2026: marks told and come</h3>{bars(rows, 330, 124, row_h=20 if len(rows) < 12 else 18)}<p>A chapter was missed by {p["chapter_miss"]:g} marks on average; the furthest was {esc(big[0])}, told {big[1]:.1f} and came {big[2]:.1f}.</p></div></div>',
         f'<div class="slip" style="margin-top:3mm;font-size:9.2pt"><b>What it missed.</b> {low}% of the marks of 2026 came from topics it had called LOW, and {round(p["new"])}% from kinds of question never asked before. So LOW is learnt last, never left out.</div>',
         f'<p class="small" style="margin-top:2.5mm"><span class="chip HIGH">HIGH</span> the first {n["HIGH"]} topics, {tot["HIGH"]:.0f} of the {fc.TOT[s]} marks expected &nbsp; <span class="chip MEDIUM">MEDIUM</span> the next {n["MEDIUM"]}, {tot["MEDIUM"]:.0f} marks &nbsp; '
         f'<span class="chip LOW">LOW</span> the last {n["LOW"]}, {tot["LOW"]:.0f} marks. <b>Expected marks</b> is an average over many papers: a topic told 1.7 marks may bring 0 in one paper and 3 in another. <b>Chance</b> is the chance that the topic stands on one given paper.</p>',
         '<h2 class="newpage">Every topic, the most marks first</h2>']
    head = '<thead><tr><th class="n">rank</th><th>topic, and the first kinds of question it brings</th><th>chapter</th><th class="n">marks<br>expected</th><th class="n">chance on<br>one paper</th><th class="n">years asked,<br>2023 to 2026</th><th></th><th></th></tr></thead>'
    b.append('<table class="list big">' + head)
    for t in T:
        ks = ''.join(f'<div class="kind">{esc(k["kind"])} <span class="soft">· {carry(us.get(k["pattern_code"]))}</span></div>' for k in kinds[t['topic_id']][:3])
        b.append(f'<tbody class="t"><tr><td class="n"><b>{t["rank"]}</b></td><td><b>{esc(clean(t["topic"]))}</b></td><td>{int(t["chapter"])} · {esc(short(t["chapter_name"]))}</td><td class="n"><b>{few(float(t["marks_expected"]))}</b></td>'
                 f'<td class="n">{t["chance_on_one_paper"]}</td><td class="n">{t["years_asked"]} of {t["of_years"]}</td><td><span class="chip {t["level"]}">{t["level"]}</span></td><td><span class="box"></span></td></tr>'
                 f'<tr class="k"><td></td><td colspan="7">{ks}</td></tr></tbody>')
    b.append('</table><h2 class="newpage">The same topics in NCERT order</h2>')
    by = collections.defaultdict(list)
    for t in T:
        by[t['chapter']].append(t)
    for c in sorted(by):
        ts = sorted(by[c], key=lambda t: t['topic_id']); m = sum(float(t['marks_expected']) for t in ts)
        b.append(f'<div class="chap"><h3>Chapter {int(c)} · {esc(ts[0]["chapter_name"])} <span class="soft">· {m:.1f} marks expected</span></h3><table class="list"><tbody>')
        b += [f'<tr><td>{esc(clean(t["topic"]))}</td><td class="n" style="width:15mm">{few(float(t["marks_expected"]))}</td><td class="n" style="width:13mm">{t["chance_on_one_paper"]}</td><td class="n" style="width:15mm">rank {t["rank"]}</td>'
              f'<td style="width:17mm"><span class="chip {t["level"]}">{t["level"]}</span></td><td style="width:6mm"><span class="box"></span></td></tr>' for t in ts]
        b.append('</tbody></table></div>')
    css = '<style>.kind{font-size:7.6pt;color:#333;margin-top:.35mm;padding-left:2.4mm;text-indent:-2.4mm}.kind:before{content:"– "}.soft{color:#666;font-weight:400}table.big tbody.t{break-inside:avoid}table.big tr.k td{border-top:0;padding-top:0;padding-bottom:1.5mm}table.big td{padding-bottom:.5mm}.chap h3{border-top:.4mm solid #1757ac;padding-top:1mm}h3{margin-top:2.5mm}</style>'
    out = f'instructor/predictions/2027/Kashvi · {title}.pdf'
    rep = sheet.pdf(css + ''.join(b), out, kind='list', left=f'Kashvi · {title}', right=LINE); sheet.require(rep)
    print(s, f'{len(T)} topics', dict(n), 'expected', {k: round(v, 1) for k, v in tot.items()}, f'2026: {p["A"]} HIGH held {p["high_held"]}%, random {p["random_high"]}%, best {p["best_high"]}%, new kinds {p["new"]:.1f}%, chapter miss {p["chapter_miss"]}, {p["papers"]} papers')
    return out


if __name__ == '__main__':
    for s in sys.argv[1:]:
        build(s)
