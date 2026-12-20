#!/usr/bin/env python3
"""Crop single board questions from a paper with a text layer, without the board's question number
(for Chapter Tests and other papers that renumber their questions; MI-02 §5, LESSONS L-20, L-25).

The 2025 and 2026 Chemistry papers carry a text layer. Two layouts:
  * one language per page: a Hindi page, then the same questions on the next (English) page;
  * both languages on one page: each question printed in Hindi, then in English, under the same number.
The tool reads the words and their boxes (pdftotext -bbox-layout) and:
  1. finds the English line that starts with "<q>." in the number column (the start of the question);
  2. ends the question at the next number line in any language, a section heading, or the page footer;
     a question that runs on continues on the next page that has English text, until the next number line;
  3. crops from just right of the printed number to the right margin (the board's marks stay),
     renders at 200 dpi, trims blank rows, and stacks the pieces of a run-on question;
  4. checks the crop's own text holds the vault's opening words for the question, or stops;
  5. saves figures/<SUB>/QN-<paper_id>-Q<nn>.png and records it in instructor/ledgers/figures.csv
     with the source file's sha256.
Usage: python3 instructor/tools/crop_question.py CHE <paper_id> <q_no> <pdf>
       python3 instructor/tools/crop_question.py block CHE <name> <pdf> <page> "<first words>" "<last words>"
Nothing is retyped, so nothing can be reworded.
"""
import datetime, hashlib, os, re, subprocess, sys, tempfile
import xml.etree.ElementTree as ET

import numpy as np
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from milib import Vault, ROOT, LEDGERS, read_csv, write_csv  # noqa: E402

DPI = 200
S = DPI / 72
FIG_COLS = ['figure_id', 'file sha256', 'page', 'crop box', 'date']
NUM = re.compile(r'^(\d{1,2})\.$')


def pages_lines(pdf, first, last):
    """{page: (width, height, [lines])}; a line is (yMin, yMax, [(xMin, xMax, text)])."""
    out = {}
    r = subprocess.run(['pdftotext', '-q', '-f', str(first), '-l', str(last), '-bbox-layout', pdf, '-'],
                       capture_output=True, text=True)
    xml = re.sub(r'<!DOCTYPE[^>]*>', '', r.stdout)
    xml = re.sub(r'\sxmlns="[^"]*"', '', xml)
    root = ET.fromstring(xml)
    for i, pg in enumerate(root.iter('page')):
        words = sorted(((float(w.get('yMin')), float(w.get('yMax')), float(w.get('xMin')), float(w.get('xMax')), w.text or '')
                        for w in pg.iter('word')), key=lambda t: (t[0], t[2]))
        lines = []
        for y0, y1, x0, x1, t in words:  # words whose tops lie within 3 pt make one printed line
            if lines and abs(lines[-1][0] - y0) <= 3:
                lines[-1][2].append((x0, x1, t))
                lines[-1][1] = max(lines[-1][1], y1)
            else:
                lines.append([y0, y1, [(x0, x1, t)]])
        lines = [(a, b, sorted(ws)) for a, b, ws in lines]
        out[first + i] = (float(pg.get('width')), float(pg.get('height')), lines)
    return out


def english(ws):
    t = ''.join(w[2] for w in ws)
    letters = sum(c.isascii() and c.isalpha() for c in t)
    return letters >= 3 and sum(c.isascii() for c in t) / max(1, len(t)) > 0.85


def is_number(ln, width):
    w = ln[2][0]
    return bool(NUM.match(w[2])) and w[0] < 0.2 * width


def is_break(ln, width, height):
    t = ' '.join(w[2] for w in ln[2])
    return ('SECTION' in t.upper() or 'खण्ड' in t or 'P.T.O' in t or re.match(r'^\^?\d\d[/A-Z0-9()]*\^?\s', t + ' ')
            and ln[0] > 0.85 * height)


def footer_top(lines, height):
    """the page foot: the line with P.T.O. or the paper code (^56/2/1^), or the closing rule ____, in the lower 30%"""
    ys = [l[0] for l in lines if l[0] > 0.7 * height and re.search(r'P\.T\.O|\^\d\d|_{5,}', ' '.join(w[2] for w in l[2]))]
    return min(ys) if ys else height - 30


def has_english(lines):
    return sum(english(l[2]) for l in lines) >= 3


