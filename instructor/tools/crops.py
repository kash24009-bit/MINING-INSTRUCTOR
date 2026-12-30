#!/usr/bin/env python3
"""crops.py - one whole board question, as the board printed it in English, cut out of the board's own PDF.

For every question that cannot be typeset from the vault (a figure, a drawn structure, a case passage, a stem with "...").
Nothing is retyped, so nothing can be reworded.

  python3 -I instructor/tools/crops.py index              find every PDF (also inside the zips), match it to the vault's
                                                          FILES.csv by sha256, write work/crops/index.json
  python3 -I instructor/tools/crops.py crop <jobs.json>   jobs: [{"sub":"PHY","paper_id":"2026-5511","q_no":"21","side":""}]
                                                          -> figures/<SUB>/QN-<paper_id>-Q<nn><side>.png
  python3 -I instructor/tools/crops.py all [PHY|MAT|CHE] [year] [--main] [--redo] [--minutes 2]
                                                          every question of the regular papers 2023-2026 that needs a crop,
                                                          with its sides, into the ready store work/crops/ready/<SUB>/
                                                          (not saved to git); `crop` then only copies what is ready
  python3 -I instructor/tools/crops.py report             counts from the log
  from crops import crop_many;  crop_many(jobs)           the same as `crop`, returns one dict per job

side '' is the whole question with both alternatives; 'A' or 'B' is that alternative only (a case question keeps its passage
and its common parts). Every crop is checked by code and written to work/crops/log.csv: ok = y only when at least 85% of the
vault's words of that question (or side) lie inside the box, the next question's opening words do not, no ink is cut at an
edge, and a figure the vault records is really there. The ledgers are not touched.

How it works. The board prints Hindi and English on alternate pages (three Maths papers of 2026: one after the other on the
same pages). The English pages make one stream; a question runs from its own printed number to the next printed number,
section heading or instruction line, so figures, which have no words, stay with their question.
  words      the PDF's text layer; for the papers drawn as outlines, tesseract at 300 dpi (kept in work/crops/ocr/)
  furniture  what stands on the same spot on most pages of a paper (QR code, rules, footer) is painted out
  cuts       always along a blank row between two printed lines, never through ink
"""
import collections
import csv
import datetime
import difflib
import fcntl
import glob
import hashlib
import io
import json
import os
import re
import shutil
import subprocess
import sys
import time
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path[:0] = [os.path.join(ROOT, 'tools'), HERE]

import numpy as np                      # noqa: E402
import pymupdf                          # noqa: E402
from PIL import Image                   # noqa: E402
from scipy import ndimage               # noqa: E402

pymupdf.TOOLS.mupdf_display_errors(False)
pymupdf.TOOLS.mupdf_display_warnings(False)
pymupdf.TOOLS.set_small_glyph_heights(True)     # some fonts claim boxes three lines high

WORK = os.path.join(ROOT, 'work', 'crops')
INDEX = os.path.join(WORK, 'index.json')
LOG = os.path.join(WORK, 'log.csv')
OCR = os.path.join(WORK, 'ocr')
READY = os.path.join(WORK, 'ready')
FIGURES = os.path.join(ROOT, 'figures')
UNZIPPED = '/home/user/pdfs'
SOURCES = ['/home/user/kash24009-bit/*', '/home/user/pyq-physics-*', '/home/user/phy-physics-*', '/home/user/maths-*',
           '/home/user/chem*']
SUBS = ('PHY', 'MAT', 'CHE')
LOG_COLS = ['figure_id', 'file sha256', 'page', 'crop box', 'date', 'share', 'ok', 'note']

DPI = 200
S = DPI / 72                            # pixels per printed point
DARK = 160                              # a pixel darker than this is ink
MINSHARE = 0.85
SYMBOLS = set('''alpha beta gamma delta epsilon zeta theta iota kappa lambda sigma upsilon omega sqrt cosec cosech integral infinity
infty degree degrees times cdot approx equal equals subset union intersect angstrom ohms neq leq geq vec hat bar frac prime
nabla arrow rightarrow dagger double triple bond ring benzene drawn printed figure structure scheme shown iii vii viii xii xiii
microc microf microm micros microa microt microv'''.split())


# ------------------------------------------------------------------ index

