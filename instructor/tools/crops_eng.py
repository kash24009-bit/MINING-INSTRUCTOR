#!/usr/bin/env python3
"""crops_eng.py - English Core (301): every passage, extract, writing task, short and long answer of the board's papers 2022 to 2026
cut whole from the board's own PDF (the vault keeps passages and extracts only as summaries, L-40). Units: Q1 and Q2 whole; Q3 to Q9,
Q12 and Q13 each side (A, B) for itself; Q10 and Q11 each part. The number and the side or part label are cut away, so a unit can
stand under another number. 18 papers draw their letters as shapes, without a text layer: tesseract reads those pages for their words
and places (kept in work/crops/ENG/words), the picture is still the board's own print. 2022 (Term 2) has its own numbers 1 to 6; 2023
letters its short answers (a) to (f).
Gate per unit: 85% of the vault's words must stand in the cut. Pictures and crops.json go to work/crops/ENG (never committed).
usage: python3 instructor/tools/crops_eng.py <folder with <sha256>.pdf files> [paper ...]"""
import collections, hashlib, io, json, multiprocessing, os, re, subprocess, sys
import numpy as np, pymupdf
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..', '..')); sys.path.insert(0, HERE)
import crops_pe as CP, mi  # noqa: E402
OUT = os.path.join(ROOT, 'work', 'crops', 'ENG'); DPI = CP.DPI = 230
FOOT = re.compile(r'P\.\s?T\.\s?O|P a g e|Page\s+\d+|^\W*(1/\w+/\d)'); WEAK = re.compile(r'^\W*\d{1,2}\W*$|^\W*#\W*$')
isfoot = lambda l, H: l['m'] > H * .7 and FOOT.search(l['t']) or l['m'] > H * .9 and WEAK.search(l['t']); HEAD = re.compile(r'^\W*SECTION\b|^\W*(Creative Writing Skills|Literature( Text.*)?|Reading Skills)\W*(\(?\d+ marks\)?)?\W*$', re.I)
ROM = 'i ii iii iv v vi vii'.split(); OCR = set()              # the open papers without a text layer, by id
def words(d, p):
    """(x0, y0, x1, y1, text) in points of page p (from 1); read by tesseract once where the print has no text layer"""
    if id(d) not in OCR: return [w[:5] for w in d[p - 1].get_text('words')]
    f = os.path.join(OUT, 'words', f'{hashlib.sha256(d.name.encode()).hexdigest()[:16]}-{p}.json'); os.makedirs(os.path.dirname(f), exist_ok=True)
    if os.path.exists(f): return [tuple(w) for w in json.load(open(f))]
    k = 72 / 300; pm = d[p - 1].get_pixmap(dpi=300, colorspace=pymupdf.csGRAY)
    t = subprocess.run(['tesseract', '-', '-', '--psm', '6', '--dpi', '300', 'tsv'], input=pm.tobytes('png'), capture_output=True, env=dict(os.environ, OMP_THREAD_LIMIT='1')).stdout.decode('utf-8', 'replace')
    w = []
    for r in t.split('\n')[1:]:
        c = r.split('\t')
        if len(c) == 12 and c[11].strip() and float(c[10]) >= 0: x, y, a, b = map(int, c[6:10]); w.append((x * k, y * k, (x + a) * k, (y + b) * k, c[11].strip()))
    json.dump(w, open(f, 'w')); return w

def lay(d):
    """the paper's text lines in reading order, page foot and section headings out"""
    out = []
    for i, p in enumerate(d):
        L = CP.lines(words(d, i + 1)); H = p.rect.height
        top = qr(p) if id(d) in OCR else 0                   # tesseract reads words into the QR code
        for l in L:
            if l['m'] < top: continue
            if isfoot(l, H): break
            if re.fullmatch(r'6{2,}', l['t']): continue      # the little wave at the page's head is '666' in a symbol font
            out.append(dict(l, p=i + 1))
    return out

