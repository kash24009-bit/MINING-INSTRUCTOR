#!/usr/bin/env python3
"""schemecrop.py - the board's own drawings, cut out of its marking schemes for the answer keys.

A key typesets every scheme line from the vault, but where the board DREW its answer (graph, ray diagram, circuit, organic
structure, reaction scheme) the vault only describes the drawing. This tool cuts the drawing itself.

  python3 -I instructor/tools/schemecrop.py index                   find every PDF (also inside the zips), match it to the
                                                                    vault's FILES.csv by sha256 -> work/schemes/index.json
  python3 -I instructor/tools/schemecrop.py need <SUB> [bank|papers]        how many uids need a picture
  python3 -I instructor/tools/schemecrop.py cut <SUB> [bank|papers] [--redo] [uid ...]   cut what is not cut yet
  python3 -I instructor/tools/schemecrop.py sheets <SUB> [bank|papers]      contact sheets to look at, work/schemes/sheets/
  python3 -I instructor/tools/schemecrop.py report                  counts from the log
  from schemecrop import scheme_pictures
  scheme_pictures(sub, uids, redo=False) -> {uid: [dict(path, page, width_mm, height_mm, ok, note, ...)]}

bank   = column scheme_uids of instructor/predictions/2027/bank-<subject>.csv
papers = the `sides` of work/predict/<SUB>-<A|B|C>.json; after a new draw run `cut <SUB> papers` again: only what is new is cut
"""
import collections
import csv
import fcntl
import glob
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path[:0] = [os.path.join(ROOT, 'tools'), HERE]

import numpy as np                      # noqa: E402
import pymupdf                          # noqa: E402
from PIL import Image                   # noqa: E402
from scipy import ndimage               # noqa: E402

import crops                            # noqa: E402  (sha_of, unpack, ocr_words: the question papers' way)
from milib import Vault, load_table, read_csv  # noqa: E402

WORK = os.path.join(ROOT, 'work', 'schemes')
INDEX = os.path.join(WORK, 'index.json')
LOG = os.path.join(WORK, 'log.csv')
OCR = os.path.join(WORK, 'ocr')
SHEETS = os.path.join(WORK, 'sheets')
FIGURES = os.path.join(ROOT, 'figures')
SOURCES = crops.SOURCES + ['/home/user/phy-maths-*']
SUBS = ('PHY', 'CHE', 'MAT')
NAME = {'PHY': 'physics', 'CHE': 'chemistry', 'MAT': 'maths'}
LOG_COLS = ['uid', 'k', 'page', 'box', 'ok', 'note', 'path', 'width_mm', 'height_mm', 'lines', 'same_as', 'file sha256']

DPI = 300
S = DPI / 72                            # pixels per printed point
DARK = 170                              # darker than this is ink
MM = 25.4 / DPI


# ------------------------------------------------------------------ which lines speak of a drawing

_T = (r"(?:(?:ray|circuit|phasor|energy[- ]band|labell?ed|schematic|vector|block|neat|rough|hand-?drawn|line|tree|sign|rectangle|resonance)\s+)*"
      r"(?:figures?|figs?\.?|diagrams?|graphs?|plots?|pictures?|drawings?|sketch(?:es)?|wave\s?forms?|flow\s?charts?)")
_B = r"(?:\s*(?:on p\d+|[(\[][^()\[\]]*[)\]]|i{1,3}\.?|\d))*"
DRAWN = {
    'PHY': [r"\b" + _T + _B + r"\s*:", r"[(\[]\s*(?:an? |the |one |two |three |its )?" + _T + r"\b[^)\]]{12,}", r"\bhand-?drawn\b", r"\bpasted\b",
            r"\bcircuit (?:redrawn )?with (?:currents? |the currents? )?i_\d", r"\bthree equivalent drawings\b", r"\bgraph beside\b"],
    'MAT': [r"\b" + _T + _B + r"\s*:", r"[(\[][^)\]]*\b(?:figure|graph|diagram|sketch|number line)\b[^)\]]*\b(?:printed|beside|drawn|above|below|of|with|shows)\b",
            r"[(\[][^)\]]{8,}\bdrawn beside\b", r"\[(?:\w+ )?(?:figure|graph|diagram|number line)\b", r"\bhand-?drawn\b"],
    'CHE': [r"\bdrawn\b", r"\bpasted\b", r"\bdrawings?\b", r"\bflowchart\b", r"\bstructures? drawn\b", r"\b" + _T + _B + r"\s*:", r"\bpictures?\b"],
}
NOTDRAWN = [r"\bno (?:band |ray |circuit )?(?:figure|diagram|graph|drawing|picture|structure)s? (?:is |are |was )?(?:drawn|printed|given|shown)", r"prints? no (?:graph|figure|diagram)",
            r"\bthe (?:diagram|figure|graph)(?:'s)? (?:labels?|names?|calls?)\b", r"\bnot drawn\b", r"\bas drawn\b"]
