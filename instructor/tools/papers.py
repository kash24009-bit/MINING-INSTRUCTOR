#!/usr/bin/env python3
"""papers.py - the prediction papers of 2027 with their KEYs (MI-00 D17 part 4), from the draws of predict.py (work/predict/<SUB>-<A|B|C>.json).

    python3 -I instructor/tools/papers.py PHY:A PHY:B …      builds "Kashvi · Physics 2027 · Prediction paper A.pdf" and "… · KEY.pdf"
    python3 -I instructor/tools/papers.py --ledger            enters every question of the nine papers in served.csv and keeps the plans

SECRET: Kashvi sits these papers herself. This tool prints counts and PASS or FAIL, never a question, a chapter or a file name of a picture.
A question is typeset from the vault's words where it stands on its own, otherwise it is the board's own print (qrender.py, cutall.py).
The source of every question stands in the KEY only."""
import collections, csv, datetime, json, os, re, shutil, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE)); sys.path[:0] = [HERE, os.path.join(ROOT, 'tools')]
import bank, priority, qrender, sheet                      # noqa: E402
from milib import Vault, label                             # noqa: E402
esc = sheet.esc; OUT = os.path.join('papers', 'predictions-2027'); PRED = os.path.join(ROOT, 'instructor', 'predictions', '2027'); SERVED = os.path.join(ROOT, 'instructor', 'ledgers', 'served.csv')
SUB = {'PHY': ('physics', 'Physics', '042', 70), 'CHE': ('chemistry', 'Chemistry', '043', 70), 'MAT': ('maths', 'Maths', '041', 80)}
# the values the board prints on its own Physics papers of 2026
CONST = ('c = 3 x 10^8 m/s', 'h = 6.63 x 10^-34 J s', 'e = 1.6 x 10^-19 C', 'mu0 = 4 pi x 10^-7 T m A^-1', 'eps0 = 8.854 x 10^-12 C^2 N^-1 m^-2', '1/(4 pi eps0) = 9 x 10^9 N m^2 C^-2',
         'mass of electron (m_e) = 9.1 x 10^-31 kg', 'mass of neutron = 1.675 x 10^-27 kg', 'mass of proton = 1.673 x 10^-27 kg', "Avogadro's number = 6.023 x 10^23 per gram mole", 'Boltzmann constant = 1.38 x 10^-23 J K^-1')


def plan(sub, a):
    return json.load(open(os.path.join(ROOT, 'work', 'predict', f'{sub}-{a}.json'), encoding='utf-8'))


def names(sub, a):
    n = SUB[sub][1]; stem = f'Kashvi · {n} 2027 · Prediction paper {a}'
    return os.path.join(OUT, stem + '.pdf'), os.path.join(OUT, stem + ' · KEY.pdf')


def spans(ns):
    ns = sorted(ns); out = []
    for n in ns:
        if out and n == out[-1][1] + 1:
            out[-1][1] = n
        else:
            out.append([n, n])
    return ', '.join(str(a) if a == b else f'{a} and {b}' if b == a + 1 else f'{a} to {b}' for a, b in out)


