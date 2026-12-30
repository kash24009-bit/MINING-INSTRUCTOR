#!/usr/bin/env python3
"""pagebreaks.py - where the board's own print of a long question runs over a page in a paper or a mock: is a lead-in left without its first part, the word
OR left at the foot, a last part left alone above the word OR, one line left alone? By code, places only (a reader found two by eye on 30 December 2026).

    python3 -I instructor/tools/pagebreaks.py PHY|CHE|MAT        (nine papers and thirty mocks: about twenty seconds per subject)"""
import glob, os, re, sys, urllib.parse
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE)); sys.path[:0] = [HERE, os.path.join(ROOT, 'tools')]
import numpy as np, pymupdf
from PIL import Image
import mocks, papers, qrender
FIRST = re.compile(r'[\[(|{]*(?:i|l|1|I|a|A)[)\]}]'); OR = re.compile(r'\W*(?:OR|Or)\W*')


def lines(path, a0, b0, k):
    """the words of every line of print between two rows of the picture"""
    W = [w for w in qrender._words(path) if a0 <= (w[1] + w[3]) / 2 < b0]; out = []
    for w in sorted(W, key=lambda x: (x[1] + x[3]) / 2):
        y = (w[1] + w[3]) / 2
        if out and y - out[-1][0] < 2.2 / k:
            out[-1][1].append(w)
        else:
            out.append([y, [w]])
    return [' '.join(x[4] for x in sorted(l, key=lambda x: x[0])) for _, l in out]


def tall(sub, v, places):
    """(question number, its picture, millimetres per pixel, [(row from, row to)]) of every print that is pasted in pieces"""
    for p in places:
        h = papers.qhtml(v, p); h = h[0] if isinstance(h, tuple) else h
        z = {}
        for a, i, n, x, y in re.findall(r'src="(?:file://)?([^"]+?)\.(\d+)of(\d+)-(\d+)-(\d+)\.png"', h or ''):
            z.setdefault(urllib.parse.unquote(a) + '.png', set()).add((int(x), int(y)))
        for f, s in z.items():
            yield p['no'], f, 25.4 / 400 * .88, sorted(s)


def main(sub):
    v = papers.Vault(sub); M = mocks.Mocks(sub); name = {'PHY': 'Physics', 'CHE': 'Chemistry', 'MAT': 'Maths'}[sub]; seen = bad = 0
    J = [(a, papers.plan(sub, a)['places'], glob.glob(f'{ROOT}/papers/predictions-2027/Kashvi*{name}*paper {a}.pdf')[0]) for a in 'ABC'] + [(f'M{n}', M.plans[n], f'{ROOT}/papers/mocks/Mock {name} {n}.pdf') for n in M.papers]
    for who, places, pdf in J:
        d = pymupdf.open(pdf); I = [(pg.number + 1, (i['bbox'][3] - i['bbox'][1]) * 25.4 / 72) for pg in d for i in sorted(pg.get_image_info(), key=lambda i: i['bbox'][1])]
        for no, f, k, P in tall(sub, v, places):
            H = [(b - a) * k for a, b in P]; at = next((j for j in range(len(I) - len(H) + 1) for c in [sum(I[j + t][1] for t in range(len(H))) / sum(H)] if .8 < c < 1.03 and all(abs(I[j + t][1] - c * H[t]) < .5 for t in range(len(H)))), None)       # a wide print is set a little smaller
            if at is None:
                print(f'{who} Q{no}: its {len(H)} pieces were not found one after the other in the PDF'); bad += 1; continue
            for t in range(1, len(H)):
                if I[at + t][0] == I[at + t - 1][0]:
                    continue
                seen += 1; up = lines(f, *P[t - 1], k); down = [x for q in P[t:] for x in lines(f, *q, k)]; why = []
                if not up or not down:
                    continue
                if qrender.PART.match(up[-1]) and FIRST.match(down[0]): why.append('a lead-in without its first part')
                if OR.fullmatch(up[-1]): why.append('the word OR at the foot')
                o = next((j for j, x in enumerate(down) if OR.fullmatch(x)), None)
                if o is not None and 0 < o <= 2: why.append(f'{o} line(s) alone above the word OR')
                if len(down) == 1: why.append('one line alone on the next page')
                if why: bad += 1; print(f'{who} Q{no}: page {I[at + t - 1][0]} to {I[at + t][0]}: {"; ".join(why)}')
    print(f'{sub}: {seen} page breaks inside a pasted question, {bad} to look at')


if __name__ == '__main__':
    if len(sys.argv) != 2 or sys.argv[1] not in papers.SUB:
        sys.exit(__doc__)
    main(sys.argv[1])