DRAWN = {k: [re.compile(x, re.I) for x in v] for k, v in DRAWN.items()}
NOTDRAWN = [re.compile(x, re.I) for x in NOTDRAWN]
KINDS = ('diagram', 'graph')


def speaks(sub, text):
    t = text or ''
    for n in NOTDRAWN:
        t = n.sub(' ', t)
    return any(x.search(t) for x in DRAWN[sub])


def is_drawn(sub, l):
    """'y' the line itself is or holds a drawing, 'alt' only its accepted alternative is one, '' neither"""
    if l['step_kind'] in KINDS or speaks(sub, l['step_text']):
        return 'y'
    return 'alt' if speaks('PHY' if sub == 'MAT' else sub, l.get('alt_accepted')) and re.search(r'alternativ|\bor\b', l['alt_accepted'], re.I) else ''


_V = {}


def vault(sub):
    if sub not in _V:
        _V[sub] = Vault(sub)
    return _V[sub]


def bank_uids(sub):
    return list(dict.fromkeys(u for r in read_csv(os.path.join(ROOT, 'instructor', 'predictions', '2027', f'bank-{NAME[sub]}.csv')) for u in r['scheme_uids'].split()))


def paper_uids(sub):
    out = []
    for a in 'ABC':
        fn = os.path.join(ROOT, 'work', 'predict', f'{sub}-{a}.json')
        if os.path.exists(fn):
            with open(fn, encoding='utf-8') as f:
                out += [u for p in json.load(f)['places'] for us in p['sides'].values() for u in us]
    return list(dict.fromkeys(out))


def shown(sub, u):
    """(uid of the row whose scheme lines are shown for u, its lines)"""
    v = vault(sub)
    st, how = v.scheme(v.by[u])
    return (u if how == 'own' else v.family(v.by[u]) if how == 'origin' else u), st


def needs(sub, uids):
    """{uid: [its lines that speak of a drawing]} in the order given"""
    out = {}
    for u in uids:
        ls = [l for l in shown(sub, u)[1] if is_drawn(sub, l)]
        if ls:
            out[u] = ls
    return out


# ------------------------------------------------------------------ index

def build_index(say=True):
    pdfs, zips = [], []
    for d in sorted({d for g in SOURCES for d in glob.glob(g) if os.path.isdir(d)}):
        for root, ds, fs in os.walk(d):
            ds[:] = [x for x in ds if x != '.git']
            for f in fs:
                (pdfs if f.lower().endswith('.pdf') else zips if f.lower().endswith('.zip') else []).append(os.path.join(root, f))
    for z in sorted(zips):
        try:
            pdfs += crops.unpack(z)
        except Exception as e:
            print('not readable:', os.path.basename(z), type(e).__name__, e)
    by = {}
    for p in sorted(set(pdfs)):
        by.setdefault(crops.sha_of(p), p)
    index = {}
    for sub in SUBS:
        index[sub], miss = {}, []
        for f in load_table(sub, 'l1/FILES.csv'):
            if 'MS' in f['kind']:
                if f['sha256'] in by:
                    index[sub][f['file_id']] = by[f['sha256']]
                else:
                    miss.append(f"{f['year']} {f['exam']} {f['paper_code']} {f['name']}")
        if say:
            print(f'{sub}: {len(index[sub])} marking schemes found, {len(miss)} not here')
            for m in miss:
                print('    ', m)
    os.makedirs(WORK, exist_ok=True)
    with open(INDEX, 'w', encoding='utf-8') as f:
        json.dump(index, f, indent=1)
    return index


_I = {}


def index():
    if not _I:
        if os.path.exists(INDEX):
            with open(INDEX, encoding='utf-8') as f:
                _I.update(json.load(f))
        if not _I or any(not os.path.exists(p) for m in _I.values() for p in m.values()):
            _I.clear()
            _I.update(build_index(say=False))
    return _I


# ------------------------------------------------------------------ a page of a scheme

def runs(a, L):
    """the pixels of a that lie in a horizontal run of at least L pixels (3% of a run may be missing)"""
    H, W = a.shape
    if L >= W:
        return np.zeros_like(a)
    cs = np.zeros((H, W + 1), np.int32)
    np.cumsum(a, 1, out=cs[:, 1:])
    ys, xs = np.where(cs[:, L:] - cs[:, :-L] >= 0.97 * L)
    d = np.zeros((H, W + 1), np.int32)
    np.add.at(d, (ys, xs), 1)
    np.add.at(d, (ys, xs + L), -1)
    return (np.cumsum(d, 1)[:, :-1] > 0) & a


