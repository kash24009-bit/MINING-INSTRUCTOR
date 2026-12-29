#!/usr/bin/env python3
"""priority_pe.py - "Kashvi · PE 2027 · What to learn first" (MI-00 D17, her order 37a part 2), in the look of priority.py.
PE has one main paper a year and no kinds of question yet, so a topic shows in which sizes it has been asked instead.
Every number comes from forecast_pe.py (its functions and pe-topics.csv). usage: python3 instructor/tools/priority_pe.py"""
import collections, csv, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..', '..')); sys.path.insert(0, HERE)
_av, sys.argv = sys.argv, ['priority.py']
import priority_base as pr, forecast_pe as pe, sheet  # noqa: E402
from sheet import esc  # noqa: E402
sys.argv = _av; fc = pr.fc
P, TT = pe.load(); fc.load = lambda s: (P, TT, {}); fc.TOT['pe'] = 70
ROMAN = 'I II III IV V VI VII VIII IX X'.split(); LINE = pr.LINE
SHORT = {'01': 'Sporting Events', '02': 'Children and Women', '03': 'Yoga', '04': 'CWSN', '05': 'Nutrition', '06': 'Test and Measurement', '07': 'Physiology and Injuries', '08': 'Biomechanics', '09': 'Psychology', '10': 'Training'}
ASK = [(1, 'MCQ (1 mark)'), (2, '2 marks'), (3, '3 marks'), (4, 'case part (1 mark)'), (5, '5 marks')]

def clean(t):                                             # the mine's own remark on what the syllabus prints is no topic name
    import re
    t = re.sub(r"\s*\((asana list|test items) as the syllabus prints (it|them)\)", '', t); t = re.sub(r"\s*\(printed: .*\)$", '', t)
    if t == 'other questions of this unit': t = 'asana questions on no single disease (name the asana, its pose or type)'
    return t[:1].upper() + t[1:]

def sizes():
    """topic -> how many board questions (2023 to 2026, main and compartment) asked it in each size; case parts counted singly"""
    m = collections.defaultdict(collections.Counter)
    for p in P.values():
        if p['kind'] == 'SQP': continue
        for q in p['q'].values():
            k = pe.SEC[q['sec']][0]
            if k == 4:
                for v in q['parts']: m[v[1]][4] += 1
            else:
                for t in {v[1] for v in q['parts']}: m[t][k] += 1
    return m

def calib():
    """chance told and what came, PE's own three tests (2024, 2025, 2026): (told %, came %, cases)"""
    ct = {t: v[0] for t, v in TT.items()}; g = collections.defaultdict(list)
    for Y in (2025, 2026):
        sc, ch, n = fc.tell('pe', P, ct, Y, 1); F = fc.table('pe', P, 1)[1][('MAIN', Y)]
        for t in sc: g[n[t][0]].append((ch[t], F.get(t, 0) > 0))
    b = collections.defaultdict(list)
    for v in g.values():
        for c, y in v: b[0 if c < .1 else 1 if c < .6 else 2].append((c, y))
    return [(round(100 * fc.mean([c for c, _ in v])), round(100 * fc.mean([y for _, y in v])), len(v)) for _, v in sorted(b.items())]

