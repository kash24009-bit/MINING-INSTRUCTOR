#!/usr/bin/env python3
"""Crop a scanned board paper into one image per question (MI-02 §5, for mocks).

The board's bilingual papers print each page twice: Hindi on one page, English on the
next. The vault's `source_page` for a question is its English page. This tool:
  1. renders the English pages (same parity as Q1's page, from Q1's page on) at 200 dpi;
  2. finds the printed lines (rows with ink), drops the page header (QR code) and footer;
  3. a line that starts with a short, digit-high cluster of ink in the question-number column
     is a question number (the column is the commonest left edge of such clusters, since
     layouts differ); the board indents everything else (sub-parts, options, figures, OR);
  4. checks the count of question starts against the vault (one per q_no) and that each
     question starts on the page the vault names; any mismatch stops the crop;
  5. saves each question, across a page break when it runs on, as
     figures/<SUB>/QP-<paper_id>-Q<nn>.png, the section heading and its instruction
     lines cut off the end of the last question of a section;
  6. saves the English General Instructions page as figures/<SUB>/GI-<paper_id>.png;
  7. records every crop in instructor/ledgers/figures.csv.
The crops are the board's own print: nothing is retyped, so nothing can be reworded.
"""
import datetime
import hashlib
import os
import subprocess
import sys
import tempfile

import numpy as np
from PIL import Image

sys.path.insert(0, os.path.dirname(__file__))
from milib import Vault, ROOT, LEDGERS, read_csv, write_csv  # noqa: E402

DPI = 200
PT = DPI / 72          # pixels per printed point: the type is the same size on any page size
NUMCOL = [0.13]        # this paper's question-number column (fraction of width); set per paper
FIG_COLS = ['figure_id', 'file sha256', 'page', 'crop box', 'date']


def render(pdf, page, tmp):
    base = os.path.join(tmp, f'p{page}')
    subprocess.run(['pdftoppm', '-f', str(page), '-l', str(page), '-r', str(DPI), '-gray', '-png', pdf, base], check=True)
    fn = [f for f in os.listdir(tmp) if f.startswith(f'p{page}-') or f == f'p{page}.png'][0]
    im = np.array(Image.open(os.path.join(tmp, fn)).convert('L'))
    os.remove(os.path.join(tmp, fn))
    return im


def lines_of(im):
    h, w = im.shape
    ink = im < 128
    rows = ink.sum(1)
    out, y = [], 0
    while y < h:
        if rows[y] > 0:
            y0 = y
            while y < h and rows[y] > 0:
                y += 1
            cols = np.where(ink[y0:y].any(0))[0]
            out.append({'y0': y0, 'y1': y, 'x0': cols[0] / w, 'x1': cols[-1] / w})
        y += 1
    # header: the QR block at the top; footer: the page-number band at the bottom
    if out and out[0]['y0'] < 0.13 * h and out[0]['y1'] - out[0]['y0'] > 0.02 * h:
        out = out[1:]
    # pieces of a QR code printed at the top right (it can split where a row of it is blank)
    while out and out[0]['y0'] < 0.13 * h and out[0]['x0'] > 0.75:
        out = out[1:]
    if out:
        out = out[:-1]
    return [l for l in out if l['y1'] - l['y0'] >= 4]


def margin(l):
    """ink starting in the question-number column (or left of it, like a note)"""
    return l['x0'] < NUMCOL[0]


def is_start(l, h, ink):
    """a question number: a short cluster at the left margin ("7." or "13."), digit-high.
    A note's first word is wider, and "(A)" in an assertion-reason note is taller (brackets)."""
    if not margin(l) or (l['y1'] - l['y0']) < 6.7 * PT:
        return False
    w = ink.shape[1]
    cols = ink[l['y0']:l['y1']].any(0)
    x = int(l['x0'] * w)
    gap, e, last = 0, x, x
    while e < w and gap < int(3.6 * PT):
        if cols[e]:
            gap, last = 0, e
        else:
            gap += 1
        e += 1
    rows = np.where(ink[l['y0']:l['y1'], x:last + 1].any(1))[0]
    if not ((last - x) <= 17.9 * PT and (rows[-1] - rows[0]) <= 9.3 * PT):
        return False
    # and it ends in the number's full stop: the cluster's last ink columns hold only a dot at
    # the baseline (a short word at the margin, "as" or "the", ends in a letter)
    top, bot = l['y0'] + rows[0], l['y0'] + rows[-1]
    tail = ink[top:bot + 1, max(x, last - int(1.2 * PT)):last + 1]
    trows = np.where(tail.any(1))[0]
    return len(trows) > 0 and trows[0] >= 0.6 * (bot - top)


