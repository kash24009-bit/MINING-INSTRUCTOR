#!/usr/bin/env python3
"""crops_pe.py - every PE (048) board question 2023-2026 cut whole from the board's own PDF, so nothing is retyped (L-19, L-20).
PE prints Hindi on even and English on odd pages with the number in its own column, so a question is the band from its number
to the next number, over page turns. Left out: the number itself, the page foot, the section headings, and the part "for visually
impaired candidates". The two scans (2023-75, 2024-75) are read with tesseract to find the lines; the picture is still the board's.
Every PDF is matched to the vault by sha256. Gate: 37 questions a paper, each on the page the vault names, words compared
with the vault's own. Pictures and crops.json go to work/crops/PHE (never committed).
usage: python3 instructor/tools/crops_pe.py <folder with <sha256>.pdf files> [paper ...]"""
import collections, io, json, os, re, subprocess, sys
import numpy as np, pymupdf
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..', '..')); sys.path.insert(0, HERE)
import vaults_pe_eng, mi  # noqa: E402,F401
OUT = os.path.join(ROOT, 'work', 'crops', 'PHE'); DPI = 260
PAPERS = ['2026-75', '2026C-757', '2025-75', '2025C-75S', '2024-75', '2024C-75S', '2023-75', '2023C-75']
VI = re.compile(r'visually\s*(impaired|challenged)\s*(candidate|student|examinee)|blind\s+candidate', re.I)
HEAD = re.compile(r'^\W*SECTION\W*[A-E]\b|^\W*\(?\s*(Attempt any|All Questions are|Internal choice)', re.I)
FOOT = re.compile(r'P\.?\s?T\.?\s?O|^\W*Page\s+\d+|^\W*75(/\S+)?\s|^\W*\d{1,2}\W*$')

HDR = {'2023-75': 100, '2024-75': 107}                      # the scans' QR code and page band: nothing above is text
HAND = {('2023-75', 31): (13, 141, 64)}                  # a number tesseract missed, placed by eye: page, centre, right edge

def words(page, cache):
    """(x0, y0, x1, y1, text) in points; a scan is read by tesseract once and cached."""
    w = [x[:5] for x in page.get_text('words')]
    if len(w) > 20: return w
    if not os.path.exists(cache):
        png = page.get_pixmap(dpi=300).tobytes('png')
        r = subprocess.run(['tesseract', '-', '-', '--psm', '4', 'tsv'], input=png, capture_output=True, check=True); open(cache, 'wb').write(r.stdout)
    out = []
    for l in open(cache, encoding='utf-8').read().splitlines()[1:]:
        c = l.split('\t')
        if len(c) == 12 and c[11].strip() and float(c[10]) > 0:
            x, y, a, b = (int(v) * 72 / 300 for v in c[6:10]); out.append((x, y, x + a, y + b, c[11]))
    return out

def lines(ws):
    L = []
    for w in sorted(ws, key=lambda w: (w[1] + w[3]) / 2):
        m = (w[1] + w[3]) / 2
        if L and m - L[-1]['m'] < 5: L[-1]['w'].append(w)
        else: L.append(dict(w=[w], m=m))
    for l in L:
        l['w'].sort(); l['t'] = ' '.join(w[4] for w in l['w']); l['x'] = l['w'][0][0]; l['y0'] = l['m'] - 7; l['y1'] = l['m'] + 7   # some PDFs give boxes twice as tall as the letters
    return L

PIX = {}
def ink(d, p):                                            # rows of the page that hold ink, in pixels at DPI
    k = (id(d), p)
    if k not in PIX:
        pm = d[p - 1].get_pixmap(dpi=DPI, colorspace=pymupdf.csGRAY); PIX[k] = np.frombuffer(pm.samples, np.uint8).reshape(pm.height, pm.stride)[:, :pm.width]
    return PIX[k]
def gap(d, p, m, reach=24):                               # the white row nearest above a line's centre: the clean place to cut
    r = (ink(d, p) < 170).any(axis=1); y = int(m * DPI / 72)
    while y > 0 and r[y] and m - y * 72 / DPI < reach: y -= 1
    return y * 72 / DPI if not r[y] else m - 8

def trim(im):
    g = im.convert('L').point(lambda v: 255 if v < 200 else 0); return g.getbbox()

def paper(pid, pdf, rows):
    d = pymupdf.open(pdf); want = collections.defaultdict(set)
    for r in rows: want[int(r['q_no'])].add(int(r['source_page']))
    eng = sorted({p for s in want.values() for p in s}); eng = list(range(eng[0], eng[-1] + 1, 2)); PG = {}   # English pages are the odd ones
    for p in eng:
        L = [l for l in lines(words(d[p - 1], os.path.join(OUT, f'{pid}-p{p}.tsv'))) if l['m'] > HDR.get(pid, 0)]; H = d[p - 1].rect.height
        PG[p] = dict(L=L, foot=min([gap(d, p, l['m']) for l in L if l['m'] > H * .78 and FOOT.search(l['t'])] or [H * .95]))
    nums = {}                                                # q -> (page, y)
    for p in eng:
        W = d[p - 1].rect.width
        for l in PG[p]['L']:
            m = re.match(r'^(\d{1,2})[.,]?$', l['w'][0][4])
            if m and l['x'] < W * .13 and int(m[1]) in want and (p in want[int(m[1])] or p + 2 in want[int(m[1])]) and l['m'] < PG[p]['foot'] and int(m[1]) not in nums:
                nums[int(m[1])] = (p, l['m'], l['w'][0][2])
    nums.update({q: v for (a, q), v in HAND.items() if a == pid})
    return d, eng, PG, nums, want