def build():
    json.dump({'pe': {str(Y): pe.proof(P, TT, Y) for Y in (2024, 2025, 2026)}}, open(os.path.join(pr.PRED, 'proof-pe.json'), 'w'), indent=1)
    p = pr.proof('pe'); T = pr.rd(os.path.join(pr.PRED, 'pe-topics.csv')); sc = fc.tell('pe', P, {t: v[0] for t, v in TT.items()}, 2027, 1)[0]
    for t in T: t['marks_expected'] = repr(sc[t['topic_id']])          # rounded once, when it is printed
    m = sizes(); title = 'PE 2027 · What to learn first'
    n = collections.Counter(t['level'] for t in T); tot = {l: sum(float(t['marks_expected']) for t in T if t['level'] == l) for l in n}; cal = calib()
    rows = [(f'{ROMAN[int(c) - 1]} {SHORT[c]}', p['told'][c], p['came'][c]) for c in p['told']]; big = max(rows, key=lambda r: abs(r[1] - r[2])); low = 100 - p['high_medium_held']
    b = [f'<h1>Kashvi · {title}</h1><p class="lead">Every topic of Physical Education (048), in the order that brings the most marks first. It counts what the board really asked from 2023 to 2026 and in the new sample paper. '
         'It was tested by hiding the paper of 2026 and telling it only from the years before.</p>',
         '<div style="display:grid;grid-template-columns:1fr 1fr;gap:3mm 8mm;margin-top:3mm"><div>',
         f'<h3>The paper of 2026: how much the list held</h3>{pr.chart_held(p)}<p>The first {p["A"]} topics of the list, out of {p["topics"]}, held <b>{p["high_held"]}%</b> of the marks of 2026. The same number picked at random held {p["random_high"]}%, a perfect list {p["best_high"]}%.</p>',
         f'<h3>Chance told, and how often the topic came</h3>{pr.bars([(f"told {a}%", a, c) for a, c, _ in cal], 330, 48, vmax=100, unit="%")}<p>From only {sum(c for _, _, c in cal)} cases (the papers of 2025 and 2026; topics never met before are not among them), so read a chance as rough.</p>',
         f'</div><div><h3>Every unit in 2026: marks told and come</h3>{pr.bars(rows, 330, 124, row_h=20)}<p>“Told” here is the average of the main papers 2023 to 2025. A unit was missed by {p["chapter_miss"]:g} marks on average; the furthest was {esc(big[0])}, told {big[1]:.1f} and came {big[2]:.1f}.</p></div></div>',
         f'<div class="slip" style="margin-top:3mm;font-size:9.2pt"><b>What it missed.</b> {low}% of the marks of 2026 came from topics it had called LOW. So LOW is learnt last, never left out.</div>',
         '<div class="slip" style="font-size:9.2pt"><b>How thin this is.</b> PE has one main paper a year, so four board papers and four compartment papers stand behind this list; Physics, Chemistry and Maths have many sets a year. '
         'Kinds of question are not sorted for PE yet, so each topic shows the sizes it was asked in.</div>',
         f'<div class="slip" style="font-size:9.2pt"><b>Why these numbers differ from the first count.</b> That count (17 of 51 topics, 59%, random 39%) read the mined table before its corrections; with them it is {p["A"]} of {p["topics"]}, {p["high_held"]}%, random {p["random_high"]}%.</div>',
         f'<p class="small" style="margin-top:2.5mm"><span class="chip HIGH">HIGH</span> the first {n["HIGH"]} topics, {tot["HIGH"]:.0f} of the 70 marks expected &nbsp; <span class="chip MEDIUM">MEDIUM</span> the next {n["MEDIUM"]}, {tot["MEDIUM"]:.0f} marks &nbsp; '
         f'<span class="chip LOW">LOW</span> the last {n["LOW"]}, {tot["LOW"]:.0f} marks. <b>Expected marks</b> is an average: a topic told 1.7 marks may bring 0 in one paper and 5 in another. “Any 5 of 6” and “any 3 of 4” questions count with 5/6 and 3/4 of their marks. <b>Chance</b> is the chance that the topic stands on the paper.</p>',
         '<h2 class="newpage">Every topic, the most marks first</h2>']
    b.append('<table class="list big"><thead><tr><th class="n">rank</th><th>topic, and the sizes it was asked in, 2023 to 2026</th><th>unit</th><th class="n">marks<br>expected</th><th class="n">chance on<br>the paper</th><th class="n">main papers<br>that asked it</th><th></th><th></th></tr></thead>')
    for t in T:
        s = m[t['topic_id']]; ks = ' · '.join(f'{lab} × {s[k]}' for k, lab in ASK if s[k]) or 'new sample paper only'
        b.append(f'<tbody class="t"><tr><td class="n"><b>{t["rank"]}</b></td><td><b>{esc(clean(t["topic"]))}</b></td><td>{ROMAN[int(t["chapter"]) - 1]} · {esc(SHORT[t["chapter"]])}</td><td class="n"><b>{pr.few(float(t["marks_expected"]))}</b></td>'
                 f'<td class="n">{t["chance_on_one_paper"]}</td><td class="n">{t["years_asked"]} of {t["of_years"]}</td><td><span class="chip {t["level"]}">{t["level"]}</span></td><td><span class="box"></span></td></tr>'
                 f'<tr class="k"><td></td><td colspan="7"><div class="kind">{ks}</div></td></tr></tbody>')
    b.append('</table><h2 class="newpage">The same topics in the order of the syllabus</h2>'); by = collections.defaultdict(list)
    for t in T: by[t['chapter']].append(t)
    for c in sorted(by):
        ts = sorted(by[c], key=lambda t: (t['topic_id'][0] == 'U', t['topic_id'])); mk = sum(float(t['marks_expected']) for t in ts)
        b.append(f'<div class="chap"><h3>Unit {ROMAN[int(c) - 1]} · {esc(ts[0]["chapter_name"])} <span class="soft">· {mk:.1f} marks expected</span></h3><table class="list"><tbody>')
        b += [f'<tr><td>{esc(clean(t["topic"]))}</td><td class="n" style="width:15mm">{pr.few(float(t["marks_expected"]))}</td><td class="n" style="width:13mm">{t["chance_on_one_paper"]}</td><td class="n" style="width:15mm">rank {t["rank"]}</td>'
              f'<td style="width:17mm"><span class="chip {t["level"]}">{t["level"]}</span></td><td style="width:6mm"><span class="box"></span></td></tr>' for t in ts]
        b.append('</tbody></table></div>')
    css = '<style>table.big td:nth-child(3){width:31mm}.kind{font-size:7.6pt;color:#333;margin-top:.35mm}.soft{color:#666;font-weight:400}table.big tbody.t{break-inside:avoid}table.big tr.k td{border-top:0;padding-top:0;padding-bottom:1.5mm}table.big td{padding-bottom:.5mm}.chap{break-inside:avoid}.chap h3{border-top:.4mm solid #1757ac;padding-top:1mm}h3{margin-top:2.5mm}</style>'
    out = f'instructor/predictions/2027/Kashvi · {title}.pdf'; rep = sheet.pdf(css + ''.join(b), out, kind='list', left=f'Kashvi · {title}', right=LINE); sheet.require(rep)
    print('PE', len(T), 'topics', dict(n), {k: round(v, 1) for k, v in tot.items()}, {k: p[k] for k in ('A', 'topics', 'high_held', 'random_high', 'best_high', 'high_medium_held', 'chapter_miss')}, 'calibration', cal)
    return out

if __name__ == '__main__':
    o = build(); print(o)
    if '--pictures' in sys.argv: print(sheet.pictures(o, sys.argv[-1], dpi=80, per=3))