def is_heading(l):
    return l['x0'] > 0.33 and l['x1'] < 0.65


def crop_paper(sub, paper_id, pdf, section_starts=(), save=True):
    v = Vault(sub)
    rows = [r for r in v.I if r['paper_id'] == paper_id]
    qnos = []
    page_of, case_of = {}, {}
    for r in rows:
        q = int(r['q_no'])
        if q not in page_of:
            qnos.append(q)
            page_of[q] = int(r['source_page'])
        page_of[q] = min(page_of[q], int(r['source_page']))
        if r['case_id']:
            case_of[q] = r['case_id']
    qnos.sort()
    first = page_of[qnos[0]]
    npages = int(subprocess.run(['pdfinfo', pdf], capture_output=True, text=True).stdout.split('Pages:')[1].split()[0])
    sha = hashlib.sha256(open(pdf, 'rb').read()).hexdigest()
    pages = list(range(first, npages + 1, 2))
    tmp = tempfile.mkdtemp()
    ims, cand = {}, []
    NUMCOL[0] = 0.13
    for p in pages:
        im = render(pdf, p, tmp)
        ims[p] = (im, lines_of(im))
        for i, l in enumerate(ims[p][1]):
            if is_start(l, im.shape[0], im < 128):
                cand.append((p, i, l['x0']))
    # the question numbers stand in one column: the commonest left edge among the candidates
    # (layouts differ: 2025 prints them at about 11% of the width, some 2026 papers at about 5%)
    col = max(set(round(x, 2) for _, _, x in cand), key=lambda c: sum(abs(x - c) <= 0.012 for _, _, x in cand)) if cand else 0.12
    starts = [(p, i) for p, i, x in cand if abs(x - col) <= 0.012]
    NUMCOL[0] = col + 0.012
    # the crop's left and right edges: the 2025 layout (numbers at about 11%) keeps its fixed edges;
    # a layout with the numbers near the paper's edge (about 5%) widens the crop so no number is cut
    XS = (0.085, 0.94) if col >= 0.1 else (max(0.0, col - 0.017), 0.965)
    problems = []
    if len(starts) != len(qnos):
        problems.append(f'{len(starts)} question starts found, the vault has {len(qnos)} questions')
    else:
        for q, (p, _) in zip(qnos, starts):
            # the vault names the page where a question's parts are printed; a case
            # question's passage may start a page earlier
            if p != page_of[q] and not (case_of.get(q) and p == page_of[q] - 2):
                problems.append(f'Q{q} starts on page {p}, the vault says page {page_of[q]}')
    if problems:
        return {'ok': False, 'problems': problems, 'files': []}
    files, ledger = [], []
    seq = [(p, i) for p in pages for i in range(len(ims[p][1]))]
    pos = {s: k for k, s in enumerate(seq)}
    # where each question begins: its number line, or the first line of a note printed
    # just before it at the left margin (the assertion-reason note belongs to the question it introduces)
    # the first assertion-reason question carries the board's note on the codes (A) to (D); where
    # the note is printed in the text column (not at the margin), it begins after the widest gap
    # between the previous question's start and this one
    qtype = {int(r['q_no']): r['q_type'] for r in rows}
    intro = {q for q in qnos if qtype.get(q) == 'AR' and qtype.get(q - 1) != 'AR'}
    begin = []
    for n in range(len(starts)):
        a = pos[starts[n]]
        if n:
            prev = pos[starts[n - 1]]
            for k in range(prev + 1, a):
                p, i = seq[k]
                if margin(ims[p][1][i]):
                    a = k
                    break
            else:
                if qnos[n] in intro and a - prev > 2:
                    def gap(k):
                        (p1, i1), (p2, i2) = seq[k - 1], seq[k]
                        return ims[p2][1][i2]['y0'] - ims[p1][1][i1]['y1'] if p1 == p2 else 10 ** 6
                    k = max(range(prev + 2, a), key=gap)
                    if a - k >= 4:
                        a = k
        begin.append(a)
    for n, q in enumerate(qnos):
        a = begin[n]
        b = begin[n + 1] if n + 1 < len(starts) else len(seq)
        span = seq[a:b]
        if q + 1 in section_starts:
            # cut the next section's heading and its instruction lines off this question
            for k in range(len(span) - 1, 0, -1):
                p, i = span[k]
                if is_heading(ims[p][1][i]):
                    span = span[:k]
                    break
        pieces, boxes = [], []
        for p in dict.fromkeys(p for p, _ in span):
            im, ls = ims[p]
            idx = [i for pp, i in span if pp == p]
            h, w = im.shape
            # pad by 12 px, but never into the line above or below (a heading printed close under a question)
            a0, a1 = idx[0], idx[-1]
            y0 = max(0, ls[a0]['y0'] - 12, ls[a0 - 1]['y1'] + 2 if a0 > 0 else 0)
            y1 = min(h, ls[a1]['y1'] + 12, ls[a1 + 1]['y0'] - 2 if a1 + 1 < len(ls) else h)
            x0, x1 = int(XS[0] * w), int(XS[1] * w)
            pieces.append(im[y0:y1, x0:x1])
            boxes.append(f'p{p}:({x0},{y0},{x1},{y1})')
        img = np.vstack([np.vstack([pc, np.full((20, pc.shape[1]), 255, np.uint8)]) for pc in pieces])[:-20]
        name = f'QP-{paper_id}-Q{q:02d}'
        files.append((q, name, ' '.join(boxes)))
        if save:
            out = os.path.join(ROOT, 'figures', sub, name + '.png')
            os.makedirs(os.path.dirname(out), exist_ok=True)
            Image.fromarray(img).quantize(16).save(out, optimize=True)
            ledger.append({'figure_id': name, 'file sha256': sha, 'page': ' '.join(str(p) for p in dict.fromkeys(p for p, _ in span)),
                           'crop box': ' '.join(boxes), 'date': datetime.date.today().isoformat()})
    # the English General Instructions: the English page before Q1's
    gp = first - 2
    im = render(pdf, gp, tmp)
    ls = lines_of(im)
    h, w = im.shape
    y0, y1 = max(0, ls[0]['y0'] - 12), min(h, ls[-1]['y1'] + 12)
    x0, x1 = int(XS[0] * w), int(XS[1] * w)
    if save:
        name = f'GI-{paper_id}'
        Image.fromarray(im[y0:y1, x0:x1]).quantize(16).save(os.path.join(ROOT, 'figures', sub, name + '.png'), optimize=True)
        ledger.append({'figure_id': name, 'file sha256': sha, 'page': str(gp), 'crop box': f'p{gp}:({x0},{y0},{x1},{y1})',
                       'date': datetime.date.today().isoformat()})
        led = os.path.join(LEDGERS, 'figures.csv')
        have = read_csv(led) if os.path.exists(led) else []
        names = {r['figure_id'] for r in ledger}
        write_csv(led, FIG_COLS, [r for r in have if r['figure_id'] not in names] + ledger)
    return {'ok': True, 'problems': [], 'files': files}


if __name__ == '__main__':
    sub, pid, pdf = sys.argv[1], sys.argv[2], sys.argv[3]
    ss = [int(x) for x in sys.argv[4].split(',')] if len(sys.argv) > 4 else []
    res = crop_paper(sub, pid, pdf, ss, save='--check' not in sys.argv)
    print('CROP', 'PASS' if res['ok'] else 'FAIL', pid, '; '.join(res['problems']) or f"{len(res['files'])} questions")