def sha_of(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def unpack(z):
    """The PDFs of one zip, each written under a plain name into a folder of the zip's own (zips are untrusted data)."""
    base = re.sub(r'[^A-Za-z0-9]+', '_', os.path.basename(z)[:-4]).strip('_')
    out = os.path.join(UNZIPPED, f'{base}-{sha_of(z)[:8]}')
    os.makedirs(out, exist_ok=True)
    got = []
    with zipfile.ZipFile(z) as Z:
        for i in Z.infolist()[:400]:
            if i.is_dir() or not i.filename.lower().endswith('.pdf') or i.file_size > 80_000_000:
                continue
            name = re.sub(r'[^A-Za-z0-9._() -]+', '_', i.filename.replace('\\', '/').split('/')[-1]).lstrip('.') or 'x.pdf'
            path = os.path.join(out, name)
            if not (os.path.exists(path) and os.path.getsize(path) == i.file_size):
                with Z.open(i) as a, open(path, 'wb') as b:
                    b.write(a.read(80_000_001))
            got.append(path)
    return got


def build_index(say=True):
    from milib import load_table, Vault, kind
    os.makedirs(WORK, exist_ok=True)
    pdfs, zips = [], []
    for d in sorted({d for g in SOURCES for d in glob.glob(g) if os.path.isdir(d)}):
        for root, ds, fs in os.walk(d):
            ds[:] = [x for x in ds if x != '.git']
            for f in fs:
                (pdfs if f.lower().endswith('.pdf') else zips if f.lower().endswith('.zip') else []).append(os.path.join(root, f))
    for z in sorted(zips):
        try:
            pdfs += unpack(z)
        except (zipfile.BadZipFile, RuntimeError) as e:
            print('not readable:', os.path.basename(z), e)
    by = {}
    for p in sorted(pdfs):
        by.setdefault(sha_of(p), p)
    index = {}
    for sub in SUBS:
        v = Vault(sub)
        kinds = {r['paper_id']: (r['year'], kind(r)) for r in v.I}
        index[sub] = {}
        found, missing = collections.Counter(), collections.defaultdict(list)
        for f in load_table(sub, 'l1/FILES.csv'):
            if f['kind'] not in ('QP', 'SQP') or not f['paper_id']:
                continue
            k = kinds.get(f['paper_id'], (f['year'], f['exam']))
            if f['sha256'] in by:
                index[sub][f['paper_id']] = by[f['sha256']]
                found[k] += 1
            elif f['paper_id'] not in index[sub]:
                missing[k].append(f['paper_id'])
        if say:
            print(f'{sub}: {sum(found.values())} question papers found, {sum(map(len, missing.values()))} missing')
            for k in sorted(set(found) | set(missing)):
                print(f'   {k[0]} {k[1]:5s} found {found[k]:2d}' + (f'  missing {len(missing[k])}: {", ".join(missing[k])}' if missing[k] else ''))
    with open(INDEX, 'w', encoding='utf-8') as f:
        json.dump(index, f, indent=1)
    return index


def load_index():
    if not os.path.exists(INDEX):
        return build_index(say=False)
    with open(INDEX, encoding='utf-8') as f:
        return json.load(f)


# ------------------------------------------------------------------ words

def ocr_words(img_png, dpi=300, psm=6):
    """[(x0, y0, x1, y1, text)] in points."""
    r = subprocess.run(['tesseract', '-', '-', '--psm', str(psm), '--dpi', str(dpi), '-l', 'eng', 'tsv'], input=img_png,
                       capture_output=True, env=dict(os.environ, OMP_THREAD_LIMIT='1'))
    k, out = 72 / dpi, []
    for l in r.stdout.decode('utf-8', 'replace').splitlines()[1:]:
        x = l.split('\t')
        if len(x) == 12 and x[11].strip():
            a, b, c, d = (int(x[i]) * k for i in (6, 7, 8, 9))
            out.append([round(a, 2), round(b, 2), round(a + c, 2), round(b + d, 2), x[11].strip()])
    return out


def ocr_page(doc, pid, p):
    fn = os.path.join(OCR, f'{pid}-p{p:02d}.json')
    if os.path.exists(fn):
        with open(fn) as f:
            return [w[:5] for w in json.load(f)]
    os.makedirs(OCR, exist_ok=True)
    ws = ocr_words(doc[p - 1].get_pixmap(dpi=300, colorspace=pymupdf.csGRAY).tobytes('png'))
    with open(f'{fn}.{os.getpid()}', 'w') as f:
        json.dump(ws, f)
    os.replace(f'{fn}.{os.getpid()}', fn)
    return ws


def tokens(s):
    """printed words of a vault text: no editor's brackets, no names of symbols"""
    s = re.sub(r'\[[^\]]*\]|\(sic\)', ' ', s or '')
    return [w.lower() for w in re.findall(r'[A-Za-z]{3,}', s) if w.lower() not in SYMBOLS]


def align(a, b):
    """(share of the words a found in order at the best place of b, index in b where that place starts)"""
    k, places = min(len(a), 9), []
    for i in range(-2, len(b)):
        n = sum(a[j] == b[i + j] for j in range(k) if 0 <= i + j < len(b))
        if n:
            places.append((-n, i))
    best = (0.0, 0)
    for n, i in sorted(places)[:14]:
        lo = max(0, i - 3)
        ms = difflib.SequenceMatcher(None, a, b[lo:lo + int(1.4 * len(a)) + 12], autojunk=False).get_matching_blocks()
        sh = sum(m.size for m in ms) / max(1, len(a))
        if sh > best[0] + 1e-9:
            m = next(m for m in ms if m.size)
            best = (sh, max(0, lo + m.b - m.a) if m.a < 4 else lo + m.b)
    return best


def matched(a, b):
    """share of the words a that the words b hold in order"""
    return sum(m.size for m in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks()) / max(1, len(a))


def letters(ws):
    return re.sub(r'[^a-z]', '', ''.join(w[4] for w in ws).lower())


# ------------------------------------------------------------------ a page

class Pg:
    """One page at 200 dpi with the furniture painted out; every y and x in pixels."""

    def __init__(self, n, im, words):
        self.n, self.im = n, im
        self.H, self.W = im.shape
        self.raw = [[w[0] * S, w[1] * S, w[2] * S, w[3] * S, w[4]] for w in words]
        self.head, self.foot = 0, self.H

    def settle(self):
        """components of ink, and every word's box drawn tight round its own ink"""
        self.ink = self.im < DARK
        self.ink[:self.head] = False
        self.ink[self.foot:] = False
        lab, k = ndimage.label(self.ink, structure=np.ones((3, 3)))
        ob = ndimage.find_objects(lab)
        self.lab = lab
        self.box = np.array([(o[0].start, o[0].stop, o[1].start, o[1].stop) for o in ob], dtype=int).reshape(-1, 4)
        self.cy = (self.box[:, 0] + self.box[:, 1]) / 2
        self.cx = (self.box[:, 2] + self.box[:, 3]) / 2
        self.words = []
        for x0, y0, x1, y1, t in self.raw:
            if (y0 + y1) / 2 < self.head or (y0 + y1) / 2 > self.foot:
                continue
            m = (self.cx >= x0 - 1) & (self.cx <= x1 + 1) & (self.cy >= y0 - 1) & (self.cy <= y1 + 1)
            if m.any():
                b = self.box[m]
                big = (b[:, 1] - b[:, 0]) > 2.2 * (y1 - y0)
                b = b[~big] if (~big).any() else b
                self.words.append([b[:, 2].min(), b[:, 0].min(), b[:, 3].max(), b[:, 1].max(), t])
            else:
                self.words.append([int(x0), int(y0), int(x1), int(y1), t])
        self.rows = self.ink.any(1)
        self.lines = self.make_lines()

    def make_lines(self):
        out = []
        for w in sorted(self.words, key=lambda w: (w[1] + w[3]) / 2):
            c, h = (w[1] + w[3]) / 2, w[3] - w[1]
            for l in out[-5:]:
                if abs(c - l['c']) <= 0.45 * max(h, l['h']) and min(w[3], l['y1']) > max(w[1], l['y0']):
                    l['ws'].append(w)
                    if h >= l['h']:
                        l['c'], l['h'] = c, h
                    l['y0'], l['y1'] = min(l['y0'], w[1]), max(l['y1'], w[3])
                    break
            else:
                out.append({'c': c, 'h': h, 'y0': w[1], 'y1': w[3], 'ws': [w]})
        for l in out:
            l['ws'].sort(key=lambda w: w[0])
            l['t'] = ' '.join(w[4] for w in l['ws'])
            l['x0'], l['x1'] = l['ws'][0][0], max(w[2] for w in l['ws'])
        return sorted(out, key=lambda l: l['y0'])


HEADING = re.compile(r'''^\W*(SECTION|Section)\s*[-–—:]*\s*[\[(]?[A-E]\b|^\W*SECTION\b
  |^\W*(Questions?|Q\.?)\s*\.?\s*(numbers?|nos?\.?|Nos?\.?|Numbers?|from)\s*[:.]?\s*\d
  |^\W*Questions?\s+\d+\s*(to|and|-|–)\s*\d+
  |^\W*(For|In|Read)\s+(the\s+)?(following\s+)?[Qq]uestions?\b
  |^\W*(Directions?|DIRECTIONS?)\b
  |^\W*Given\s+below\s+are\s+two\s+statements\s+label
  |^\W*Two\s+statements\s+are\s+given
  |^\W*Note\s*[:–-]\s*(For|In|Questions?|Q\.)\s
  |^\W*This\s+[Ss]ection\s+(comprises|contains|consists|has)
  |^\W*There\s+are\s+\d+\s+.{0,40}questions?\s+in\s+this
  |^\W*The\s+following\s+questions?\s+(are|is)\s+(case|Case)
  |^\W*(Case|CASE)\s*[-–]?\s*([Ss]tudy|STUDY|[Bb]ased)\b.{0,40}$
  |^\W*Assertion\s*[-–—&]\s*Reason\s+(type|based|[Bb]ased|[Tt]ype)''', re.X)
NUMBER = re.compile(r'^\W?(\d{1,2})[.,:;]?$')
CODE = re.compile(r'\d\d/[A-Z0-9]|P\.?\s?T\.?\s?O|^Page$')
OPTION = re.compile(r'^\(?([A-Da-d]|[ivxIVX]{1,4})[).]')
CHOICE = re.compile(r'^\W?([A-Da-d])[).]')
LABEL = re.compile(r'^\(?([a-hA-H]|[ivxIVX]{1,4}|\d)\)$')
PRED = {}
for _r in ('abcdefgh', 'ABCDEFGH', ('i', 'ii', 'iii', 'iv', 'v', 'vi'), ('I', 'II', 'III', 'IV', 'V', 'VI')):
    PRED.update(zip(_r[1:], _r))
SUCC = {v: k for k, v in PRED.items()}
FUNCTIONS = set('sin cos tan cot sec cosec log lim max min mol'.split())
DEVA = re.compile('[\u0900-\u097f]')


def furniture(ims):
    """What is printed on the same spot of most pages. -> (mask to paint out, bottom of the header, boxes)"""
    n = len(ims)
    ink = np.stack([im < 190 for im in ims])
    M = ink.mean(0) >= 0.7
    H, W = M.shape
    glab, k = ndimage.label(ndimage.binary_dilation(M, iterations=7), structure=np.ones((3, 3)))
    mask, boxes = np.zeros_like(M), []
    for i, o in enumerate(ndimage.find_objects(glab), 1):
        m = M[o] & (glab[o] == i)
        a = int(m.sum())
        if a < 30:
            continue
        own = glab[o] == i
        same = 0
        for q in range(n):
            x = ink[q][o] & own
            u = (x | m).sum()
            same += u > 0 and (x & m).sum() / u >= 0.55
        ys, xs = np.where(m)
        y0, y1, x0, x1 = o[0].start + ys.min(), o[0].start + ys.max() + 1, o[1].start + xs.min(), o[1].start + xs.max() + 1
        if same < 0.6 * n:
            # a code block that changes from page to page keeps its place: many static pixels in a square
            if not (a > 900 and 0.6 < (y1 - y0) / max(1, x1 - x0) < 1.7 and (y1 < 0.2 * H or y0 > 0.6 * H)):
                continue
        if (y1 < 0.25 * H or y0 > 0.6 * H) and (y1 - y0) < 0.09 * H:
            mask[max(0, y0 - 3):y1 + 3, max(0, x0 - 3):x1 + 3] = True
            boxes.append((y0, y1, x0, x1))
        else:
            mask[o] |= ndimage.binary_dilation(own & M[o], iterations=2)
    head = max([b[1] for b in boxes if b[1] < 0.25 * H], default=0)
    return mask, head, boxes


# ------------------------------------------------------------------ a paper

class Paper:
    def __init__(self, sub, pid, path, rows, vocab, cases=None):
        self.sub, self.pid, self.path, self.rows, self.vocab, self.cases = sub, pid, path, rows, vocab, cases or {}
        self.doc = pymupdf.open(path)
        self.sha = sha_of(path)
        self.qnos = sorted({int(r['q_no']) for r in rows})
        self.byq = collections.defaultdict(list)
        for r in rows:
            self.byq[int(r['q_no'])].append(r)
        src = collections.Counter(int(r['source_page']) for r in rows if r['source_page'].isdigit())
        odd = {p for p in src if p % 2}
        even = set(src) - odd
        self.mixed = min(len(odd), len(even)) >= 3
        par = 1 if len(odd) >= len(even) else 0
        lo, hi = min(src), max(src)
        n = len(self.doc)
        self.pages = list(range(lo, min(n, hi + 2) + 1)) if self.mixed else [p for p in range(lo, min(n, hi + 2) + 1) if p % 2 == par]
        texts = [len(self.doc[p - 1].get_text()) for p in self.pages]
        self.outline = sorted(texts)[len(texts) // 2] < 150
        self.pg = {p: self.load(p) for p in self.pages}
        self.shape = collections.Counter(g.im.shape for g in self.pg.values()).most_common(1)[0][0]
        self.mask, self.top, self.boxes = furniture([g.im for g in self.pg.values() if g.im.shape == self.shape])
        feet = [w[1] for g in self.pg.values() for w in g.raw if w[1] > 0.6 * g.H and CODE.search(w[4])]
        if feet:
            self.bottom = int(np.median(feet)) - 2
        else:
            self.bottom = min([b[0] for b in self.boxes if b[0] > 0.6 * self.shape[0]], default=int(0.93 * self.shape[0])) - 2
        for g in self.pg.values():
            self.clean(g)
        self.find_starts()

    def load(self, p):
        pm = self.doc[p - 1].get_pixmap(dpi=DPI, colorspace=pymupdf.csGRAY)
        im = np.frombuffer(pm.samples, np.uint8).reshape(pm.height, pm.stride)[:, :pm.width].copy()
        if self.outline or len(self.doc[p - 1].get_text()) < 150:
            ws = ocr_page(self.doc, self.pid, p)
        else:
            ws = [w[:5] for w in self.doc[p - 1].get_text('words')]
        return Pg(p, im, ws)

    def clean(self, g):
        """paint out the furniture, the header and the footer"""
        if g.im.shape == self.shape:
            g.im[self.mask] = 255
        g.im[g.im >= 205] = 255              # a pale watermark, and the paper's own tint
        g.head = self.top + 1 if g.im.shape == self.shape else 0
        g.foot = min([self.bottom, g.H] + [int(w[1]) - 2 for w in g.raw if w[1] > 0.8 * g.H and re.match(r'^P\.?\s?T\.?\s?O', w[4])])
        g.im[:g.head] = 255
        g.im[g.foot:] = 255
        g.settle()

    # ---- where the questions start

    def find_starts(self):
        cand = []
        for p in self.pages:
            g = self.pg[p]
            for w in g.words:
                m = NUMBER.match(w[4])
                if m and w[0] < 0.2 * g.W:
                    cand.append((p, w, int(m.group(1)), w[4].endswith('.')))
        col = collections.Counter()
        for p, w, q, dot in cand:
            if dot or self.outline:
                for d in (-2, -1, 0, 1, 2):
                    col[w[0] + d] += 1 + (q in self.byq)
        # two digit numbers start further left than one digit numbers only where the board right-aligns them
        self.col = col.most_common(1)[0][0] if col else int(0.05 * self.pg[self.pages[0]].W)
        near = [c for c in cand if abs(c[1][0] - self.col) <= 5 * S]
        self.chunks = self.english_chunks() if self.mixed else None
        if self.mixed:
            near = [c for c in near if self.chunk_of(c[0], c[1][1])]
        self.xnum = max([c[1][2] for c in near if c[3]] or [self.col + 14 * S])
        ev = []                                      # boundaries in reading order: (page, y, kind, value)
        for p in self.pages:
            g = self.pg[p]
            for l in g.lines:
                if HEADING.search(l['t']) and not NUMBER.match(l['ws'][0][4]) and (not self.mixed or self.chunk_of(p, l['y0'])):
                    ev.append((p, l['y0'], 'head', l))
        order = {p: i for i, p in enumerate(self.pages)}
        nums = sorted(((order[p], w[1], p, w, q, dot) for p, w, q, dot in near), key=lambda t: (t[0], t[1]))
        # the numbers of the vault in rising order along the stream (longest chain that also fits the vault's pages)
        want = {}
        for q in self.qnos:
            pgs = [int(r['source_page']) for r in self.byq[q] if r['source_page'].isdigit()]
            want[q] = (min(pgs), max(pgs)) if pgs else None
        good = [n for n in nums if n[4] in self.byq]
        score = []
        for n in good:
            q, p = n[4], n[2]
            lo, hi = want[q]
            f = self.fit(q, self.pg[p], n[1])
            s = 3 if lo - 2 <= p <= hi else 0.5 if lo - 4 <= p <= hi + 2 and f >= 0.6 else 0
            if s:
                s += 4 * f + (0.5 if n[5] else 0)
            score.append(s)
        best, back = [], []
        for i, n in enumerate(good):
            b, k = score[i], -1
            for j in range(i):
                if good[j][4] < n[4] and best[j] + score[i] > b:
                    b, k = best[j] + score[i], j
            best.append(b)
            back.append(k)
        chain, i = [], int(np.argmax(best)) if best else -1
        while i >= 0:
            if score[i]:
                chain.append(good[i])
            i = back[i]
        self.start = {n[4]: (n[2], n[3]) for n in chain}
        self.guessed = set()
        for q in self.qnos:
            if q not in self.start:
                self.guess(q, order)
        for q, (p, w) in self.start.items():
            ev.append((p, w[1], 'num', q))
        for n in nums:                               # the next number printed too early (over a Hindi line on the English page)
            q = n[4]
            if q in self.start and q - 1 in self.start and self.start[q][1] is not n[3]:
                a, z = self.start[q - 1], self.start[q]
                if (order[a[0]], a[1][1]) < (n[0], n[1]) < (order[z[0]], z[1][1]):
                    ev.append((n[2], n[1], 'num', -q))
        self.repeat = collections.defaultdict(list)  # "24. (b)" after OR: the same number printed again
        for n in nums:
            q = n[4]
            if q in self.start and self.start[q][1] is not n[3]:
                a = (order[self.start[q][0]], self.start[q][1][1])
                nx = self.start.get(q + 1)
                if (n[0], n[1]) > a and (nx is None or (n[0], n[1]) < (order[nx[0]], nx[1][1])):
                    self.repeat[q].append((n[2], n[3]))
        self.order = order
        self.ev = sorted(ev, key=lambda e: (order[e[0]], e[1]))

    def fit(self, q, g, y):
        """share of the question's opening words (or of its case passage) found just after the number at height y"""
        t = letters([w for w in g.words if y - 40 <= w[1] <= y + 260])
        asks = [[x for r in self.byq[q] for x in tokens(r['stem']) if len(x) > 3][:12]]
        asks += [[x for x in tokens(self.passage(q)) if len(x) > 3][:12]]
        got = [sum(x in t for x in ask) / len(ask) for ask in asks if len(ask) >= 2]
        return max(got) if got else 0.7

    def passage(self, q):
        c = next((r['case_id'] for r in self.byq[q] if r['case_id']), None)
        return (self.cases.get(c) or {}).get('context', '') if c else ''

    def english(self, l):
        """'H', 'E' or None (a formula, a figure's labels) for a printed line of a mixed paper"""
        if DEVA.search(l['t']):
            return 'H'
        ts = [t for t in re.findall(r'[a-z]{3,}', l['t'].lower()) if t in self.vocab and t not in FUNCTIONS]
        return 'E' if len(ts) >= 2 or any(len(t) >= 4 for t in ts) or re.fullmatch(r'\W*OR\W*', l['t']) else None

    def english_chunks(self):
        """[(page, y0, y1)]: the English stretches of a paper that prints both languages in one stream; lines without words of either
        language, and figures, belong to the stretch they stand in"""
        out, cur = [], 'H'
        for p in self.pages:
            g = self.pg[p]
            a = last = g.head
            for l in g.lines:
                lang = self.english(l)
                if lang and lang != cur:
                    c, _ = self.cut_above(g, l['y0'], l['y1'], last)
                    if cur == 'E' and c > a:
                        out.append((p, a, c))
                    a, cur = c, lang
                last = max(last, int(l['y1']))
            if cur == 'E':
                out.append((p, a, g.foot))
        return out

    def chunk_of(self, p, y):
        return next((c for c in self.chunks if c[0] == p and c[1] - 3 <= y <= c[2]), None)

    def guess(self, q, order):
        """a number the reading missed: the line that opens with the vault's first words, with ink in the number column"""
        pgs = [int(r['source_page']) for r in self.byq[q] if r['source_page'].isdigit()]
        rows = sorted(self.byq[q], key=lambda r: (r['side'], r['part']))
        a, z = self.start.get(q - 1), self.start.get(q + 1)
        lo = (order[a[0]], a[1][3] + 20) if a else (order.get(min(pgs) if pgs else 0, 0), 0)
        hi = (order[z[0]], z[1][1] - 10) if z else (order.get(max(pgs) if pgs else 0, len(order)), 1e9)
        marks = []
        for p in self.pages:
            g = self.pg[p]
            h = g.box[:, 1] - g.box[:, 0]
            m = (g.box[:, 2] >= self.col - 4 * S) & (g.box[:, 3] <= self.xnum + 2 * S) & (h >= 12) & (h <= 40)
            for b in g.box[m][np.argsort(g.box[m][:, 0])]:
                if lo < (order[p], b[0]) < hi:
                    if marks and marks[-1][0] == p and abs(marks[-1][1][1] - b[0]) < 10:
                        w = marks[-1][1]
                        marks[-1] = (p, [min(w[0], b[2]), min(w[1], b[0]), max(w[2], b[3]), max(w[3], b[1]), f'{q}.'])
                    else:
                        marks.append((p, [b[2], b[0], b[3], b[1], f'{q}.']))
        if marks:
            fits = [self.fit(q, self.pg[p], w[1]) for p, w in marks]
            i = int(np.argmax(fits))
            if len(marks) == 1 or fits[i] >= 0.6:
                self.start[q] = marks[i]
                self.guessed.add(q)
                return
        best = (0, None)
        for r in rows:
            ask = tokens(r['stem'])[:8]
            if len(ask) < 2:
                continue
            for p in self.pages:
                if pgs and not min(pgs) - 2 <= p <= max(pgs):
                    continue
                g = self.pg[p]
                T = [(t, w) for l in g.lines for w in l['ws'] for t in tokens(w[4])]
                for i in range(len(T)):
                    s = sum(a == T[i + k][0] for k, a in enumerate(ask) if i + k < len(T)) / len(ask)
                    if s > best[0]:
                        best = (s, (p, T[i][1]))
        if best[0] >= 0.5:
            p, w = best[1]
            g = self.pg[p]
            m = (g.cx >= self.col - 4 * S) & (g.cx <= self.xnum + 2 * S) & (g.cy >= w[1] - 25 * S) & (g.cy <= w[3] + 3 * S)
            b = g.box[m]
            if len(b):
                y = b[:, 0].max()
                b = b[abs((b[:, 0] + b[:, 1]) / 2 - (y + 8)) < 8 * S]
                word = [b[:, 2].min(), b[:, 0].min(), b[:, 3].max(), b[:, 1].max(), f'{q}.']
            else:
                word = [int(self.col), w[1], int(self.col) + 1, w[3], f'{q}.']
            a, z = self.start.get(q - 1), self.start.get(q + 1)
            here = (order[p], word[1])
            if (a is None or (order[a[0]], a[1][1]) < here) and (z is None or here < (order[z[0]], z[1][1])):
                self.start[q] = (p, word)
                self.guessed.add(q)

    # ---- cuts

    def texty(self, g, a, b):
        """does the band [a, b] hold running text of its own (words, an option label)?"""
        ws = [w for w in g.words if a - 1 <= (w[1] + w[3]) / 2 <= b + 1]
        if any(OPTION.match(w[4]) for w in ws):
            return True
        n = [t for w in ws for t in re.findall(r'[a-z]{3,}', w[4].lower()) if t in self.vocab]
        return len(n) >= 2 or any(len(t) >= 5 for t in n)

    def cut_above(self, g, y0, y1, limit):
        """-> (cut, top): the blank row that parts the printed line [y0, y1] from what stands above it, and the first ink
        row of the line's own print (a structure, a matrix or a limit of an integral can rise above the number)"""
        rows = g.rows
        top = int(y0)
        prev = [l for l in g.lines if l['y1'] <= y0 + 2 and l['y0'] >= limit - 2 and self.texty(g, l['y0'], l['y1'])]
        floor = max([limit] + [int(l['y1']) for l in prev])
        while top > floor and rows[top - 1]:
            top -= 1
        if top <= floor and floor > limit and rows[max(0, top - 1)]:
            # no blank row under the line above: part them at the thinnest row
            a = max(limit, floor - 3)
            n = g.ink[a:int(y0) + 1].sum(1)
            c = a + int(np.argmin(n))
            return c, c
        while True:
            gap = top
            while gap > limit and not rows[gap - 1]:
                gap -= 1
            if gap <= limit or top - gap > 3.4 * S:
                break
            b = gap
            while b > limit and rows[b - 1]:
                b -= 1
            up = b
            while up > limit and not rows[up - 1]:
                up -= 1
            if (top - gap) < 0.75 * max(1, b - up) and not self.texty(g, b, gap) and gap - b < 40 * S:
                top = b
                continue
            break
        gap = top
        while gap > limit and not rows[gap - 1]:
            gap -= 1
        return (gap + top + 1) // 2, top

    def region(self, q):
        """[(page, y0, y1)] of question q in the stream"""
        p0, w0 = self.start[q]
        g = self.pg[p0]
        before = [e for e in self.ev if e[0] == p0 and e[1] < w0[1] - 2]
        limit = g.head
        if before:
            e = before[-1]
            limit = int(e[3]['y1'] if e[2] != 'num' else e[1] + 5)
        if self.mixed:
            limit = max(limit, int(self.chunk_of(p0, w0[1])[1]))
        cut, top = self.cut_above(g, w0[1], w0[3], limit)
        key = (self.order[p0], w0[1])
        after = [e for e in self.ev if (self.order[e[0]], e[1]) > (key[0], key[1] + 3) and not (e[2] == 'num' and e[3] == q)]
        segs, p, y = [], p0, cut
        end = after[0] if after else None
        for pp in self.pages[self.order[p0]:]:
            g = self.pg[pp]
            a = y if pp == p0 else g.head
            if end and end[0] == pp:
                l0, l1 = (end[3]['y0'], end[3]['y1']) if end[2] != 'num' else (end[1], end[1] + 9 * S)
                c, _ = self.cut_above(g, l0, l1, a + 1 if pp != p0 else int(w0[3]))
                segs.append((pp, a, c))
                break
            segs.append((pp, a, g.foot))
        if self.mixed:
            segs = [(p, max(a, c[1]), min(b, c[2])) for p, a, b in segs for c in self.chunks if c[0] == p and min(b, c[2]) > max(a, c[1])]
        elif self.fit(q, self.pg[p0], w0[1]) < 0.3:
            segs = self.stray_opening(q, segs)
        out = []
        for pp, a, b in segs:
            if self.pg[pp].rows[a:b].any():
                out.append((pp, int(a), int(b)))
        return out, end

    def stray_opening(self, q, segs):
        """the board once printed the English opening line at the foot of the Hindi page and the Hindi one at the foot of the English
        page: when the line at the number is not English, the number on the next page is tried"""
        p0, w0 = self.start[q]
        for p in (p0 + 1, p0 - 1):
            if not 1 <= p <= len(self.doc) or p in self.pg:
                continue
            g = self.load(p)
            self.clean(g)
            for w in g.words:
                m = NUMBER.match(w[4])
                if m and int(m.group(1)) == q and abs(w[0] - self.col) <= 12 * S and self.fit(q, g, w[1]) >= 0.5:
                    rest = [l for l in self.pg[p0].lines if l['y0'] > w0[3] and segs[0][1] <= l['y0'] < segs[0][2] and self.texty(self.pg[p0], l['y0'], l['y1'])]
                    if rest:
                        return segs
                    self.pg[p] = g
                    self.order[p] = self.order[p0] + 0.5
                    self.start[q] = (p, w)
                    c, _ = self.cut_above(g, w[1], w[3], g.head)
                    return [(p, c, g.foot)] + segs[1:]
        return segs

    # ---- sides

    def seg_lines(self, segs):
        return [(p, l) for p, a, b in segs for l in self.pg[p].lines if a <= (l['y0'] + l['y1']) / 2 < b]

    def own(self, q):
        """{instance_id: words of the row}, without a lead that the parts share ("Based on the above, answer the following :")"""
        rows, out = self.byq[q], {}
        for r in rows:
            n = max([len(os.path.commonprefix([r['stem'], o['stem']])) for o in rows if o is not r] or [0])
            k = max([m.end() for m in re.finditer(r'[:?.](?=\s)', r['stem'][:n])] or [0])
            t = tokens(r['stem'][k:]) if k >= 10 else []
            out[r['instance_id']] = t or tokens(r['stem'])
        return out

    def place(self, words, L):
        """index of the printed line of L that opens a vault row, or None"""
        T = [(t, i) for i, (p, l) in enumerate(L) for w in l['ws'] for t in tokens(w[4])]
        if not words or not T:
            return None
        sh, i = align(words, [t for t, _ in T])
        return T[min(i, len(T) - 1)][1] if sh >= 0.6 else None

    def leads(self, l):
        """the labels a printed line opens with, [(label, x)]: "(iii) (a) Find" -> iii, a; the question number is passed over"""
        out = []
        for w in l['ws'][:4]:
            t = w[4]
            if not out and NUMBER.match(t):
                continue
            m = re.match(r'^[(\[{]?([A-Ha-h]|[ivxIVXl1]{1,4}|Gi{0,2})[)\]}]$', t)
            if not m:
                break
            x = m.group(1)
            x = 'i' + x[1:] if x[0] == 'G' else re.sub('[l1]', 'i', x) if len(x) > 1 or x == '1' else x
            out.append((x, w[0]))
        return out

    def opening_of_a(self, L, o):
        """the line above the OR line L[o] where alternative A begins, read from the labels alone"""
        def above(want, x):
            for i in range(o - 1, -1, -1):
                if any(t == want and abs(u - x) <= 7 * S for t, u in self.leads(L[i][1])):
                    return i
        bl = self.leads(L[o + 1][1]) if o + 1 < len(L) else []
        if not bl:
            return None
        if len(bl) > 1 and bl[1][0] in ('b', 'B', 'ii', 'II'):
            i = above(PRED[bl[1][0]], bl[1][1])
            if i is not None:
                return i
        t, x = bl[0]
        for want in ((PRED.get(t), t) if t in ('b', 'B', 'ii', 'II') else (t, PRED.get(t))):
            i = above(want, x) if want else None
            if i is not None:
                return i
        return None

    def split(self, q, segs, side, how='label'):
        """the region without the other alternative and without the word OR; -> (segs, problem)"""
        rows = self.byq[q]
        L = self.seg_lines(segs)
        ors = [i for i, (p, l) in enumerate(L) if re.fullmatch(r'\W*(OR|0R|Or)\W*', l['t'])
               and not any(p2 == p and l2 is not l and min(l['y1'], l2['y1']) - max(l['y0'], l2['y0']) > 0.5 * (l['y1'] - l['y0'])
                           for p2, l2 in L)]
        own = self.own(q)
        A = [self.place(own[r['instance_id']], L) for r in rows if r['side'] == 'A']
        B = [self.place(own[r['instance_id']], L) for r in rows if r['side'] == 'B']
        if not ors:
            return None, 'no OR line found'
        if len(ors) > 1:
            a = [x for x in A if x is not None]
            b = [x for x in B if x is not None]
            fit = [o for o in ors if (not a or max(a) < o) and (not b or min(b) > o)] or ors
            if len(fit) > 1 and not (a and b):
                return None, f'{len(ors)} OR lines'
            o = fit[0]
        else:
            o = ors[0]
        # what stands above the opening of A (a passage, common parts, a lead line) and what follows B is common to both sides
        common = [r for r in rows if r['side'] == '']
        xs = [x for x in A if x is not None and x < o]
        words = min(xs) if xs else None
        label = self.opening_of_a(L, o)
        a0 = label if how == 'label' and label is not None else words if words is not None else label
        if a0 is None:
            if common:
                return None, 'alternative A not placed'
            a0 = 0
        b1 = None
        if common:
            C = [self.place(own[r['instance_id']], L) for r in common]
            nxt = [x for x in C if x is not None and x > o]
            b1 = min(nxt) if nxt else None
            al = self.leads(L[a0][1])
            if how == 'label' and al and SUCC.get(al[0][0]):
                b1 = next((i for i in range(o + 2, len(L)) if any(t == SUCC[al[0][0]] and abs(x - al[0][1]) <= 7 * S for t, x in self.leads(L[i][1])[:1])), b1)
        po, lo = L[o]
        out = []
        if side == 'B' and o + 1 < len(L):    # "(iii) (a) ... OR (b) ...": (b) gets its "(iii)" back
            (pa, la), (pb, lb) = L[a0], L[o + 1]
            wa, wb = la['ws'], lb['ws'][0]
            if len(wa) > 2 and all(LABEL.match(w[4]) for w in (wa[0], wa[1], wb)) and abs(wb[0] - wa[1][0]) < 6 * S and wb[0] - wa[0][2] > 0:
                self.stamp = (pa, wa[0], pb, int(wb[1] - (wa[1][1] - wa[0][1])))
        for p, a, b in segs:
            g = self.pg[p]
            def cut_at(line, first):
                c, _ = self.cut_above(g, line['y0'], line['y1'], first)
                return c
            if side == 'A':          # drop from the OR line to the end of B
                if self.order[p] < self.order[po]:
                    keep = [(a, b)]
                elif p == po:
                    keep = [(a, cut_at(lo, a))]
                else:
                    keep = []
                if b1 is not None:
                    pn, ln = L[b1]
                    if p == pn:
                        c = cut_at(ln, lo['y1'] if p == po else a)
                        keep.append((c, b))
                    elif self.order[p] > self.order[pn]:
                        keep = [(a, b)]
            else:
                keep = []
                if a0 is not None:
                    pa, la = L[a0]
                    if a0 == 0:
                        pass
                    elif self.order[p] < self.order[pa]:
                        keep = [(a, b)]
                    elif p == pa:
                        keep = [(a, cut_at(la, a))]
                if p == po:
                    y = lo['y1']
                    while y < b and g.rows[y]:
                        y += 1
                    z = y
                    while z < b and not g.rows[z]:
                        z += 1
                    keep.append(((y + z) // 2, b))
                elif self.order[p] > self.order[po]:
                    keep = [(a, b)]
            out += [(p, int(u), int(v)) for u, v in keep if v > u and g.rows[int(u):int(v)].any()]
        return out, ''

    # ---- the picture

    def picture(self, q, segs):
        """one image of the pieces; the printed number is painted out; ink of a neighbour that leans over a cut is painted out,
        ink of the question that leans over it is kept"""
        nums = [self.start[q]] + self.repeat[q]
        parts, sliced = [], 0
        for p, a, b in segs:
            g = self.pg[p]
            im = g.im
            own = (g.cy >= a) & (g.cy < b)
            for pn, w in nums:
                if pn == p:
                    own &= ~((g.cx >= w[0] - 2) & (g.cx <= w[2] + 2) & (g.cy >= w[1] - 3) & (g.cy <= w[3] + 3))
            if q == self.qnos[-1] and own.any() and (p, a, b) == segs[-1]:      # the rule that closes the paper
                low = own & (g.box[:, 0] >= g.box[own, 1].max() - 10)
                up = own & ~low
                if low.any() and (g.box[low, 1] - g.box[low, 0]).max() <= 9 and np.ptp(g.box[low, 2:4]) >= 50 and up.any() and g.box[low, 0].min() - g.box[up, 1].max() >= 8:
                    own = up
            touch = (g.box[:, 1] > a) & (g.box[:, 0] < b)
            ids = np.where(own)[0]
            if not len(ids):
                continue
            y0, y1 = g.box[ids, 0].min(), g.box[ids, 1].max()
            x0, x1 = g.box[ids, 2].min(), g.box[ids, 3].max()
            lean = [i for i in ids if g.box[i, 0] < a or g.box[i, 1] > b]
            sliced += len(lean)
            if lean and (a - y0 > 14 * S or y1 - b > 14 * S):
                # a tall component (two questions joined by one drawing): keep the cut where it is
                y0, y1 = max(y0, a - int(3 * S)), min(y1, b + int(3 * S))
            y0, y1 = max(0, y0 - 1), min(g.H, y1 + 1)
            piece = im[y0:y1].copy()
            lab = g.lab[y0:y1]
            foreign = np.zeros(len(g.box) + 1, bool)
            foreign[1:] = touch & ~own
            out = (np.arange(y0, y1) < a) | (np.arange(y0, y1) >= b)
            foreign_rows = np.zeros(len(g.box) + 1, bool)
            foreign_rows[1:] = ~own
            kill = foreign[lab] | (foreign_rows[lab] & out[:, None])
            kill = ndimage.binary_dilation(kill, iterations=2) & ~np.isin(lab, ids + 1)
            piece[kill] = 255
            if self.stamp and self.stamp[2] == p and y0 <= self.stamp[3] < y1:
                pa, w, _, y = self.stamp
                lab = self.pg[pa].im[int(w[1]):int(w[3]) + 1, int(w[0]):int(w[2]) + 1]
                spot = piece[y - y0:y - y0 + lab.shape[0], int(w[0]):int(w[0]) + lab.shape[1]]
                if spot.shape == lab.shape and spot.min() > 200:
                    spot[:] = lab
                    x0 = min(x0, int(w[0]))
            parts.append((p, y0, y1, x0, x1, piece))
        if not parts:
            return None, None, 0
        x0 = max(0, min(t[3] for t in parts) - 6)
        x1 = min(self.pg[parts[0][0]].W, max(t[4] for t in parts) + 6)
        gap = int(4 * S)
        rows, boxes = [], []
        for i, (p, y0, y1, _, _, piece) in enumerate(parts):
            if i:
                rows.append(np.full((gap, x1 - x0), 255, np.uint8))
            pc = piece[:, x0:x1]
            if pc.shape[1] < x1 - x0:
                pc = np.hstack([pc, np.full((pc.shape[0], x1 - x0 - pc.shape[1]), 255, np.uint8)])
            rows.append(pc)
            boxes.append(f'p{p}:({x0},{y0},{x1},{y1})')
        img = np.vstack([np.full((6, x1 - x0), 255, np.uint8)] + rows + [np.full((6, x1 - x0), 255, np.uint8)])
        return img, boxes, sliced

    # ---- the check

    def look(self, q, side, ws, more=()):
        """compare the words ws with the vault's rows -> (share, words asked, problems, notes)"""
        rows = [r for r in self.byq[q] if side == '' or r['side'] in ('', side)]
        own, text = self.own(q), letters(ws)
        seq = [t for w in ws for t in tokens(w[4])]
        near = {}

        def inside(t):                               # OCR may misread one letter of a long word
            if t not in near:
                near[t] = t in text or (len(t) >= 5 and bool(difflib.get_close_matches(t, seq, 1, 0.8)))
            return near[t]
        seen = max(sum(bool(CHOICE.match(w[4])) for w in x) for x in (ws, more))
        num = den = want = 0
        drawn, bad, note = [], [], []
        for r in rows:
            a, opts = tokens(r['stem']), r['options'] or ''
            num, den = num + sum(map(inside, a)), den + len(a)
            if not opts or re.search(r'Both\s+\(?(Assertion|A)\b', opts):         # the four answers of Assertion-Reason stand elsewhere
                continue
            b, n = tokens(opts), len(re.split(r'\s\|\s', opts))
            k = sum(map(inside, b))
            want += n
            if b and k / len(b) < 0.6:
                drawn.append((k, len(b)))                                       # described by the miner, drawn by the board
            else:
                num, den = num + k, den + len(b)
        if want and seen < 0.7 * want:
            bad.append(f'only {seen} of {want} options')
            num, den = num + sum(k for k, _ in drawn), den + sum(n for _, n in drawn)
        elif drawn:
            note.append('options are drawn')
        share = num / den if den else 1.0
        if share < MINSHARE:
            bad.append(f'only {share:.0%} of {den} words')
        at = {}
        for r in self.byq[q]:
            t = own[r['instance_id']]
            if len(t) < 4:
                continue
            sh, i = align(t, seq)
            if r in rows:
                if sh < 0.6:
                    bad.append(f'part {r["side"]}{r["part"]} not found')
                elif any(i == j and sh <= matched(t, u) + 0.1 and matched(t, u) < 0.9 for j, u in at.values()):
                    bad.append(f'part {r["side"]}{r["part"]} not found at a place of its own')
                else:
                    at[r['instance_id']] = (i, t)
        for r in self.byq[q]:
            t = own[r['instance_id']]
            if r not in rows and len(t) >= 5:
                sh, i = align(t, seq)
                have = tokens(self.passage(q)) + [x for o in rows for x in tokens(o['stem'])]
                if sh >= 0.8 and sh > matched(t, have) + 0.2 and all(abs(i - j) > 2 for j, _ in at.values()):
                    bad.append('the other alternative inside')
        ps = [t for t in tokens(self.passage(q)) if len(t) > 4] if side != 'B' or any(r['side'] == '' for r in rows) else []
        if ps and sum(map(inside, ps)) / len(ps) < 0.35:
            bad.append(f'only {sum(map(inside, ps)) / len(ps):.0%} of the case passage')
        return share, den, bad, note

    def check(self, q, side, segs, img):
        rows = [r for r in self.byq[q] if side == '' or r['side'] in ('', side)]
        L = self.seg_lines(segs)
        ws = [w for p, l in L for w in l['ws']]
        text = letters(ws)
        share, n, bad, note = self.look(q, side, ws)
        if bad or (n == 0 and self.outline):         # second look: the finished picture read by OCR
            buf = Image.fromarray(np.pad(img, 20, constant_values=255))
            b = io.BytesIO()
            buf.resize((int(buf.width * 1.5), int(buf.height * 1.5)), Image.LANCZOS).save(b, 'png')
            b = b.getvalue()
            s2, n, bad2, note2 = self.look(q, side, ocr_words(b), ocr_words(b, psm=11) if any('options' in x for x in bad) else ())
            if len(bad2) < len(bad) or (len(bad2) == len(bad) and s2 > share):
                share, bad, note = s2, bad2, note2 + ['words read by OCR']
        nx = [x for x in self.qnos if x > q]
        if nx:
            ask = [t for r in sorted(self.byq[nx[0]], key=lambda r: (r['side'], r['part']))[:1] for t in tokens(r['stem'])][:6]
            own = ''.join(tokens(' '.join(r['stem'] for r in rows)))
            if len(ask) >= 4 and ''.join(ask) in text and ''.join(ask) not in own:
                bad.append('next question inside')
        if any(DEVA.search(w[4]) for w in ws):
            bad.append('Hindi inside')
        for p, l in L:
            al = [t for w in l['ws'] for t in re.findall(r'[a-z]{3,}', w[4].lower())]
            b, c = self.pg[p].box, (l['y0'] + l['y1']) / 2
            if ((b[:, 0] < c) & (b[:, 1] > c) & (b[:, 1] - b[:, 0] > 60) & (b[:, 3] - b[:, 2] > 60)).any():
                continue                         # words inside a picture or a table
            if len(al) >= 4 and l['x1'] - l['x0'] > 0.4 * self.pg[p].W and sum(t in self.vocab for t in al) / len(al) < 0.35:
                bad.append('a line that is not English')
                break
        if re.search(r'P\.?T\.?O\.|General Instructions', ' '.join(w[4] for w in ws)) or any(HEADING.search(l['t']) for p, l in L):
            bad.append('page or section matter inside')
        if any(r['has_figure'] == 'y' for r in rows) and not self.drawing(segs):
            bad.append('the vault records a figure, no drawing found')
        if q in self.guessed:
            note.append('number not read, placed by its mark or words')
        if not n:
            note.append('no words to check')
        return share, bad, note

    def drawing(self, segs):
        """ink that is no letter: a component wider than 60 px or higher than 45 px, or the upright stroke of a bond"""
        for p, a, b in segs:
            g = self.pg[p]
            m = (g.cy >= a) & (g.cy < b)
            h, w = g.box[m, 1] - g.box[m, 0], g.box[m, 3] - g.box[m, 2]
            if ((h > 45) | (w > 60) | ((w <= 4) & (h >= 13))).any():
                return True
        return False

    def crop(self, q, side):
        fid = f'QN-{self.pid}-Q{q:02d}{side}'
        r = {'figure_id': fid, 'sub': self.sub, 'paper_id': self.pid, 'q_no': str(q), 'side': side, 'file sha256': self.sha, 'page': '',
             'crop box': '', 'date': datetime.date.today().isoformat(), 'share': '', 'ok': 'n', 'note': '', 'img': None}
        if q not in self.byq:
            r['note'] = 'not in the vault'
            return r
        if q not in self.start:
            r['note'] = 'number not found on the page'
            return r
        self.stamp = None
        segs, end = self.region(q)
        if side:
            if not {'A', 'B'} <= {x['side'] for x in self.byq[q]}:
                r['note'] = 'the vault records no alternative ' + side
                return r
            whole, tried = segs, []
            for how in ('label', 'words'):
                self.stamp = None
                segs, why = self.split(q, whole, side, how)
                if not segs or segs in [t[0] for t in tried]:
                    continue
                img, boxes, _ = self.picture(q, segs)
                if img is not None:
                    tried.append((segs, img, boxes) + self.check(q, side, segs, img))
                    if not tried[-1][4]:
                        break
            if not tried:
                r['note'] = why or 'empty'
                return r
            segs, img, boxes, share, bad, note = min(tried, key=lambda t: len(t[4]))
        else:
            img, boxes, _ = self.picture(q, segs)
            if img is None:
                r['note'] = 'empty'
                return r
            share, bad, note = self.check(q, side, segs, img)
        pp = list(dict.fromkeys(p for p, _, _ in segs))
        if len(pp) > 3:
            bad.append(f'runs over {len(pp)} pages')
        r.update({'page': ' '.join(map(str, pp)), 'crop box': ' + '.join(boxes), 'share': f'{share:.2f}', 'ok': 'n' if bad else 'y',
                  'note': '; '.join(bad + note), 'img': img})
        return r


# ------------------------------------------------------------------ jobs

def tidy(img):
    """a crop without what the next question has left at its foot: the upper limit of an integral, the top of a fraction with its bar, a speck of a letter
    (small, far below the last line, not an option or a label); the picture keeps its margin of white"""
    k = 25.4 / DPI; img = img.copy()
    for _ in range(3):
        ink = (img < 140).any(1); e = np.flatnonzero(np.diff(np.r_[False, ink, False].astype(int))); L = []
        for x in zip(e[::2], e[1::2]):
            if L and (x[0] - L[-1][1]) * k < 1.2:
                L[-1][1] = x[1]
            else:
                L.append(list(x))
        if len(L) < 2:
            return img
        (a, b), above = L[-1], L[-2][1]; z = img[a:b] < 140; c = np.flatnonzero(z.any(0)); gap = (a - above) * k; wide = (c[-1] - c[0] + 1) * k; ink = z.sum()
        g = np.split(c, np.flatnonzero(np.diff(c) > 3 / k) + 1); last = z[-3:].any(0)        # its groups of letters; the rows at its very foot
        bars = (b - a) * k < 3.2 and all((x[-1] - x[0]) * k < 4 and last[x[0]:x[-1] + 1].mean() > .8 for x in g)
        if not (ink < 25 and gap > 1.5 or gap > 7 and (wide <= 4 or bars)):
            return img
        img = np.vstack([img[:above], np.full((min(6, img.shape[0] - above), img.shape[1]), 255, img.dtype)])
    return img


def save_png(img, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    img = tidy(img) if os.path.basename(path).startswith(('QN-', 'failed-QN-')) else img
    lv = 7
    a = np.round(img.astype(float) / 255 * lv).astype(np.uint8)
    im = Image.fromarray(a, 'P')
    im.putpalette([int(round(i / lv * 255)) for i in range(lv + 1) for _ in range(3)])
    tmp = f'{path}.{os.getpid()}.tmp'
    im.save(tmp, 'PNG', optimize=True, bits=4)
    os.replace(tmp, path)


_V = {}


def vault(sub):
    if sub not in _V:
        from milib import Vault
        v = Vault(sub)
        voc = set()
        by = collections.defaultdict(list)
        for r in v.I:
            by[r['paper_id']].append(r)
            voc |= set(re.findall(r'[a-z]{3,}', (r['stem'] + ' ' + (r['options'] or '')).lower()))
        for c in v.cases.values():
            voc |= set(re.findall(r'[a-z]{3,}', (c['context'] or '').lower()))
        _V[sub] = (v, by, voc)
    return _V[sub]


# cuts set by hand where a reader found the finding too tight: page and box in pixels at 200 dpi
BY_HAND = {
    'QN-2025-6511-Q11': [(7, 240, 1224, 1455, 1549)],                      # without the full stop of the question's number
    'QN-2025-6511-Q24': [(13, 255, 1384, 1453, 1492)],                     # the raised figures of its first line
    'QN-2025-6511-Q38': [(23, 253, 280, 1528, 1657)],                      # the upper half of the picture beside the passage
}


def by_hand(r, path, boxes):
    """the crop of a hand-set box, laid out as Paper.crop does: six white rows, the box, six white rows"""
    d, parts = pymupdf.open(path), []
    for p, x0, y0, x1, y1 in boxes:
        m = d[p - 1].get_pixmap(dpi=200, colorspace=pymupdf.csGRAY); a = np.frombuffer(m.samples, np.uint8).reshape(m.height, m.stride)[y0:y1, x0:x1].copy(); a[a >= 250] = 255
        parts += [np.full((int(4 * 200 / 72), x1 - x0), 255, np.uint8)] * bool(parts) + [a]
    r.update(img=np.vstack([np.full((6, parts[0].shape[1]), 255, np.uint8)] + parts + [np.full((6, parts[0].shape[1]), 255, np.uint8)]), ok='y', note='box set by hand')
    r['crop box'] = '; '.join(f'p{p}:({x0},{y0},{x1},{y1})' for p, x0, y0, x1, y1 in boxes)
    return r


def do_paper(a):
    sub, pid, path, rows, voc, cases, jobs, out = a
    res = []
    try:
        P = Paper(sub, pid, path, rows, voc, cases)
    except Exception as e:                                       # one damaged file must not stop the batch
        return [{'figure_id': f'QN-{pid}-Q{q:02d}{s}', 'sub': sub, 'paper_id': pid, 'q_no': str(q), 'side': s, 'file sha256': '', 'page': '',
                 'crop box': '', 'date': datetime.date.today().isoformat(), 'share': '', 'ok': 'n',
                 'note': f'paper not readable: {type(e).__name__} {e}', 'path': ''} for q, s in jobs]
    for q, s in jobs:
        try:
            r = P.crop(q, s); hand = BY_HAND.get(r['figure_id']); r = by_hand(r, path, hand) if hand else r
        except Exception as e:
            r = {'figure_id': f'QN-{pid}-Q{q:02d}{s}', 'sub': sub, 'paper_id': pid, 'q_no': str(q), 'side': s, 'file sha256': P.sha, 'page': '',
                 'crop box': '', 'date': datetime.date.today().isoformat(), 'share': '', 'ok': 'n', 'note': f'error: {type(e).__name__} {e}'}
        img = r.pop('img', None)
        r['path'] = ''
        if img is not None:
            r['path'] = os.path.join(out, sub, ('' if r['ok'] == 'y' else 'failed-') + r['figure_id'] + '.png')
            save_png(img, r['path'])
        res.append(r)
    return res


def read_log():
    if not os.path.exists(LOG):
        return {}
    with open(LOG, newline='', encoding='utf-8') as f:
        return {r['figure_id']: r for r in csv.DictReader(f)}


def write_log(rows):
    """add or replace rows; the whole file is written new, so a stopped run leaves a good log"""
    os.makedirs(WORK, exist_ok=True)
    with open(LOG + '.lock', 'w') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        have = read_log()
        for r in rows:
            have[r['figure_id']] = {c: r.get(c, '') for c in LOG_COLS}
        tmp = f'{LOG}.{os.getpid()}'
        with open(tmp, 'w', newline='', encoding='utf-8') as f:
            w = csv.DictWriter(f, LOG_COLS)
            w.writeheader()
            for k in sorted(have):
                w.writerow(have[k])
        os.replace(tmp, LOG)


def make(jobs, out, procs=3, until=None):
    """crop the jobs [(sub, pid, q, side)] into <out>/<SUB>/; -> {figure_id: row}"""
    index = load_index()
    groups, res = collections.defaultdict(list), {}
    for sub, pid, q, s in dict.fromkeys(jobs):
        groups[(sub, pid)].append((q, s))
    args = []
    for (sub, pid), js in sorted(groups.items()):
        path = index.get(sub, {}).get(pid)
        if not path:
            for q, s in js:
                f = f'QN-{pid}-Q{q:02d}{s}'
                res[f] = {'figure_id': f, 'sub': sub, 'paper_id': pid, 'q_no': str(q), 'side': s, 'ok': 'n', 'path': '',
                          'date': datetime.date.today().isoformat(), 'note': 'no PDF of this paper here'}
                write_log([res[f]])
            continue
        v, by, voc = vault(sub)
        args.append((sub, pid, path, by[pid], voc, {k: c for k, c in v.cases.items() if c['paper_id'] == pid}, js, out))
    if len(args) <= 1 or procs <= 1:
        for a in args:
            rows = do_paper(a)
            write_log(rows)
            res.update((r['figure_id'], r) for r in rows)
    else:
        from multiprocessing import Pool
        with Pool(min(procs, len(args))) as pool:
            it = pool.imap_unordered(do_paper, args)
            for rows in it:
                write_log(rows)
                res.update((r['figure_id'], r) for r in rows)
                if until and time.time() > until:
                    pool.terminate()
                    break
    return res


def norm_job(j):
    m = re.match(r'^Q?0*(\d+)([AB]?)$', str(j['q_no']))
    if not m:
        raise ValueError(f'q_no {j["q_no"]!r}')
    return j['sub'], j['paper_id'], int(m.group(1)), (j.get('side') or m.group(2) or '').upper()


def crop_many(jobs, procs=3, redo=False):
    """jobs: [{'sub','paper_id','q_no','side'}] -> one dict per job, in order: figure_id, path (in figures/<SUB>/), ok ('y'/'n'),
    share, page, 'crop box', 'file sha256', note. A crop that is ready in work/crops/ready is copied, any other is made now.
    A failed crop is never written to figures/; its picture (if any) is in work/crops/ready/<SUB>/failed-*.png, to look at.
    A file of the same name in figures/ that this tool did not write (cut and checked by hand earlier) is kept as it is."""
    keys = [norm_job(j) for j in jobs]
    log = read_log()
    todo = []
    for sub, pid, q, s in keys:
        f = f'QN-{pid}-Q{q:02d}{s}'
        if redo or f not in log or (log[f]['ok'] == 'y' and not os.path.exists(os.path.join(READY, sub, f + '.png'))):
            todo.append((sub, pid, q, s))
    if todo:
        make(todo, READY, procs)
        log = read_log()
    out = []
    ours = os.path.join(WORK, 'copied.json')
    copied = json.load(open(ours)) if os.path.exists(ours) else {}
    for sub, pid, q, s in keys:
        f = f'QN-{pid}-Q{q:02d}{s}'
        r = dict(log.get(f) or {'figure_id': f, 'ok': 'n', 'note': 'not made'})
        r.update({'sub': sub, 'paper_id': pid, 'q_no': str(q), 'side': s, 'path': ''})
        if r['ok'] == 'y':
            dst = os.path.join(FIGURES, sub, f + '.png')
            src = os.path.join(READY, sub, f + '.png')
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            if os.path.exists(dst) and sha_of(dst) not in (copied.get(f), sha_of(src)):
                r['note'] = '; '.join(x for x in (r['note'], 'an earlier file of this name in figures/ is kept') if x)
            else:
                shutil.copyfile(src, dst)
                copied[f] = sha_of(dst)
            r['path'] = dst
        out.append(r)
    with open(ours + '.tmp', 'w') as f:
        json.dump(copied, f)
    os.replace(ours + '.tmp', ours)
    return out


def needed(sub, year=None, kinds=('MAIN', 'COMPT')):
    """every question of a regular paper 2023-2026 that cannot be typeset: has_figure, a case, or '...' in a stem; with its sides"""
    from milib import kind
    _, by, _ = vault(sub)
    out = []
    for pid in sorted(by):
        rs = by[pid]
        if kind(rs[0]) not in kinds or not '2023' <= rs[0]['year'] <= '2026' or (year and rs[0]['year'] != str(year)):
            continue
        qs = collections.defaultdict(list)
        for r in rs:
            qs[int(r['q_no'])].append(r)
        for q in sorted(qs):
            if any(r['has_figure'] == 'y' or r['case_id'] or '...' in r['stem'] or '\u2026' in r['stem'] for r in qs[q]):
                sides = {r['side'] for r in qs[q]}
                out += [(sub, pid, q, s) for s in ([''] + (['A', 'B'] if {'A', 'B'} <= sides else []))]
    return out


def report():
    from milib import kind
    log = read_log()
    tab, why = collections.defaultdict(collections.Counter), collections.Counter()
    for sub in SUBS:
        _, by, _ = vault(sub)
        for f, r in log.items():
            m = re.match(r'QN-(.+)-Q(\d+)([AB]?)$', f)
            if not m or m.group(1) not in by:
                continue
            x = by[m.group(1)][0]
            tab[(sub, x['year'], kind(x))][r['ok']] += 1
            if r['ok'] != 'y':
                why[re.sub(r'\d+', '#', r['note'].split(';')[0])[:70]] += 1
    for k in sorted(tab):
        print(*k, 'ok', tab[k]['y'], 'failed', tab[k]['n'])
    for sub in SUBS:
        y, n = (sum(c[z] for k, c in tab.items() if k[0] == sub) for z in 'yn')
        print(sub, 'ok', y, 'failed', n)
    print('why they failed:')
    for w, c in why.most_common():
        print(f'  {c:4d}  {w}')


def main(a):
    if not a:
        raise SystemExit(__doc__)
    if a[0] == 'index':
        build_index()
    elif a[0] == 'crop':
        with open(a[1], encoding='utf-8') as f:
            jobs = json.load(f)
        rs = crop_many(jobs, redo='--redo' in a)
        for r in rs:
            print(r['figure_id'], 'ok' if r['ok'] == 'y' else 'FAILED', r.get('share', ''), r.get('note', ''))
        print(f"{sum(r['ok'] == 'y' for r in rs)} of {len(rs)} crops ready in figures/")
    elif a[0] == 'all':
        subs = [x for x in a[1:] if x in SUBS] or list(SUBS)
        year = next((x for x in a[1:] if re.fullmatch(r'20\d\d', x)), None)
        mins = float(a[a.index('--minutes') + 1]) if '--minutes' in a else 0
        log = read_log()
        for sub in subs:
            jobs = [j for j in needed(sub, year, ('MAIN',) if '--main' in a else ('MAIN', 'COMPT')) if '--redo' in a or f'QN-{j[1]}-Q{j[2]:02d}{j[3]}' not in log]
            t = time.time()
            res = make(jobs, READY, until=t + 60 * mins if mins else None)
            print(f"{sub} {year or 'all years'}: {len(res)} of {len(jobs)} jobs done in {time.time() - t:.0f} s, "
                  f"{sum(r['ok'] == 'y' for r in res.values())} ok", flush=True)
    elif a[0] == 'report':
        report()
    else:
        raise SystemExit(__doc__)


if __name__ == '__main__':
    main(sys.argv[1:])