CSS = qrender.CSS + """<style>
.ins{font-family:Inter,sans-serif;font-size:8.9pt;line-height:1.5;margin:0 0 4mm;padding:0 0 0 5.5mm} .ins li{margin:0 0 .8mm;padding-left:1mm}
.dir{font-size:9.6pt;margin:1mm 0 4mm;break-inside:avoid;break-after:avoid} .dir .codes div{padding-left:7.5mm;text-indent:-7.5mm;margin:.3mm 0}
.side{position:relative;padding-left:9mm} .side p:first-of-type:not(:last-of-type){break-after:avoid} .side b.l{display:inline-block;width:9mm;margin-left:-9mm;text-indent:0;font-weight:normal} .or{margin:1.4mm 0;font-size:10pt}
.kq{margin:0 0 4.4mm} .kt{font-family:Inter,sans-serif;font-size:8.8pt;font-weight:600;margin:0 0 .6mm;break-after:avoid;break-inside:avoid} .kt span{font-weight:400;color:#555} .kt .chip{font-weight:600;margin-left:1mm} .kt .chip.HIGH{color:#fff} .kt .chip.MEDIUM{color:#0e3d7e}
.kq p{break-after:avoid;break-inside:avoid} .sd{font-weight:bold;margin:1.4mm 0 .3mm;break-after:avoid} .kq .or{font-size:8.8pt;margin:1mm 0;break-after:avoid} .ans{font-size:9.9pt} table.list td.w{width:22mm;border-left:.18mm solid #d9d9d9}
.yours{margin-top:9mm} .yours h1{break-after:avoid} .yours tr{break-inside:avoid} .yours tbody tr:nth-child(-n+5){break-after:avoid} .end{text-align:center;font-weight:bold;font-size:10pt;margin:3mm 0 0} .slipped{font-size:8.6pt;color:#666;margin:.8mm 0 0}
</style>"""
TIGHT = '<style>.q{margin-bottom:3.3mm} .sec{margin:4.2mm 0 2.2mm} .q p{margin-bottom:1.1mm} .kq{margin-bottom:3mm} .step{padding:.45mm 0} table.list td{padding-top:.5mm;padding-bottom:.5mm}</style>'


def named(sides):
    """the names the board gives the two sides, "ab" of "(a) … OR (b) …" or "AB" of "(A) … OR (B) …"; nothing where only the word OR stands between them"""
    x = ''.join(qrender.sidelabel(sides[k]) for k in 'AB')
    return x if len(x) == 2 else ''


def choice(sides, html):
    """the two sides of a choice, as the board names them"""
    lab = named(sides)
    first = lambda x, h: re.sub(r'^(\s*<(?:p|div)[^>]*>)', rf'\1<b class="l">({x})</b>', h, count=1) if re.match(r'\s*<(?:p|div)', h) else f'<b class="l">({x})</b>{h}'
    return '<div class="or">OR</div>'.join(f'<div class="side">{first(x, html[k])}</div>' if lab else f'<div>{html[k]}</div>' for x, k in zip(lab or 'ab', 'AB'))


def qhtml(v, q):
    """(HTML of the question, typeset or picture)"""
    sides = {k: [v.by[u] for u in us] for k, us in q['sides'].items()}
    H = {k: None if q['crop'] else qrender.question(v, r, k) for k, r in sides.items()}
    if any(h is None for h in H.values()) or set(H) not in ({''}, {'A', 'B'}):
        return qrender.crop(v.sub, f"QN-{q['paper_id']}-Q{int(q['q_no']):02d}"), 'picture'
    return (H[''] if '' in H else choice(sides, H)), 'typeset'


def front(sub, title, P):
    s, name, code, total = SUB[sub]; n = len(P); sec = collections.OrderedDict()
    for p in P:
        sec.setdefault(p['section'], []).append(p)
    ar = [p['no'] for p in P if p['type'] == 'AR']; ch = [p['no'] for p in P if p['choice'] or p['inside']]
    L = [f'Read the paper for 15 minutes first, then write for 3 hours. There are {n} questions in five sections, A to E. All are compulsory.']
    kind = {1: 'multiple choice', 2: 'very short answers', 3: 'short answers', 4: 'case-based', 5: 'long answers'}
    L.append('. '.join(f'Section {k}: questions {spans([p["no"] for p in x if p["type"] != "AR"])}, {kind[x[0]["marks"]]}' + (f', and {spans(ar)}, assertion and reason' if k == 'A' else '') + f', {x[0]["marks"]} mark{"s" if x[0]["marks"] > 1 else ""} each' for k, x in sec.items()) + '.')
    L.append(f'There is no choice between questions. Inside questions {spans(ch)} stands a choice: answer one side of it only.')
    L.append('Calculators are not allowed.' + (' Log tables are not allowed.' if False else ''))
    if sub == 'PHY':
        L.append('You may use these values where you need them: ' + '; '.join(qrender.tx(sub, c) for c in CONST) + '.')
    if sub == 'MAT':
        L.append('Take ' + qrender.tx(sub, 'pi = 22/7') + ' where a value is needed, unless the question says otherwise.')
    head = sheet.front(title, f'{name} ({code}) · Class 12 · 2027', '3 hours', str(total))
    return head + '<ol class="ins">' + ''.join(f'<li>{x if "<" in x else esc(x)}</li>' for x in L) + '</ol>'