def units(L, t2=False, ocr=False):
    """[(q, side, part, line index, right edge of the label)] by the number column and the order of the labels"""
    st = next(i for i, l in enumerate(L) if re.match(r'^1\.?$', l['w'][0][4]) and re.search(r'read the following|passage|read', l['t'], re.I) and l['p'] > 1)
    col = L[st]['x']; U = []; q = 0; side = ''; part = 0; px = 0; prev_or = False                # prev_or: the OR line of this question has been passed, or its number stands again
    for i in range(st, len(L)):
        l = L[i]; w = l['w']; k = 0; t = w[0][4]
        if re.fullmatch(r'\d{1,2}\.?', t) and abs(l['x'] - col) < 9 and int(t.strip('.')) in (q, q + 1) and (int(t.strip('.')) > q or len(w) > 1 and re.fullmatch(r'\(?[bB][).]', w[1][4])):
            n = int(t.strip('.')); k = 1
            if n == q: prev_or = True
            if n > q and n <= 13: q, side, part, prev_or = n, '', 0, False; U.append((q, '', '', i, w[0][2]))
        lab = w[k][4] if k < len(w) else ''
        if q in ((4,) if t2 else (3, 4, 5, 6, 7, 8, 9, 12, 13)):
            m = re.fullmatch(r'\(?([aAbB])[).]\.?', lab)
            if m and w[k][0] < col + 60 and (m[1].upper() == 'A' and side == '' or m[1].upper() == 'B' and side == 'A' and prev_or): side = m[1].upper(); U.append((q, side, '', i, w[k][2]))
        if q in ((5, 6) if t2 else (10, 11)):
            m = re.fullmatch(r'\(?([ivx]+|[a-f])[).]', lab)
            if ocr and lab and part < 6 and not (m and m[1] == ROM[part]) and (part == 0 and col + 12 < w[k][0] < col + 60 or part and abs(w[k][0] - px) < 6) and re.fullmatch(r'[(\[{]?[GgiIlLvVxXtTjJ1@&|!)\]}.]{1,6}', lab): m = [lab, ROM[part]]   # tesseract reads (iii) as Gii): the column and the order decide
            if m and part < 6 and w[k][0] < col + 60 and m[1] in (ROM[part], 'abcdef'[part]): U.append((q, '', m[1], i, w[k][2])); part += 1; px = w[k][0]
        prev_or = prev_or or l['t'].strip(' ()').upper() == 'OR'
    return U

def qr(page):
    """bottom of the QR code at the page's head, in points (lower in the papers without a text layer)"""
    return max([b['bbox'][3] for b in page.get_image_info() if b['bbox'][3] < (140 if id(page.parent) in OCR else 95) and b['bbox'][2] - b['bbox'][0] < 60] or [0])