NUM = re.compile(r'^(?:Q\s*\.?\s*(?:No\.?)?)?\s*(\d{1,2})\s*[.):]*\s*(?:\(?\s*[A-Da-d]\s*\)?\s*\.?)?$')
LAB = re.compile(r'^[(\[]?(i{1,3}|iv|v|vi{0,3}|ix|x|I{1,3}|IV|V|[a-hA-H]|\d)[)\].:]+$')


class Page:
    """One page at 300 dpi; every x and y in pixels."""

    def __init__(self, doc, p, sha):
        pg = doc[p - 1]
        self.n = p
        pm = pg.get_pixmap(dpi=DPI, colorspace=pymupdf.csGRAY)
        self.im = np.frombuffer(pm.samples, np.uint8).reshape(pm.height, pm.stride)[:, :pm.width].copy()
        self.H, self.W = self.im.shape
        ws = [[w[0] * S, w[1] * S, w[2] * S, w[3] * S, w[4]] for w in pg.get_text('words') if w[4].strip()]
        big = [i for i in pg.get_image_info() if (i['bbox'][2] - i['bbox'][0]) * (i['bbox'][3] - i['bbox'][1]) > 0.55 * pg.rect.width * pg.rect.height]
        self.scan = sum(len(re.findall('[A-Za-z]', w[4])) for w in ws) < 120 and bool(big)
        if self.scan:
            ws = [[a * S for a in w[:4]] + [w[4]] for w in self.ocr(pg, sha)]
        self.imgs = []
        if not self.scan:
            for i in pg.get_image_info():
                b = i['bbox']
                x0, y0, x1, y1 = max(0, int(b[0] * S)), max(0, int(b[1] * S)), min(self.W, int(np.ceil(b[2] * S))), min(self.H, int(np.ceil(b[3] * S)))
                if x1 - x0 > 3 and y1 - y0 > 3 and (x1 - x0) * (y1 - y0) < 0.55 * self.W * self.H:
                    self.imgs.append((x0, y0, x1, y1))
        self.ink = self.im < DARK
        self.table()
        self.components(ws)

    def ocr(self, pg, sha):
        fn = os.path.join(OCR, f'{sha[:12]}-p{self.n:02d}.json')
        if os.path.exists(fn):
            with open(fn) as f:
                return json.load(f)
        os.makedirs(OCR, exist_ok=True)
        ws = crops.ocr_words(pg.get_pixmap(dpi=300, colorspace=pymupdf.csGRAY).tobytes('png'))
        with open(fn, 'w') as f:
            json.dump(ws, f)
        return ws

    def table(self):
        """the rules of the scheme's table: its columns, its rows, and a mask to paint them out"""
        ver = runs(self.ink.T, int(0.07 * self.H)).T
        tot = ver.sum(0)
        xs = [x for x in range(self.W) if tot[x] > 0.07 * self.H]
        g = []
        for x in xs:
            if g and x - g[-1][-1] <= 5:
                g[-1].append(x)
            else:
                g.append([x])
        g = [(x[0], x[-1], int(ver[:, x[0]:x[-1] + 1].any(1).sum())) for x in g if x[-1] - x[0] < 14]
        mx = max([t[2] for t in g], default=0)
        cols = [t for t in g if t[2] >= 0.75 * mx]
        self.x0, self.x1 = int(0.12 * self.W), int(0.82 * self.W)
        self.top, self.bot = int(0.03 * self.H), int(0.95 * self.H)
        self.cols = []
        if len(cols) >= 2 and mx > 0.12 * self.H:
            self.cols = [(a + b) // 2 for a, b, _ in cols]
            gap = [b - a for a, b in zip(self.cols, self.cols[1:])]
            i = int(np.argmax(gap))
            self.x0, self.x1 = cols[i][1] + 1, cols[i + 1][0]
            rows = ver[:, cols[i][0]:cols[i][1] + 1].any(1) | ver[:, cols[i + 1][0]:cols[i + 1][1] + 1].any(1)
            ys = np.where(rows)[0]
            self.top, self.bot = int(ys[0]), int(ys[-1])
        hor = runs(self.ink, max(60, int(0.9 * (self.x1 - self.x0))))
        full = hor[:, self.x0:self.x1].sum(1) > 0.88 * (self.x1 - self.x0)
        self.rows = []
        for y in np.where(full)[0]:
            if self.rows and y - self.rows[-1][1] <= 3:
                self.rows[-1][1] = int(y)
            else:
                self.rows.append([int(y), int(y)])
        self.rule = np.zeros_like(self.ink)
        for a, b in self.rows:
            if b - a < 14:
                self.rule[max(0, a - 1):b + 2] |= self.ink[max(0, a - 1):b + 2] & ndimage.binary_dilation(hor[max(0, a - 1):b + 2], iterations=1)
        for a, b, _ in cols:
            self.rule[:, max(0, a - 1):b + 2] |= self.ink[:, max(0, a - 1):b + 2] & ndimage.binary_dilation(ver[:, max(0, a - 1):b + 2], iterations=1)

    def components(self, ws):
        """components of ink in the value column, each given to a printed word, to an image or to neither (a stroke)"""
        ink = self.ink & ~self.rule
        ink[:, :max(0, self.x0 - 1)] = False
        ink[:, self.x1 + 1:] = False
        ink[:max(0, self.top)] = False
        ink[self.bot:] = False
        self.lab, n = ndimage.label(ink, structure=np.ones((3, 3)))
        ob = ndimage.find_objects(self.lab)
        self.box = np.array([(o[1].start, o[0].start, o[1].stop, o[0].stop) for o in ob], dtype=int).reshape(-1, 4)     # x0 y0 x1 y1
        self.area = np.bincount(self.lab.ravel(), minlength=n + 1)[1:]
        self.cx, self.cy = (self.box[:, 0] + self.box[:, 2]) / 2, (self.box[:, 1] + self.box[:, 3]) / 2
        self.w, self.h = self.box[:, 2] - self.box[:, 0], self.box[:, 3] - self.box[:, 1]
        own = np.full(n, -1)                          # index of the word a component belongs to
        self.left = [w for w in ws if (w[0] + w[2]) / 2 < self.x0 and self.top - 4 <= (w[1] + w[3]) / 2 <= self.bot + 4]
        self.right = [w for w in ws if (w[0] + w[2]) / 2 > self.x1 and self.top - 4 <= (w[1] + w[3]) / 2 <= self.bot + 4]
        self.words = []
        for w in ws:
            x0, y0, x1, y1, t = w
            if not (self.x0 - 4 <= (x0 + x1) / 2 <= self.x1 + 4 and self.top - 4 <= (y0 + y1) / 2 <= self.bot + 4):
                continue
            m = (self.cx >= x0 - 3) & (self.cx <= x1 + 3) & (self.cy >= y0 - 2) & (self.cy <= y1 + 2) & (self.h <= 1.3 * (y1 - y0) + 6) & (self.w <= 1.25 * (x1 - x0) + 10)
            ids = np.where(m & (own < 0))[0]
            if self.scan and len(ids) == 0:
                continue
            k = len(self.words)
            if len(ids):
                b = self.box[ids]
                self.words.append([int(b[:, 0].min()), int(b[:, 1].min()), int(b[:, 2].max()), int(b[:, 3].max()), t])
                own[ids] = k
        self.own = own
        img = np.full(n, -1)
        for i, (x0, y0, x1, y1) in enumerate(self.imgs):
            img[(self.cx >= x0 - 2) & (self.cx <= x1 + 2) & (self.cy >= y0 - 2) & (self.cy <= y1 + 2) & (own < 0)] = i
        self.img = img
        self.lines = self.make_lines()

    def make_lines(self):
        out = []
        for i, w in sorted(enumerate(self.words), key=lambda t: (t[1][1] + t[1][3])):
            c, h = (w[1] + w[3]) / 2, w[3] - w[1]
            for l in out[-6:]:
                if abs(c - l['c']) <= 0.5 * max(h, l['h']) and min(w[3], l['y1']) > max(w[1], l['y0']):
                    l['ws'].append(i)
                    if h >= l['h']:
                        l['c'], l['h'] = c, h
                    l['y0'], l['y1'] = min(l['y0'], w[1]), max(l['y1'], w[3])
                    break
            else:
                out.append({'c': c, 'h': h, 'y0': w[1], 'y1': w[3], 'ws': [i]})
        for l in out:
            l['ws'].sort(key=lambda i: self.words[i][0])
            l['x0'], l['x1'] = self.words[l['ws'][0]][0], max(self.words[i][2] for i in l['ws'])
            l['t'] = ' '.join(self.words[i][4] for i in l['ws'])
            long = [t for t in re.findall(r'[A-Za-z]{3,}', l['t'])]
            l['running'] = len(long) >= 4 and sum(map(len, long)) >= 16 or len(long) >= 3 and l['x1'] - l['x0'] > 0.5 * (self.x1 - self.x0)
        return sorted(out, key=lambda l: l['y0'])


if __name__ == '__main__':
    pass
