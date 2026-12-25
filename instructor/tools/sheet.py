#!/usr/bin/env python3
"""sheet.py - one look for every PDF of the 2027 prediction (lists, banks, prediction papers, mocks, KEYs). MI-00 D17, D18.

    import sheet
    body = sheet.front(title, subject, time, marks) + '<h2>…</h2>' + '<div class="q">…</div>' …
    rep  = sheet.pdf(body, 'papers/…/Name.pdf', kind='paper', left='Prediction paper Physics A', right='…')
    sheet.require(rep)                       stops when a picture is missing, a formula is broken or something is cut off
    sheet.pictures('papers/…/Name.pdf', dir) every page as a picture, to be looked at (contact sheets with per=4)

body is HTML. Words are plain text escaped with sheet.esc(); a formula is <tex>…</tex> (KaTeX, inline) or <tex d>…</tex> (on its
own line), its TeX escaped the same way. Pictures: sheet.img(path, width) keeps the board's own print, never stretched.
kinds: 'list' (priority list: Inter, tight tables), 'bank', 'paper', 'key' (TeX Gyre Termes); with cls='schola' they stand in TeX Gyre
Schola, the type of the board's own Physics, Chemistry and Maths papers, so that typeset questions and pictures of the board's print match.
Classes the stylesheet knows:
  .q (a question; never split over a page unless .long)  .qn (its number)  .m (its marks, right)  .src (source line)  .opts > div
  .or (the OR line)  .sec (section heading)  .note  .step (.t text, .mk marks)  .slip (what loses the half mark)  .star
  .chip.HIGH .chip.MEDIUM .chip.LOW  .box (a box to tick)  table.list  .small  .newpage  .keep (never split)
First use in a fresh container: the KaTeX package is fetched into work/node (not tracked)."""
import html as _h, json, os, re, subprocess, sys, tempfile
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
NODE = os.path.join(ROOT, 'work', 'node')
FONT = '/usr/share/texmf/fonts/opentype/public/tex-gyre/'
MARGIN = {'list': dict(top=15, bottom=16, left=13, right=13), 'bank': dict(top=15, bottom=16, left=16, right=16),
          'paper': dict(top=15, bottom=17, left=17, right=17), 'key': dict(top=15, bottom=16, left=16, right=16)}
INK = dict(high='#1757ac', medium='#84b9f3', low='#ffffff')
esc = lambda s: _h.escape(str(s), quote=False)