def body(sub, title, P, v, draw=qhtml):
    out, stat, now = [front(sub, title, P)], collections.Counter(), None; first_ar = next((p['no'] for p in P if p['type'] == 'AR'), 0)
    for p in P:
        if p['section'] != now:
            now = p['section']; g = [x for x in P if x['section'] == now]; m = g[0]['marks']
            out.append(f'<div class="sec">Section {now}<small>questions {g[0]["no"]} to {g[-1]["no"]} · {m} mark{"s" if m > 1 else ""} each</small></div>')
        if p['no'] == first_ar:
            out.append(f'<div class="dir">Questions {spans([x["no"] for x in P if x["type"] == "AR"])}: {esc(bank.AR[0][0].lower() + bank.AR[0][1:])}{bank.ar_codes(sub)}</div>')
        h, how = draw(v, p); stat[how] += 1; R_ = [v.by[u] for us in p['sides'].values() for u in us]; slip = f'<p class="slipped">The slip in the {qrender.slipword(R_)} is the board’s.</p>' if qrender.misprint(R_) else ''
        out.append(f'<div class="q{" long" if "crop tall" in h else ""}"><span class="qn">{p["no"]}.</span><span class="m">{qrender.marks(p["marks"])}</span>{h}{slip}{"<p class=end>End of the paper</p>" if p is P[-1] else ""}</div>')
    return ''.join(out), stat


def segments(v, q):
    """the question's rows in their printed order as [(side, rows)]"""
    at = {r['instance_id']: i for i, r in enumerate(v.I)}; rows = sorted(((at[u], k, u) for k, us in q['sides'].items() for u in us)); out = []
    if set(q['sides']) == {'A', 'B'}:
        return [(k, [v.by[u] for u in q['sides'][k]]) for k in 'AB']
    for _, k, u in rows:
        if out and out[-1][0] == k:
            out[-1][1].append(v.by[u])
        else:
            out.append((k, [v.by[u]]))
    return out


def awarded(v, rows):
    return sum(float(s['marks']) for r in rows for s in v.scheme(r)[0] if re.fullmatch(r'[\d.]+', s['marks']))


