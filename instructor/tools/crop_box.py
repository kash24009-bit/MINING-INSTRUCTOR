#!/usr/bin/env python3
"""Crop one board question by hand-placed lines, without its number (LESSONS L-37).

For a question crop_question.py refuses because the paper's text layer lacks some printed words (2023 Physics
papers draw some lines as curves) or stops the crop before a figure: the instructor reads the page's line map
once (pdftotext -bbox-layout), names the page and the top and bottom of the question in points, and this tool
crops from just right of the printed number "<q>." to the right margin, trims blank rows and records the crop
in instructor/ledgers/figures.csv with the source file's sha256 (the file must be a vault source file).
Nothing is retyped. Each crop is looked at once before use.
Usage: python3 instructor/tools/crop_box.py <SUB> <paper_id> <q_no> <pdf> <page> <top pt> <bottom pt> [<page> <top> <bottom> ...] [x=<pt>]
(x=<pt>: the text's left edge, for a page with no text layer, placed by eye on the page image)
"""
import datetime, hashlib, os, sys
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from milib import ROOT, LEDGERS, read_csv, write_csv, load_table  # noqa: E402
from crop_question import pages_lines, render, trim, NUM, S, FIG_COLS  # noqa: E402
import tempfile


def main(sub, paper_id, q, pdf, spans, x_at=None):
    files = [f for f in load_table(sub, 'l1/FILES.csv') if f['paper_id'] == paper_id and f['kind'] in ('QP', 'SQP')]
    sha = hashlib.sha256(open(pdf, 'rb').read()).hexdigest()
    if not any(f['sha256'] == sha for f in files):
        raise SystemExit(f'REFUSED: {pdf} is not the vault source file of {paper_id}')
    p0, t0, _ = spans[0]
    w, h, lines = pages_lines(pdf, p0, p0)[p0]
    QN = __import__('re').compile(r'^Q?(\d{1,2})\.?$')   # "27." or, in the sample papers, "Q27." / "Q28"
    num = [(ln, w2) for ln in lines for w2 in ln[2][:2] if QN.match(w2[2]) and int(QN.match(w2[2]).group(1)) == q
           and w2[0] < 0.2 * w and t0 - 2 <= ln[0] <= t0 + 20]
    if num:
        xnum = num[0][1][1]
    elif x_at is not None:   # a page with no text layer: the text's left edge placed by eye on the page image (x=<pt>)
        xnum = x_at - 3
    else:
        raise SystemExit(f'REFUSED: no "{q}." line near {t0} pt on page {p0} (no text layer? give x=<pt>)')
    parts = []
    with tempfile.TemporaryDirectory() as tmp:
        for p, y0, y1 in spans:
            im = render(pdf, p, tmp)
            box = (int((xnum + 3) * S), int(y0 * S), int((w - 22) * S), int(y1 * S))
            parts.append((p, box, trim(np.array(im.crop(box)))))
    W = max(a.shape[1] for _, _, a in parts)
    out = np.full((sum(a.shape[0] for _, _, a in parts), W), 255, dtype=np.uint8)
    y = 0
    for _, _, a in parts:
        out[y:y + a.shape[0], :a.shape[1]] = a
        y += a.shape[0]
    name = f'QN-{paper_id}-Q{q:02d}'
    Image.fromarray(out).save(os.path.join(ROOT, 'figures', sub, name + '.png'))
    led = os.path.join(LEDGERS, 'figures.csv')
    have = [r for r in read_csv(led) if r['figure_id'] != name]
    have.append({'figure_id': name, 'file sha256': sha, 'page': ' '.join(str(p) for p, _, _ in parts),
                 'crop box': ' + '.join(f'p{p}:{b}' for p, b, _ in parts), 'date': datetime.date.today().isoformat()})
    write_csv(led, FIG_COLS, have)
    print(f'CROPPED {name} by hand-placed lines: pages {[p for p, _, _ in parts]}, {out.shape[1]}x{out.shape[0]} px')


if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('x=')]
    xa = [float(x[2:]) for x in sys.argv[1:] if x.startswith('x=')]
    sp = [(int(a[i]), float(a[i + 1]), float(a[i + 2])) for i in range(4, len(a), 3)]
    main(a[0], a[1], int(a[2]), a[3], sp, xa[0] if xa else None)