def cut(d, L, U, j):
    q, side, part, i0, xl = U[j]; i1 = U[j + 1][3] if j + 1 < len(U) else len(L); body = []
    for i in range(i0, i1):
        l = L[i]
        if CP.VI.search(l['t']) or HEAD.search(l['t'].strip('()')) and i > i0: break
        if l['t'].strip(' ()').upper() == 'OR' and i1 - i <= 2 or re.fullmatch(r'[\W_]*', l['t']) and i1 == len(L) and i1 - i <= 2: continue
        body.append(l)
    pics, boxes, text = [], [], []
    for p in sorted({l['p'] for l in body}):
        g = [l for l in body if l['p'] == p]; W, H = d[p - 1].rect.width, d[p - 1].rect.height; r = (CP.ink(d, p) < 170).any(axis=1)
        top = CP.gap(d, p, g[0]['m'])
        if p != body[0]['p']:                                # a chart may stand above the page's first words: begin under the QR code
            y = int((qr(d[p - 1]) + 2) * DPI / 72)
            while y < len(r) - 1 and not r[y]: y += 1
            if qr(d[p - 1]): top = min(top, y * 72 / DPI - 1)
        nxt = [l for l in L if l['p'] == p and l['m'] > g[-1]['m']]
        if nxt: end = CP.gap(d, p, nxt[0]['m'])
        else:                                                # to the page foot, or a little under the last line of a closed unit
            end = g[-1]['m']; t = end + 8
            while not r[int(end * DPI / 72)] and end < t: end += .5
            while r[int(end * DPI / 72)]: end += .5
            if i1 < len(L) and L[i1 - 1] is not g[-1] or (p != body[-1]['p']): end = max(end, foot(d, p))
            f_ = foot(d, p); k_ = DPI / 72                    # a last line drawn without a text layer: ink between the last words and the page foot belongs to the question
            if id(d) not in OCR and f_ > end + 6 and (CP.ink(d, p)[int((end + 3) * k_):int((f_ - 2) * k_), int((xl + 1) * k_):int((W - 40) * k_)] < 170).any(axis=1).sum() > 12: end = f_
        end = min(end, foot(d, p))
        if end - max(0, top) < 6: continue                   # an empty strip on a last page
        first = p == body[0]['p']; low = min([l['x'] for l in (g[1:] if first else g) if re.search(r'\w|•', l['t'])] or [xl + 8])
        x0 = xl + 2 if first and low > xl + 1 else low - 9      # a boxed advertisement may start left of the label's edge
        ik_ = CP.ink(d, p)[int(max(0, top) * DPI / 72):int(end * DPI / 72)] < 170; a_, b_ = int(max(0, x0 - 26) * DPI / 72), int(x0 * DPI / 72); ln = [c for c in range(a_, b_) if ik_[:, c].mean() > .3]
        if ln: x0 = ln[0] * 72 / DPI - 2                    # the left side of a box is part of the picture
        pm = d[p - 1].get_pixmap(dpi=DPI, clip=pymupdf.Rect(x0, max(0, top), W, end), colorspace=pymupdf.csGRAY); im = Image.open(io.BytesIO(pm.tobytes('png'))).convert('L'); a = np.array(im); kk = DPI / 72
        if first and x0 < xl: a[:int((g[0]['m'] + 9 - top) * kk), :int((xl + 1.5 - x0) * kk)] = 255   # the label itself goes
        c_ = closing(a, kk) if j == len(U) - 1 else None
        if c_ is not None: a[max(0, c_ - 3):] = 255           # the paper's last question ends at its closing rule
        a = tidy(a, [(l['m'] - top) * kk for l in g if re.search(r'\w', l['t'])], (min([l['x'] for l in (g[1:] if first else g) if re.search(r'\w', l['t'])] or [xl + 8]) - x0) * kk, kk); im = Image.fromarray(a); bb = CP.trim(im)
        if bb: pics.append((im.crop((0, bb[1], im.width, bb[3])), x0, bb)); boxes.append([p, round(x0, 1), round(top, 1), round(W, 1), round(end, 1)]); text += [w[4] for l in g for w in l['w'] if w[0] >= x0 - 1]
        if c_ is not None: break                             # nothing of the question stands after it (the next page's head has a QR code)
    k = DPI / 72; L0 = min(x + b[0] / k for _, x, b in pics); R = max(x + b[2] / k for _, x, b in pics); sep = 26
    pic = Image.new('L', (int((R - L0) * k) + 10, sum(a.height for a, _, _ in pics) + sep * (len(pics) - 1)), 255); y = 0
    for a, x, b in pics: pic.paste(a.crop((max(0, int((L0 - x) * k)), 0, min(a.width, int((R - x) * k) + 8), a.height)), (max(0, int((x - L0) * k)), y)); y += a.height + sep
    return pic, ' '.join(text), boxes

def closing(a, k):
    """row of the paper's closing rule (one thin unbroken line, 60 to 230 pt wide, nothing beside it), or None; the QR code stands under it"""
    ink = a < 170; r = ink.any(axis=1); y = 0
    while y < len(r):
        if not r[y]: y += 1; continue
        z = y
        while z < len(r) and r[z]: z += 1
        x = np.nonzero(ink[y:z].any(axis=0))[0]; w = x[-1] - x[0] + 1
        if (z - y) / k < 3 and 60 < w / k < 230 and len(x) > .97 * w: return y
        y = z