def locate(pdf, page, q, last=False, skip=0):
    """skip: how many earlier matches of "<q>." to pass over (a legacy-font Hindi page reads as ASCII,
    so its "<q>." line can look English: crop() tries the next match when the words do not fit, L-37)"""
    P = pages_lines(pdf, max(1, page - 2), page + 3)
    starts = []
    for p in sorted(P):
        w, h, lines = P[p]
        for i, ln in enumerate(lines):
            nxt = lines[i + 1][2] if i + 1 < len(lines) else []
            if is_number(ln, w) and int(NUM.match(ln[2][0][2]).group(1)) == q and english(ln[2][1:] or nxt or ln[2]):
                starts.append((p, ln))
                break
    if len(starts) <= skip:
        raise SystemExit(f'REFUSED: no English line "{q}." found near page {page}')
    start = starts[skip]
    p0, ln0 = start
    xnum = ln0[2][0][1]
    pieces, p = [], p0
    y0 = ln0[0]
    above = [l[1] for l in P[p0][2] if l[1] < ln0[0] - 0.5]
    top = max(above) + 1 if above else ln0[0] - 3
    top = max(top, ln0[0] - 50)
    while True:
        w, h, lines = P[p]
        ft = footer_top(lines, h)
        end = None
        for ln in lines:
            if ln[0] <= y0 + 1:
                continue
            if ln[0] >= ft:
                break
            t = ' '.join(x[2] for x in ln[2])
            if is_number(ln, w) or 'SECTION' in t.upper() or 'खण्ड' in t:
                end = ln[0]
                break
        pieces.append((p, top if not pieces else y0, end if end is not None else ft, w, h))
        if end is not None:
            break
        p += 1
        while p in P and not has_english(P[p][2]):
            p += 1
        if p not in P:
            if last:  # the paper's last question ends with its page
                break
            raise SystemExit(f'REFUSED: question {q} runs past the pages read')
        lines = P[p][2]
        body = [l for l in lines if l[0] > 0.06 * P[p][1] and english(l[2])]
        if not body or body[0][2][0][0] < xnum - 1 or is_number(body[0], P[p][0]):
            break
        y0 = body[0][0] - 1
    p, y0, y1, w, h = pieces[-1]
    if end is None:
        lines = [l for l in P[p][2] if y0 - 1 <= l[0] < y1 and '_' * 5 not in ''.join(x[2] for x in l[2])]
        if lines:
            pieces[-1] = (p, y0, min(y1, max(l[1] for l in lines) + 6), w, h)
    return pieces, xnum


def render(pdf, page, tmp):
    base = os.path.join(tmp, f'p{page}')
    subprocess.run(['pdftoppm', '-f', str(page), '-l', str(page), '-r', str(DPI), '-gray', '-png', pdf, base], check=True)
    fn = [f for f in os.listdir(tmp) if f.startswith(f'p{page}')][0]
    im = Image.open(os.path.join(tmp, fn)).convert('L')
    os.remove(os.path.join(tmp, fn))
    return im


def trim(a):
    ink = (a < 160).any(axis=1)
    rows = np.where(ink)[0]
    return a[max(0, rows[0] - 6): rows[-1] + 8] if len(rows) else a