CSS = """
@font-face{font-family:Termes;src:url('file://%(f)stexgyretermes-regular.otf')}
@font-face{font-family:Termes;font-weight:bold;src:url('file://%(f)stexgyretermes-bold.otf')}
@font-face{font-family:Termes;font-style:italic;src:url('file://%(f)stexgyretermes-italic.otf')}
@font-face{font-family:Termes;font-weight:bold;font-style:italic;src:url('file://%(f)stexgyretermes-bolditalic.otf')}
@font-face{font-family:Schola;src:url('file://%(f)stexgyreschola-regular.otf')}
@font-face{font-family:Schola;font-weight:bold;src:url('file://%(f)stexgyreschola-bold.otf')}
@font-face{font-family:Schola;font-style:italic;src:url('file://%(f)stexgyreschola-italic.otf')}
@font-face{font-family:Schola;font-weight:bold;font-style:italic;src:url('file://%(f)stexgyreschola-bolditalic.otf')}
*{box-sizing:border-box} html{-webkit-print-color-adjust:exact;print-color-adjust:exact}
body{margin:0;color:#191919;background:#fff;font:11.2pt/1.42 Termes,'Noto Serif',serif;overflow-wrap:break-word}
body.schola{font:10.1pt/1.43 Schola,'Noto Serif',serif} body.schola .katex{font-family:Schola,KaTeX_Main,serif;font-size:1.06em} body.schola .katex .accent-body,body.schola .katex .mrel:has(.rlap){font-family:KaTeX_Main,serif}
body.list{font:8.9pt/1.36 Inter,'Noto Sans',sans-serif}
h1,h2,h3,.sans,.src,.front,.chip,table.list,.sec,.meta{font-family:Inter,'Noto Sans',sans-serif}
h1{font-size:19pt;line-height:1.2;margin:0 0 2mm;letter-spacing:-.01em} h2{font-size:12.5pt;margin:7mm 0 2mm;break-after:avoid}
h3{font-size:10pt;margin:4.5mm 0 1.2mm;break-after:avoid} p{margin:0 0 2.2mm} .small{font-size:8.2pt;color:#555} .lead{font-size:10pt;line-height:1.45}
.newpage{break-before:page} .keep{break-inside:avoid}
.chip{display:inline-block;font-size:6.6pt;font-weight:600;letter-spacing:.04em;padding:.4mm 1.7mm;border-radius:1.2mm;border:.25mm solid #1757ac;line-height:1.35;white-space:nowrap}
.chip.HIGH{background:#1757ac;color:#fff} .chip.MEDIUM{background:#cce3fd;color:#0e3d7e;border-color:#84b9f3} .chip.LOW{background:#fff;color:#555;border-color:#bbb}
.box{display:inline-block;width:3.7mm;height:3.7mm;border:.3mm solid #444;border-radius:.7mm;vertical-align:-.6mm}
table.list{border-collapse:collapse;width:100%%;font-size:8.3pt;line-height:1.32} table.list th{font-size:7pt;font-weight:600;color:#555;text-align:left;vertical-align:bottom;border-bottom:.35mm solid #191919;padding:0 1.4mm 1mm 0}
table.list td{border-top:.18mm solid #d9d9d9;padding:1.15mm 1.4mm 1.15mm 0;vertical-align:top} table.list tr{break-inside:avoid} thead{display:table-header-group} .n{text-align:right;font-variant-numeric:tabular-nums;white-space:nowrap}
.front{border:.35mm solid #191919;border-radius:1.6mm;padding:5mm 6mm 4.5mm;margin:0 0 5mm} .front .who{font-size:12pt;font-weight:600;margin:0 0 1mm} .front h1{font-size:17pt;margin:0 0 1.5mm}
.front .meta{display:flex;flex-wrap:wrap;gap:1.6mm 6mm;font-size:9.4pt;margin-top:2.6mm} .front .line{display:inline-block;border-bottom:.25mm solid #444;width:27mm;height:4mm}
.sec{font-weight:600;font-size:10.6pt;text-align:center;margin:6mm 0 3mm;padding:1.4mm 0;border-top:.3mm solid #191919;border-bottom:.3mm solid #191919;break-after:avoid;break-inside:avoid}
.sec small{display:block;font-weight:400;font-size:8.4pt;color:#444;margin-top:.5mm}
.q{position:relative;padding:0 13mm 0 9.5mm;margin:0 0 4.6mm;break-inside:avoid} .q.long{break-inside:auto} .q>.qn{position:absolute;left:0;top:0;font-weight:bold;min-width:8mm} .q>.m{position:absolute;right:0;top:0;font-weight:bold}
.q p{margin:0 0 1.6mm} .q img,.fig img{max-width:100%%;height:auto;display:block;margin:1mm 0} .crop{margin:0 -13mm 0 0}
.opts{display:grid;grid-template-columns:1fr 1fr;gap:.7mm 7mm;margin:.6mm 0 1mm} .opts.one{grid-template-columns:1fr} .opts.four{grid-template-columns:repeat(4,1fr)} .opts.tall{row-gap:1.8mm} .opts div{padding-left:7.5mm;text-indent:-7.5mm}
.opts .katex,.opts img{text-indent:0} .opts b{display:inline-block;width:7.5mm;text-indent:0;font-weight:normal}
.or{text-align:center;font-weight:bold;margin:2mm 0} .src{font-size:7.5pt;color:#666;line-height:1.35;margin-top:.8mm} .star{color:#1757ac;font-weight:600}
.step{display:flex;gap:5mm;padding:.7mm 0;border-top:.15mm solid #e3e3e3;break-inside:avoid} .step .t{flex:1;min-width:0} .step .mk{width:12mm;text-align:right;font-weight:bold;font-family:Inter,sans-serif;font-size:9pt}
.note{font-size:9.4pt;color:#444} .slip{font-size:9.6pt;border-left:.8mm solid #84b9f3;padding:.4mm 0 .4mm 2.6mm;margin:1.2mm 0}
.topic{border-top:.5mm solid #1757ac;padding-top:1.4mm;margin:6mm 0 2.6mm;break-inside:avoid;break-after:avoid;font-family:Inter,sans-serif} .topic b{font-size:10.6pt} .topic .meta{font-size:8pt;color:#555;margin-top:.5mm}
.katex{font-size:1.13em;text-indent:0} body.schola .katex .mathnormal{font-size:1.07em} body.list .katex{font-size:1.1em} .katex-display{margin:1.6mm 0} .up{font-family:inherit} .texbad{background:#ffd9d9}
""" % dict(f=FONT)


def img(path, width=None, cls=''):
    p = path if os.path.isabs(path) else os.path.join(ROOT, path)
    return f'<img src="file://{_h.escape(p)}"' + (f' style="width:{width}"' if width else '') + (f' class="{cls}"' if cls else '') + '>'


def front(title, subject, time, marks, extra=''):
    """the front of a paper: her name, the subject, the paper's name, time, maximum marks, a line each for date and marks"""
    return (f'<div class="front"><div class="who">Kashvi</div><h1>{esc(title)}</h1><div>{esc(subject)}</div><div class="meta"><span>Time allowed: <b>{esc(time)}</b></span>'
            f'<span>Maximum marks: <b>{esc(marks)}</b></span><span>Date: <span class="line"></span></span><span>Marks: <span class="line"></span></span></div>{extra}</div>')


def page(body, kind='bank', title='', cls=''):
    css = os.path.join(NODE, 'node_modules', 'katex', 'dist', 'katex.min.css')
    return (f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>{esc(title)}</title><link rel="stylesheet" href="file://{css}">'
            f'<style>{CSS}</style></head><body class="{kind}{' ' + cls if cls else ''}">{body}</body></html>')