def tidy(a, mids, tx, k):
    """the page's own dashed rules and little waves at its head and foot are no part of a question: bands of ink without words"""
    ink = a < 170; r = ink.any(axis=1); B = []; y = 0
    while y < len(r):
        if r[y]:
            z = y
            while z < len(r) and r[z]: z += 1
            B.append((y, z)); y = z
        else: y += 1
    def junk(b):
        if any(b[0] - 3 <= m <= b[1] + 3 for m in mids): return False
        x = np.nonzero(ink[b[0]:b[1]].any(axis=0))[0]; w = (x[-1] - x[0]) / k; h = (b[1] - b[0]) / k
        return h < 4 and w > 250 and ink[b[0]:b[1], x[0]:x[-1]].any(axis=0).mean() < .93 or h < 12 and w < 48 and x[0] < tx
    for seq in (B, B[::-1]):
        for b in seq:
            if not junk(b): break
            a[max(0, b[0] - 5):b[1] + 5] = 255
    return a

def foot(d, p):
    L = CP.lines(words(d, p)); H = d[p - 1].rect.height; f = [l['m'] for l in L if isfoot(l, H)]
    return CP.gap(d, p, min(f)) if f else H * .93

def name(pid, q, side, part): return f'{pid}-Q{q:02d}{side}' + (f'-{part}' if part else '')
def one(a):
    pid, f, sha, rows, scan = a; t2 = pid.startswith('T2'); assert hashlib.sha256(open(f, 'rb').read()).hexdigest() == sha
    d = pymupdf.open(f); CP.PIX.clear(); OCR.clear(); OCR.update([id(d)] if scan else []); L = lay(d); U = units(L, t2, scan); J = {}; low = []
    want = {(int(r['q_no']), r['side'], r['part'].lower() if int(r['q_no']) in ((5, 6) if t2 else (10, 11)) else '') for r in rows}; have = {u[:3] for u in U}
    for j, (q, side, part, i, x) in enumerate(U):
        if (q, side, part) not in want: continue
        pic, text, boxes = cut(d, L, U, j); n = name(pid, q, side, part); pic.quantize(16).save(os.path.join(OUT, n + '.png'), optimize=True)
        v = set(CP.nz(re.sub(r'\[[^\]]*\]|(Attempt|Answer) any (one )?of the (two|following)[^.:]*[.:]|also_[^;]*', ' ', ' '.join(r['stem'] + ' ' + r['options'] for r in rows if int(r['q_no']) == q and r['side'] == side and (not part or r['part'].lower() == part)), flags=re.I))); h = set(CP.nz(text)); sh = sum(w in h for w in v) / max(1, len(v))
        if sh < .9:                                          # some words are drawn without a text layer: a second look by OCR of the picture itself
            h |= set(CP.nz(subprocess.run(['tesseract', os.path.join(OUT, n + '.png'), '-', '--psm', '6', '--dpi', str(DPI)], capture_output=True, text=True, env=dict(os.environ, OMP_THREAD_LIMIT='1')).stdout)); sh = sum(w in h for w in v) / max(1, len(v))
        J[n] = dict(file=n + '.png', w=pic.width, h=pic.height, sha256=sha, boxes=boxes, words=round(sh, 2))
        if sh < .85: low.append((n[len(pid) + 1:], round(sh, 2)))
    return pid, J, sorted(want - have), low

if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True); src = sys.argv[1]; I = collections.defaultdict(list)
    for r in mi.load_table('ENG', 'l1/INSTANCES.csv'): I[r['paper_id']].append(r)
    F = {r['paper_id']: r for r in mi.load_table('ENG', 'l1/FILES.csv') if r['kind'] == 'QP'}; job = [(p, os.path.join(src, F[p]['sha256'] + '.pdf'), F[p]['sha256'], I[p], int(F[p]['text_chars'] or 0) <= 3000) for p in (sys.argv[2:] or sorted(F))]
    JF = os.path.join(OUT, 'crops.json'); J = json.load(open(JF)) if os.path.exists(JF) else {}
    with multiprocessing.Pool(min(4, os.cpu_count())) as pool:
        for pid, j, miss, low in pool.imap(one, job): J.update(j); print(pid, len(j), 'units', 'missing', miss, 'words under 85%', low)
    json.dump(J, open(JF, 'w'), indent=0)