def cut(pid, d, eng, PG, nums, q):
    p0, y0, xn = nums[q]; nxt = nums.get(q + 1); last = nxt[0] if nxt else eng[-1]
    out, text, boxes, stop = [], [], [], False
    for p in [x for x in eng if p0 <= x <= last]:
        L = PG[p]['L']; W = d[p - 1].rect.width
        end = gap(d, p, nxt[1]) if nxt and p == nxt[0] else PG[p]['foot']
        body = [l for l in L if l['m'] >= (y0 - 3 if p == p0 else 0) and l['m'] < end]
        for l in body:
            if VI.search(l['t']) or HEAD.search(l['t']):
                end = gap(d, p, l['m']); stop = True; body = [b for b in body if b['m'] < end]; break
        real = [l for l in body if re.search(r'[A-Za-z]{2}|\d', l['t']) and not FOOT.search(l['t'])] if q == 37 or p > p0 else body
        if real or (p == p0 and (pid, q) in HAND):
            top = gap(d, p, y0 if p == p0 else real[0]['m'])
            if q == 37:                                   # the board's closing rule under the last question stays out
                end = [l for l in real if re.search(r'[A-Za-z]{2}', l['t'])][-1]['m']; r = (ink(d, p) < 170).any(axis=1)
                t = end + 8
                while not r[int(end * DPI / 72)] and end < t: end += .5
                while r[int(end * DPI / 72)]: end += .5
            x0 = xn + 2 if p == p0 else min([xn + 2] + [l['x'] - 3 for l in real])
            pm = d[p - 1].get_pixmap(dpi=DPI, clip=pymupdf.Rect(x0, max(0, top), W, end), colorspace=pymupdf.csGRAY)
            im = Image.open(io.BytesIO(pm.tobytes('png'))); bb = trim(im)
            if bb:                                            # the dashed rule above the page foot is no part of a question
                a = np.asarray(im.convert('L')) < 200; r = a.any(axis=1); y2 = bb[3]; y1 = y2 - 1
                while y1 > bb[1] and r[y1 - 1]: y1 -= 1
                if y2 - y1 <= 14 and np.ptp(np.where(a[y1:y2].any(axis=0))[0]) > .7 * (bb[2] - bb[0]): im = im.crop((0, 0, im.width, y1)); bb = trim(im)
                im = im.crop((0, bb[1], im.width, bb[3])); out.append((im, x0, bb)); text += [w for l in body for w in l['w'] if w[0] >= x0 - 1]
                boxes.append([p, round(x0, 1), round(top, 1), round(W, 1), round(end, 1)])
        if stop: break
    # one picture: the pages' pieces one under the other, left edges as printed
    L = min(b[0] for _, _, b in out); R = max(b[2] for _, _, b in out); sep = 24
    H = sum(i.height for i, _, _ in out) + sep * (len(out) - 1); pic = Image.new('L', (R - L + 8, H), 255); y = 0
    for i, _, _ in out: pic.paste(i.crop((L, 0, min(R + 8, i.width), i.height)), (0, y)); y += i.height + sep
    return pic, ' '.join(w[4] for w in text), boxes

nz = lambda t: re.findall(r'[a-z0-9]{2,}', re.sub(r'\([^()]*sic[^()]*\)', ' ', t.lower().replace('ﬁ', 'fi').replace('ﬂ', 'fl')))
if __name__ == '__main__':
    src = sys.argv[1]; todo = sys.argv[2:] or PAPERS; os.makedirs(OUT, exist_ok=True)
    I = mi.load_table('PHE', 'l1/INSTANCES.csv'); F = {r['paper_id']: r for r in mi.load_table('PHE', 'l1/FILES.csv') if r['kind'] == 'QP' and r['status'] != 'DUP-FILE'}
    J = os.path.join(OUT, 'crops.json'); J_ = json.load(open(J)) if os.path.exists(J) else {}
    import hashlib
    for pid in todo:
        f = os.path.join(src, F[pid]['sha256'] + '.pdf'); assert hashlib.sha256(open(f, 'rb').read()).hexdigest() == F[pid]['sha256']
        rows = [r for r in I if r['paper_id'] == pid]; d, eng, PG, nums, want = paper(pid, f, rows); miss = [q for q in range(1, 38) if q not in nums]; low = []
        for q in sorted(nums):
            pic, text, boxes = cut(pid, d, eng, PG, nums, q); name = f'{pid}-Q{q:02d}.png'; pic.quantize(16).save(os.path.join(OUT, name), dpi=(DPI, DPI), optimize=True)
            v = collections.Counter(nz(' '.join(r['stem'] + ' ' + r['options'] for r in rows if int(r['q_no']) == q and r['vi_alt'] != 'y'))); have = set(nz(text))
            sh = sum(1 for w in v if w in have) / max(1, len(v)); J_[f'{pid}-Q{q:02d}'] = dict(file=name, w=pic.width, h=pic.height, sha256=F[pid]['sha256'], boxes=boxes, words=round(sh, 2), text=text)
            if sh < .9: low.append((q, round(sh, 2)))
        print(pid, 'questions', len(nums), 'missing', miss, 'words under 90%', low)
    json.dump(J_, open(J, 'w'), indent=0)