def ensure():
    if not os.path.isdir(os.path.join(NODE, 'node_modules', 'katex')):
        os.makedirs(NODE, exist_ok=True)
        subprocess.run(['npm', 'install', '--no-audit', '--no-fund', '--prefix', NODE, 'katex@0.16'], check=True, capture_output=True)


def pdfs(docs):
    """docs: [dict(body, out, kind, left, right, head_left, head_right, title)]; one Chromium for all. Returns one report a PDF."""
    ensure(); tmp = tempfile.mkdtemp(prefix='sheet-'); jobs = []
    for i, d in enumerate(docs):
        out = d['out'] if os.path.isabs(d['out']) else os.path.join(ROOT, d['out']); os.makedirs(os.path.dirname(out), exist_ok=True)
        h = os.path.join(tmp, f'{i}.html'); open(h, 'w', encoding='utf-8').write(page(d['body'], d.get('kind', 'bank'), d.get('title') or os.path.basename(out)[:-4], d.get('cls', '')))
        jobs.append(dict(html=h, pdf=out, margin=MARGIN[d.get('kind', 'bank')], **{k: esc(d.get(k, '')) for k in ('left', 'right', 'head_left', 'head_right')}))
    job = os.path.join(tmp, 'job.json'); rep = os.path.join(tmp, 'report.json')
    json.dump(dict(node=NODE, report=rep, docs=jobs), open(job, 'w'))
    r = subprocess.run(['node', os.path.join(ROOT, 'instructor', 'tools', 'sheet.mjs'), job], capture_output=True, text=True)
    if r.returncode:
        raise SystemExit('sheet: ' + r.stderr[-1500:])
    reps = json.load(open(rep))
    for r, d in zip(reps, docs):
        if not d.get('draft'):                                    # draft: a first pass only for the page numbers
            slim(r['pdf'])
    return reps


def slim(path):
    """Chromium stores every black and white picture in full colour; stored as 16 greys the file is ten times lighter and looks the same"""
    import numpy as np, pymupdf
    d = pymupdf.open(path); done = 0
    for x in sorted({i[0] for p in d for i in p.get_images(full=True)}):
        m = pymupdf.Pixmap(d, x)
        if m.width * m.height < 20000 or m.n - m.alpha not in (1, 3) or (d.xref_get_key(x, 'SMask')[0] == 'xref'):
            continue
        a = np.frombuffer(m.samples, np.uint8).reshape(m.height, m.width, m.n)[:, :, :m.n - m.alpha]
        if a.shape[2] == 3 and (np.ptp(a[::3, ::3].astype(np.int16), axis=2) > 6).any():
            continue                                              # a picture in colour stays as it is
        g = np.round(a[:, :, 0] / 17).astype(np.uint8); g = np.pad(g, ((0, 0), (0, m.width % 2)))
        d.update_stream(x, (g[:, ::2] << 4 | g[:, 1::2]).tobytes(), compress=True); d.xref_set_key(x, 'ColorSpace', '/DeviceGray'); d.xref_set_key(x, 'BitsPerComponent', '4'); d.xref_set_key(x, 'DecodeParms', 'null'); done += 1
    if done:
        d.save(path + '.tmp', garbage=3, deflate=True); d.close(); os.replace(path + '.tmp', path)


def pdf(body, out, kind='bank', **k):
    return pdfs([dict(body=body, out=out, kind=kind, **k)])[0]


def faults(rep):
    return ([f'broken formula: {a} ({b})' for a, b in rep['texErrors']] + [f'missing picture: {b}' for b in rep['badImages']] +
            [f'cut off by {w[2]} px: {w[0]}.{w[1]} {w[3]}' for w in rep['wide']] + [f'higher than a page by {w[2]} mm: {w[0]}.{w[1]}' for w in rep.get('tall', [])])


def require(rep):
    f = faults(rep)
    if f:
        raise SystemExit(f"{os.path.basename(rep['pdf'])}: {len(f)} faults\n  " + '\n  '.join(f[:20]))


def pictures(path, outdir, dpi=75, per=1):
    """every page as a PNG; per > 1 puts that many pages side by side on one contact sheet"""
    import pymupdf
    from PIL import Image
    os.makedirs(outdir, exist_ok=True); path = path if os.path.isabs(path) else os.path.join(ROOT, path); d = pymupdf.open(path); ims, out = [], []
    for p in d:
        x = p.get_pixmap(dpi=dpi); ims.append(Image.frombytes('RGB', (x.width, x.height), x.samples))
    for i in range(0, len(ims), per):
        g = ims[i:i + per]; w = Image.new('RGB', (sum(a.width for a in g) + 8 * (len(g) - 1), max(a.height for a in g)), '#888'); x = 0
        for a in g:
            w.paste(a, (x, 0)); x += a.width + 8
        f = os.path.join(outdir, f"{re.sub(r'[^A-Za-z0-9]+', '-', os.path.basename(path)[:-4])}-{i + 1:03d}.png"); w.save(f); out.append(f)
    return out