def keybody(sub, title, P, v, T, pics):
    s, name, code, total = SUB[sub]; faults = []
    out = [f'<h1>KEY · {title}</h1><p class="sans" style="font-size:9.4pt;line-height:1.5">For Kashvi, to be opened only when the paper is written. The board’s marking scheme stands here line by line, with its marks on the right: '
           'mark your paper line by line and fill in the table at the end. Where the board has published no scheme for a question, that is said there, and a line with * is worked out. '
           'The grey words beside an answer letter repeat that option; small grey notes in brackets tell where the board’s own print has a slip or was rounded.</p>']
    tab, chap = [], collections.OrderedDict(); level = collections.Counter()
    for p in P:
        tops = sorted(p['topics'].items(), key=lambda x: -float(x[1] if not isinstance(x[1], dict) else 1)) if isinstance(p['topics'], dict) else [(t, 1) for t in p['topics']]
        tn = [priority.tname(s, T[t]['topic']) for t, _ in tops if t in T][:3]; ch = int(p['chapter']); level[p['level']] += p['marks']
        src = p['label'] + (' · ' + p['note'] if p.get('note') else ''); seg = segments(v, p); html = []
        plain = sum(awarded(v, r) for k, r in seg if k == ''); both = {k: sum(awarded(v, r) for x, r in seg if x == k) for k in 'AB' if k in p['sides']}
        some = v.any_k([v.by[u] for us in p['sides'].values() for u in us])            # "attempt any five of the following"
        for t in ([plain + x for x in both.values()] or [plain]):
            if abs(t - p['marks']) > 1e-6 and not (some and t > p['marks']):
                faults.append((p['no'], t, p['marks']))
        rows_ = [v.by[u] for us in p['sides'].values() for u in us]; said = set(); html.append(qrender.unprinted(v, rows_, said) + qrender.slipnote(sub, rows_))
        if some and any(t > p['marks'] + 1e-6 for t in ([plain + x for x in both.values()] or [plain])):
            html.append(f'<p class="small sans">The board asked for only some of these parts: they count up to {qrender.marks(p["marks"])} marks together.</p>')
        for i, (k, rows) in enumerate(seg):
            if k == 'B' and i and seg[i - 1][0] == 'A':
                html.append('<div class="or">OR</div>')
            if set(p['sides']) == {'A', 'B'}:
                lab = named({x: [v.by[u] for u in us] for x, us in p['sides'].items()}); html.append('<div class="sd">' + (f'({lab["AB".index(k)]})' if lab else ('The first side', 'The other side')["AB".index(k)]) + '</div>')
            html.append(qrender.key(v, rows, pics, parts=len(rows_), said=said))
        m = qrender.marks(p['marks']); words = re.findall(r'(?:<tex.*?</tex>|[^ ])+', '; '.join(tn) or '–', re.S)
        out.append(f'<div class="kq ans"><div class="kt">{p["no"]} <span>· {m} mark{"" if m == "1" else "s"} · {esc(src)} · Chapter {ch}: {" ".join(words[:-1])} <span style="white-space:nowrap">{words[-1]} <span class="chip {p["level"]}">{p["level"]}</span></span></span></div>{"".join(html)}</div>')
        tab.append(f'<tr><td class="n">{p["no"]}</td><td class="n">{ch}</td><td>{"; ".join(tn)}</td><td><span class="chip {p["level"]}">{p["level"]}</span></td><td class="n">{m}</td><td class="w"></td></tr>')
        for c, x in p['chapters'].items():
            chap[int(c)] = chap.get(int(c), 0) + float(x)
    N = {int(t['chapter']): priority.chapter(t['chapter_name']) for t in T.values()}
    out.append('<div class="yours"><h1>Your marks</h1><table class="list"><thead><tr><th class="n">question</th><th class="n">chapter</th><th>topic</th><th>level</th><th class="n">marks</th><th>yours</th></tr></thead><tbody>' + ''.join(tab)
               + f'<tr><td></td><td></td><td><b>Together</b></td><td></td><td class="n"><b>{total}</b></td><td class="w"></td></tr></tbody></table></div><div class="keep"><h2>By chapter</h2><p class="small sans">A question over two chapters is shared between them.</p>'
               '<table class="list"><thead><tr><th class="n">chapter</th><th>name</th><th class="n">marks here</th><th>yours</th></tr></thead><tbody>'
               + ''.join(f'<tr><td class="n">{c}</td><td>{esc(N.get(c, ""))}</td><td class="n">{x:g}</td><td class="w"></td></tr>' for c, x in sorted(chap.items())) + '</tbody></table>'
               + f'<p class="small sans" style="margin-top:3mm">Topics the forecast calls HIGH carry {level["HIGH"]} of the {total} marks here, MEDIUM {level["MEDIUM"]}, LOW {level["LOW"]}.</p></div>')
    return ''.join(out), faults


def build(todo):
    docs, info = [], []; V = {}
    for sub, a in todo:
        v = V.setdefault(sub, Vault(sub)); s, name, code, total = SUB[sub]; P = plan(sub, a)['places']; pics = bank.pictures(sub)
        T = {r['topic_id']: r for r in csv.DictReader(open(os.path.join(PRED, f'{s}-topics.csv'), encoding='utf-8'))}
        q, stat = body(sub, f'Prediction paper {name} {a} · probabilities, not promises', P, v); k, faults = keybody(sub, f'Prediction paper {name} {a}', P, v, T, pics); po, ko = names(sub, a)
        docs.append(dict(body=CSS + q, out=po, kind='paper', cls='schola', left=f'Prediction paper {name} {a}', right='', title=f'Prediction paper {name} {a}'))
        docs.append(dict(body=CSS + k, out=ko, kind='key', cls='schola', left=f'KEY · Prediction paper {name} {a}', right='', title=f'KEY · Prediction paper {name} {a}'))
        info.append((sub, a, stat, faults, P, total))
    reps = pdfs(docs)
    for i, (sub, a, stat, faults, P, total) in enumerate(info):
        res = {'marks add up': sum(p['marks'] for p in P) == total, 'every side: scheme marks = printed marks': not faults, 'nothing cut off or broken': not sheet.faults(reps[2 * i]) and not sheet.faults(reps[2 * i + 1])}
        txt = ' '.join(text(x) for x in names(sub, a)); res['no "official", no board name'] = not re.search(r'\bofficial|\bCBSE\b|Central Board', txt, re.I)
        print(sub, a, dict(stat), 'pages', bank.count(os.path.join(ROOT, names(sub, a)[0])), '+ KEY', bank.count(os.path.join(ROOT, names(sub, a)[1])), '|', ' · '.join(('PASS ' if ok else 'FAIL ') + k for k, ok in res.items()),
              '' if not faults else f'| questions whose lines do not add up: {[f[0] for f in faults]}')
        for r in (reps[2 * i], reps[2 * i + 1]):
            f = sheet.faults(r)
            if f:
                print('     faults:', len(f), [x.split(':')[0] for x in f][:5])


