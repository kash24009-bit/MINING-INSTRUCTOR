#!/usr/bin/env python3
"""sidebyside.py - for the checker of the prediction papers and mocks: every question we typeset, and under it the same question as the
board printed it (cut from the board's own PDF by crops.py). One look a question instead of a search in the paper files.

    python3 instructor/tools/sidebyside.py <folder> PHY:A PHY:B ...        -> <folder>/SECRET-sidebyside-PHY.pdf, one file a subject

SECRET like the papers: the folder must lie outside the repository, nothing of it is committed, the tool prints counts only. The board's
cuts stay in work/crops/ready (not saved to git); nothing is copied to figures/."""
import collections, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE)); sys.path[:0] = [HERE, os.path.join(ROOT, 'tools')]
import crops, papers, sheet                                 # noqa: E402
from milib import Vault                                     # noqa: E402
from PIL import Image                                       # noqa: E402
CSS = papers.CSS + '<style>.pair{break-inside:avoid;border-top:.5mm solid #1757ac;padding:1.5mm 0 3mm;margin:0} .pair h4{font:600 8.5pt Inter,sans-serif;margin:0 0 1mm;color:#1757ac} .pair .b{border-left:.8mm solid #999;padding-left:3mm;margin-top:2mm} .pair .b img{display:block;max-width:100%}</style>'


def run(folder, todo):
    assert not os.path.abspath(folder).startswith(ROOT), 'the folder must lie outside the repository'
    os.makedirs(folder, exist_ok=True); by = collections.OrderedDict()
    for t in todo:
        sub, a = t.split(':'); by.setdefault(sub, []).append(a)
    for sub, L in by.items():
        v = Vault(sub); Q = []
        for a in L:
            for q in papers.plan(sub, a)['places']:
                h, how = papers.qhtml(v, q)
                if how == 'typeset': Q.append((a, q, h))
        log = crops.read_log(); name = lambda q: f"QN-{q['paper_id']}-Q{int(q['q_no']):02d}"; png = lambda q: os.path.join(crops.READY, sub, name(q) + '.png')
        need = [(sub, q['paper_id'], int(q['q_no']), '') for _, q, _ in Q if not os.path.exists(png(q)) and not (name(q) in log and log[name(q)]['ok'] == 'n')]
        if need: crops.make(need, crops.READY, 3)
        out, none = [], []
        for a, q, h in Q:
            f = png(q); f = f if os.path.exists(f) else os.path.join(crops.READY, sub, 'failed-' + name(q) + '.png'); im = None
            if os.path.exists(f): w = Image.open(f).width; im = f"<img src=\"file://{f}\" style=\"width:{min(160, w / 200 * 25.4 * .88):.1f}mm\">"
            else: none.append(f'{a}{q["no"]}')
            out.append(f'<div class="pair"><h4>Paper {a} · question {q["no"]}</h4>{h}<div class="b">{im or "no cut of the board’s print: look it up"}</div></div>')
        r = sheet.pdf(CSS + ''.join(out), os.path.join(os.path.abspath(folder), f'SECRET-sidebyside-{sub}.pdf'), kind='paper', cls='schola', left='for the checker only', right=sub); bad = sheet.faults(r)
        print(f'{sub}: {len(Q)} typeset questions beside the board’s print ({", ".join(f"{a} {sum(x[0] == a for x in Q)}" for a in L)}), without a cut: {none or "none"}; layout faults {len(bad)}')


if __name__ == '__main__': run(sys.argv[1], sys.argv[2:])
