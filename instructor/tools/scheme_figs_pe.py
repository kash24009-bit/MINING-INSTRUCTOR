#!/usr/bin/env python3
"""scheme_figs_pe.py - pictures that the board prints in its PE marking schemes (stick figures, a drawn figure, a fixture), cut from the
scheme's own PDF so that the KEY shows what the marks are paid for. The band of a question runs from its number to the next number;
inside it the pictures or line drawings are taken with their captions. Every PDF is matched by sha256. Pictures go to
work/crops/PHE/scheme/<question>.png (never committed); pe_core.answer() prints them.
usage: python3 instructor/tools/scheme_figs_pe.py <folder with <sha256>.pdf files>"""
import collections, hashlib, os, re, sys
import pymupdf
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..', '..')); sys.path[:0] = [HERE, os.path.join(ROOT, 'tools')]
import vaults_pe_eng, mi  # noqa: E402,F401
OUT = os.path.join(ROOT, 'work', 'crops', 'PHE', 'scheme'); WANT = re.compile(r'figures? captioned|pictures? of a|stick figure|Figure\b|figure printed|drawing')

def band(p, q):
    """from the question's number to the next number, by the number column at the left; the whole page when the number stands elsewhere"""
    N = sorted((w[1], int(re.match(r'\d+', w[4])[0])) for w in p.get_text('words') if w[0] < 125 and re.fullmatch(r'\d{1,2}[.)]?', w[4]) and 1 <= int(re.match(r'\d+', w[4])[0]) <= 37)
    a = next((y for y, n in N if n == q), None); H = p.rect.height
    if a is None: b = next((y for y, n in N if n > q), H - 40); return 40, b
    return a - 4, next((y for y, n in N if y > a + 6 and n in (q + 1, q + 2)), H - 40)

if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True); src = sys.argv[1]; F = {r['file_id']: r for r in mi.load_table('PHE', 'l1/FILES.csv')}; I = {r['instance_id']: r for r in mi.load_table('PHE', 'l1/INSTANCES.csv')}; n = 0; seen = set(); ALL = mi.load_table('PHE', 'l1/STEP-AWARDS.csv')
    for s in ALL:
        r = I[s['instance_id']]
        if not WANT.search(s['step_text']) or r['year'] < '2023' or r['exam'] == 'SQP': continue
        u = f"{r['paper_id']}-Q{int(r['q_no']):02d}"; f = os.path.join(src, F[s['file_id']]['sha256'] + '.pdf')
        if u in seen or not os.path.exists(f): continue
        assert hashlib.sha256(open(f, 'rb').read()).hexdigest() == F[s['file_id']]['sha256']; d = pymupdf.open(f); p = d[int(re.match(r'\d+', s['source_page'])[0]) - 1]; y0, y1 = band(p, int(r['q_no'])); W = p.rect.width
        box = [pymupdf.Rect(i['bbox']) for i in p.get_image_info() if i['bbox'][1] >= y0 - 2 and i['bbox'][3] <= y1 + 6 and 12 < i['bbox'][2] - i['bbox'][0] < .8 * W]
        if not box: box = [g['rect'] for g in p.get_drawings() if g['rect'].y0 >= y0 and g['rect'].y1 <= y1 and g['rect'].width < .45 * W and g['rect'].height < .6 * (y1 - y0) and (g['rect'].width > 1.5 and g['rect'].height > 1.5 or g['type'] == 's' and max(g['rect'].width, g['rect'].height) < 120)]
        if not box: print('no picture found for one question'); continue
        if '|' in ' '.join(z['step_text'] for z in ALL if I[z['instance_id']]['paper_id'] == r['paper_id'] and I[z['instance_id']]['q_no'] == r['q_no']) and len({tuple(map(round, b)) for b in box}) == 2: box = [max(box, key=lambda b: b.y0)]   # a table picture above belongs to another part of the answer
        R = box[0]
        for b in box[1:]: R = R | b
        rows = collections.defaultdict(list)                  # names under the last row of pictures: short rows just below it, never the marks column
        for w in p.get_text('words'):
            if R.y1 - 2 < w[1] < R.y1 + 14 and w[0] < R.x1 + 4: rows[round(w[1])].append(w)
        cap = [w for L in rows.values() if len(L) <= 6 for w in L]
        for w in cap: R = R | pymupdf.Rect(w[0], w[1], min(w[2], R.x1 + 2), w[3])
        R = pymupdf.Rect(max(0, R.x0 - 2), R.y0 - 2, min(W, R.x1 + 2), R.y1 + 2); pm = p.get_pixmap(dpi=200, clip=R, colorspace=pymupdf.csGRAY); pm.save(os.path.join(OUT, u + '.png')); seen.add(u); n += 1
        print(f'question {n}: {len(box)} pieces, {R.width:.0f} x {R.height:.0f} points, {len(cap)} words around them')