def last(rel):
    """how much of the last page is used, 0 to 1 (its foot line left out)"""
    import pymupdf
    d = pymupdf.open(os.path.join(ROOT, rel)); p = d[-1]; h = p.rect.height; y = [b[3] for b in p.get_text('blocks') if b[4].strip() and b[3] < h - 40] + [i['bbox'][3] for i in p.get_image_info()]
    return max(y, default=0) / h if len(d) > 1 else 1


def pdfs(docs, least=.2):
    """the PDFs; one whose last page would hold only a few lines is set a little tighter, and kept so when that saves the page"""
    reps = sheet.pdfs(docs); again = [i for i, d in enumerate(docs) if last(d['out']) < least]
    if again:
        old = {i: bank.count(os.path.join(ROOT, docs[i]['out'])) for i in again}; new = sheet.pdfs([dict(docs[i], body=docs[i]['body'] + TIGHT) for i in again]); back = []
        for i, r in zip(again, new):
            reps[i] = r
            if bank.count(os.path.join(ROOT, docs[i]['out'])) >= old[i]:
                back.append(i)
        for i, r in zip(back, sheet.pdfs([docs[i] for i in back]) if back else []):
            reps[i] = r
    return reps


def text(rel):
    import pymupdf
    return ' '.join(p.get_text() for p in pymupdf.open(os.path.join(ROOT, rel)))


def ledger():
    L = list(csv.reader(open(SERVED, encoding='utf-8', newline=''))); have = {(r[1], r[2]) for r in L[1:]}; day = datetime.date.today().isoformat(); new = []; keep = os.path.join(PRED, 'plans'); os.makedirs(keep, exist_ok=True)
    for sub in SUB:
        v = Vault(sub)
        for a in 'ABC':
            shutil.copy(os.path.join(ROOT, 'work', 'predict', f'{sub}-{a}.json'), os.path.join(keep, f'{sub}-{a}.json')); why = f'prediction paper {SUB[sub][1]} {a}'
            for p in plan(sub, a)['places']:
                for us in p['sides'].values():
                    for u in us:
                        if (why, u) not in have:
                            new.append([day, why, u, label(v.by[u]), f"{v.marks(v.by[u]):g}", '']); have.add((why, u))
    mine = {f'prediction paper {SUB[sub][1]} {a}' for sub in SUB for a in 'ABC'}; now = {(f'prediction paper {SUB[sub][1]} {a}', u) for sub in SUB for a in 'ABC' for p in plan(sub, a)['places'] for us in p['sides'].values() for u in us}
    rest = [r for r in L[1:] if r[1] not in mine or (r[1], r[2]) in now]           # a question that left a paper (predict.py mend) leaves the ledger too
    with open(SERVED, 'w', encoding='utf-8', newline='') as f:
        csv.writer(f, lineterminator='\n').writerows([L[0]] + rest + new)
    print(len(new), 'lines entered in served.csv for the prediction papers,', len(L) - 1 - len(rest), 'taken out')


if __name__ == '__main__':
    if '--ledger' in sys.argv:
        ledger()
    else:
        build([tuple(x.split(':')) for x in sys.argv[1:]] or [(s, a) for s in SUB for a in 'ABC'])