def crop(sub, paper_id, q, pdf, save=True):
    v = Vault(sub)
    rows = [r for r in v.I if r['paper_id'] == paper_id and r['q_no'] == str(q)]
    if not rows:
        raise SystemExit(f'REFUSED: {paper_id} Q{q} is not in the vault')
    files = {r['file_id']: r for r in __import__('milib').load_table(sub, 'l1/FILES.csv')}
    sha = hashlib.sha256(open(pdf, 'rb').read()).hexdigest()
    if files.get(rows[0]['file_id'], {}).get('sha256') != sha:
        raise SystemExit(f'REFUSED: {pdf} is not the vault\'s source file {rows[0]["file_id"]} for {paper_id}')
    page = int(rows[0]['source_page'])
    last = q == max(int(r['q_no']) for r in v.I if r['paper_id'] == paper_id)
    def words(s):
        return re.findall(r'[A-Za-z]{3,}', re.sub(r'\[[^\]]*\]|\(sic\)', ' ', s))
    want = sorted({x for r in rows for x in words(r['stem']) if len(x) >= 4})
    for skip in range(4):
        try:
            pieces, xnum = locate(pdf, page, q, last, skip)
        except SystemExit:
            if skip == 0:
                raise
            break
        # the crop's own text must hold the vault's opening words
        txt = ''
        for p, y0, y1, w, h in pieces:
            txt += subprocess.run(['pdftotext', '-q', '-f', str(p), '-l', str(p), '-x', str(int(xnum + 2)), '-y', str(int(y0)),
                                   '-W', str(int(w - xnum - 2)), '-H', str(int(y1 - y0)), pdf, '-'],
                                  capture_output=True, text=True).stdout
        got = set(words(txt))
        share = sum(x in got for x in want) / len(want) if want else 1.0
        if share >= 0.8:
            break
    if share < 0.8:  # the vault may add a lead-in the board did not print; nearly all its words must be there
        raise SystemExit(f'REFUSED: crop of {paper_id} Q{q} holds only {share:.0%} of the vault words '
                         f'(missing {[x for x in want if x not in got][:8]})')
    want = f'{share:.0%} of {len(want)} vault words'
    with tempfile.TemporaryDirectory() as tmp:
        parts = []
        for p, y0, y1, w, h in pieces:
            im = render(pdf, p, tmp)
            box = (int((xnum + 3) * S), int((y0 - (0 if p == pieces[0][0] else 3)) * S), int((w - 22) * S), int((y1 - 2) * S))
            parts.append((p, box, trim(np.array(im.crop(box)))))
    W = max(a.shape[1] for _, _, a in parts)
    out = np.full((sum(a.shape[0] for _, _, a in parts), W), 255, dtype=np.uint8)
    y = 0
    for _, _, a in parts:
        out[y:y + a.shape[0], :a.shape[1]] = a
        y += a.shape[0]
    name = f'QN-{paper_id}-Q{q:02d}'
    if save:
        d = os.path.join(ROOT, 'figures', sub)
        os.makedirs(d, exist_ok=True)
        Image.fromarray(out).save(os.path.join(d, name + '.png'))
        sha = hashlib.sha256(open(pdf, 'rb').read()).hexdigest()
        led = os.path.join(LEDGERS, 'figures.csv')
        have = [r for r in read_csv(led) if r['figure_id'] != name]
        have.append({'figure_id': name, 'file sha256': sha, 'page': ','.join(str(p) for p, _, _ in parts),
                     'crop box': ' + '.join(f'p{p}:{b}' for p, b, _ in parts), 'date': datetime.date.today().isoformat()})
        write_csv(led, FIG_COLS, have)
    print(f'CROPPED {name}: pages {[p for p, _, _ in parts]}, {out.shape[1]}x{out.shape[0]} px; words checked {want}')
    return name


def block(sub, name, pdf, page, first, last, save=True):
    """A printed block that belongs to no single question (the assertion-reason codes), cropped from the line
    holding <first> to the line holding <last>, both English, on one page of a vault source file."""
    files = __import__('milib').load_table(sub, 'l1/FILES.csv')
    sha = hashlib.sha256(open(pdf, 'rb').read()).hexdigest()
    if not any(f['sha256'] == sha for f in files):
        raise SystemExit(f'REFUSED: {pdf} is not a vault source file')
    w, h, lines = pages_lines(pdf, page, page)[page]
    text = [' '.join(x[2] for x in l[2]) for l in lines]
    i = next(k for k, t in enumerate(text) if first in t)
    j = next(k for k, t in enumerate(text) if k >= i and last in t)
    x0 = min(x[0] for l in lines[i:j + 1] for x in l[2])
    with tempfile.TemporaryDirectory() as tmp:
        im = render(pdf, page, tmp)
        box = (int((x0 - 3) * S), int((lines[i][0] - 3) * S), int((w - 22) * S), int((lines[j][1] + 3) * S))
        out = trim(np.array(im.crop(box)))
    if save:
        Image.fromarray(out).save(os.path.join(ROOT, 'figures', sub, name + '.png'))
        led = os.path.join(LEDGERS, 'figures.csv')
        have = [r for r in read_csv(led) if r['figure_id'] != name]
        have.append({'figure_id': name, 'file sha256': sha, 'page': str(page), 'crop box': f'p{page}:{box}',
                     'date': datetime.date.today().isoformat()})
        write_csv(led, FIG_COLS, have)
    print(f'CROPPED {name}: page {page}, lines {i}-{j}: {text[i][:50]!r} .. {text[j][:50]!r}')
    return name


if __name__ == '__main__':
    if sys.argv[1] == 'block':
        block(sys.argv[2], sys.argv[3], sys.argv[4], int(sys.argv[5]), sys.argv[6], sys.argv[7])
        sys.exit(0)
    crop(sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4], save='--check' not in sys.argv)
