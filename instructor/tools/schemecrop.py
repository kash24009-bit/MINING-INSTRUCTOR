#!/usr/bin/env python3
"""schemecrop.py - the board's own drawings, cut out of its marking schemes for the answer keys.

A key typesets every scheme line from the vault, but where the board DREW its answer (graph, ray diagram, circuit, organic
structure, reaction scheme) the vault only describes the drawing. This tool cuts the drawing itself.

  python3 -I instructor/tools/schemecrop.py index                   find every PDF (also inside the zips), match it to the
                                                                    vault's FILES.csv by sha256 -> work/schemes/index.json
  python3 -I instructor/tools/schemecrop.py need <SUB> [bank|papers|mocks]  how many uids need a picture
  python3 -I instructor/tools/schemecrop.py cut <SUB> [bank|papers|mocks] [--redo] [uid ...]   cut what is not cut yet
                                                                    (everything from nothing: cut <SUB> bank papers mocks --redo)
  python3 -I instructor/tools/schemecrop.py sheets <SUB> [bank|papers]      contact sheets to look at, work/schemes/sheets/
  python3 -I instructor/tools/schemecrop.py report                  counts from the log
  from schemecrop import scheme_pictures
  scheme_pictures(sub, uids, redo=False) -> {uid: [dict(path, page, width_mm, height_mm, ok, note, ...)]}

bank   = column scheme_uids of instructor/predictions/2027/bank-<subject>.csv
papers = the `sides` of work/predict/<SUB>-<A|B|C>.json; after a new draw run `cut <SUB> papers` again: only what is new is cut
mocks  = the parts of the mock papers as mocks.py plans them

Look at every new picture beside its page. What the finding gets wrong is set by hand in the table BY_HAND (uid: page and box in mm) and cut again with
`cut <SUB> --redo <uid>`; NOTHING names the lines for which the board drew nothing.
"""
import collections
import csv
import difflib
import fcntl
import glob
import hashlib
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
LOG_COLS = ['sub', 'uid', 'k', 'path', 'page', 'box', 'width_mm', 'height_mm', 'ok', 'note', 'same_as']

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
FIG = re.compile(r'\b' + _T + _B + r'\s*:', re.I)            # the line is a figure, not a formula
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
    a = re.sub(r'[(\[]?\s*pasted pictures?\s*[)\]]?', ' ', l.get('alt_accepted') or '')       # an alternative formula is typeset
    if re.search(r'\balternativ\w*\W+(?:an? |the |its )?' + _T + r'\b', a, re.I):
        return 'alt'
    return 'alt' if speaks('PHY' if sub == 'MAT' else sub, a) and re.search(r'alternativ|\bor\b', a, re.I) else ''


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


def lenders(sub, uids):
    """the rows whose drawing a key shows for another row: the scheme a drawing's line was taken from (TRANSFERRED), and drawings-lent.csv"""
    v = vault(sub); fn = os.path.join(ROOT, 'instructor', 'predictions', '2027', 'drawings-lent.csv'); lent = {r['uid']: r['from_uid'] for r in read_csv(fn)} if os.path.exists(fn) else {}; out = []
    for u in uids:
        if u in v.by:
            out += [m.group(1) for s in v.scheme(v.by[u])[0] if s['step_kind'] in ('diagram', 'graph') for m in [re.match(r'TRANSFERRED:SA-(.+)-\d+$', s['provenance'])] if m]
            out += [lent[u]] if u in lent else []
    return [u for u in dict.fromkeys(out) if u in v.by]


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


GREEK = {'α': 'alpha', 'β': 'beta', 'γ': 'gamma', 'δ': 'delta', 'Δ': 'delta', 'ε': 'epsilon', 'θ': 'theta', 'λ': 'lambda', 'μ': 'mu', 'ν': 'nu', 'π': 'pi', 'ρ': 'rho', 'σ': 'sigma',
         'τ': 'tau', 'φ': 'phi', 'Φ': 'phi', 'ψ': 'psi', 'ω': 'omega', 'Ω': 'ohm'}
NAMELESS = re.compile(r'[=∴⇒→½]|\b(?:alternat\w*|or|and|correct|fig\w*|graph|diagram|hence|therefore|thus|where|from|so|now|as|for|let|since|here|given|if|we|by|when|section|sol\w*|ans\w*)\b', re.I)
LABS = re.compile(r'^(?:[(\[]?(?:i{1,3}|iv|v|vi{0,3}|ix|x|I{1,3}|IV|V|[a-hA-H]|\d)[)\].:]+)+$')      # one or more labels typed as one word


class Page:
    """One page at 300 dpi; every x and y in pixels."""

    def __init__(self, doc, p, sha, sub=''):
        pg = doc[p - 1]
        self.n = p
        pm = pg.get_pixmap(dpi=DPI, colorspace=pymupdf.csGRAY)
        self.im = np.frombuffer(pm.samples, np.uint8).reshape(pm.height, pm.stride)[:, :pm.width].copy()
        self.H, self.W = self.im.shape
        ws = [[w[0] * S, w[1] * S, w[2] * S, w[3] * S, w[4]] for w in pg.get_text('words') if w[4].strip()]
        part = [(i['bbox'], (i['bbox'][2] - i['bbox'][0]) * (i['bbox'][3] - i['bbox'][1]) / (pg.rect.width * pg.rect.height)) for i in pg.get_image_info()]
        mute = sum(len(re.findall('[A-Za-z]', w[4])) for w in ws) < 120
        self.scan = mute and any(a > 0.55 for _, a in part)
        self.imgs = []
        if not self.scan:
            for i in pg.get_image_info():
                b = i['bbox']
                x0, y0, x1, y1 = max(0, int(b[0] * S)), max(0, int(b[1] * S)), min(self.W, int(np.ceil(b[2] * S))), min(self.H, int(np.ceil(b[3] * S)))
                if x1 - x0 > 3 and y1 - y0 > 3 and (x1 - x0) * (y1 - y0) < 0.55 * self.W * self.H:
                    self.imgs.append((x0, y0, x1, y1))
        for x0, y0, x1, y1 in self.imgs if sub == 'CHE' else []:       # the pale border line of a pasted picture is no part of the drawing
            for v in (self.im[y0:y1, x0:x1], self.im[y0:y1, x0:x1].T):
                for q in list(range(min(9, v.shape[0]))) + list(range(max(0, v.shape[0] - 9), v.shape[0])):
                    r = v[q]
                    if ((r > 140) & (r < 246)).mean() > 0.6 and (r < 140).mean() < 0.02:
                        v[q] = 255
        self.ink = self.im < DARK
        self.table()
        if mute and len(self.cols) > 1 and any(a > 0.4 and b[0] * S < self.cols[0] and b[2] * S > self.cols[-1] for b, a in part):
            self.scan, self.imgs = True, []          # a scan too: the whole table, rules and all, is one picture
        if self.scan:
            ws = [[a * S for a in w[:4]] + [w[4]] for w in self.ocr(pg, sha)]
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
        ys = [y for y in np.where(full)[0] if not self.cols or self.ink[max(0, y - 6):y + 7, self.x0 + 1:self.x0 + 10].any(0).all() and self.ink[max(0, y - 6):y + 7, self.x1 - 9:self.x1].any(0).all()]
        self.rows = []
        for y in ys:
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



    # ---- the drawings

    @staticmethod
    def near(a, b, dx, dy):
        return a[0] - dx <= b[2] and b[0] <= a[2] + dx and a[1] - dy <= b[3] and b[1] <= a[3] + dy

    def shape(self, i):
        """what a stroke is: 'bar' a level line, 'post' an upright line or bracket, 'root' a root sign, 'frame' the box round the scheme's own
        list of marks, 'arrow' a level arrow, 'big' a part of a drawing, 'small' a letter or a dot"""
        b = self.box[i]
        W, H = (b[2] - b[0]) / S, (b[3] - b[1]) / S
        if H <= 2.2 and W >= 5:
            return 'bar'
        if W < 9 and H > 12 and W < 0.35 * H:
            return 'post'
        if W >= 14 and H < 8:
            return 'arrow'
        if max(W, H) < 14 or min(W, H) < 4.5:
            return 'small'
        a = self.lab[b[1]:b[3], b[0]:b[2]] == i + 1
        if W >= 0.3 * (self.x1 - self.x0) / S and H >= 14:
            if a[14:-14, 14:-14].sum() < 0.04 * self.area[i]:
                ws = [w for w in self.words if self.inside(w, b)]
                if len(ws) >= 2 and any(re.match(r'^[\d½¼¾⅓+x×./()=\s]+$', w[4]) and w[0] > (b[0] + b[2]) / 2 for w in ws) or sum(len(w[4]) > 3 for w in ws) >= 4:
                    return 'frame'
        if W >= 60 and H >= 24:
            ws = [w for w in self.words if self.inside(w, b)]
            if len(ws) >= 4 and (runs(a, int(8 * S)) | runs(a.T, int(6 * S)).T).sum() > 0.95 * self.area[i]:
                return 'frame'                              # a table of values
        if H <= 60:
            low = np.where(a[a.shape[0] // 2:].any(0))[0]
            if a[:max(3, int(0.14 * a.shape[0]))].any(0).mean() >= 0.55 and (not len(low) or low.max() < 0.4 * a.shape[1]):
                return 'root'
        return 'big'

    def pale(self, b, t):
        """(the box t of an image's dark ink widened to its pale ink, does the image hold a large stroke in grey?)
        a line drawn in light grey belongs to the drawing"""
        x0, y0, x1, y1 = max(b[0], self.x0), max(b[1], self.top), min(b[2], self.x1), min(b[3], self.bot)
        if x1 - x0 < 4 or y1 - y0 < 4:
            return t, False
        m = (self.im[y0:y1, x0:x1] < 232) & ~ndimage.binary_dilation(self.rule[y0:y1, x0:x1], iterations=2)
        for w in self.words:
            if w[0] < x1 and x0 < w[2] and w[1] < y1 and y0 < w[3]:
                m[max(0, w[1] - 3 - y0):max(0, w[3] + 3 - y0), max(0, w[0] - 3 - x0):max(0, w[2] + 3 - x0)] = False
        grey, _ = ndimage.label(m & (self.im[y0:y1, x0:x1] < 215), structure=np.ones((3, 3)))
        large = any(o[1].stop - o[1].start > 40 * S and o[0].stop - o[0].start > 28 * S for o in ndimage.find_objects(grey))
        lab, n = ndimage.label(m, structure=np.ones((3, 3)))
        if not n:
            return t, False
        size = np.bincount(lab.ravel(), minlength=n + 1)
        bs = [([x0 + o[1].start, y0 + o[0].start, x0 + o[1].stop, y0 + o[0].stop], size[k + 1]) for k, o in enumerate(ndimage.find_objects(lab)) if size[k + 1] >= 30]
        for _ in range(4):
            new = t
            for q, z in bs:
                if self.near(new, q, 12 * S, 12 * S) and (z >= 90 and not any(o != b and self.near(o, q, 0, 0) for o in self.imgs) or self.near(new, q, 1, 1)):
                    new = self.join(new, q)
            if new == t:
                break
            t = new
        return t, large

    def drawings(self, sub):
        """[dict(box, w, ids, ws, img, inline)] what is drawn on the page: images that hold ink of their own and strokes that are no letters.
        box: tight round the ink; w: how sure it is a drawing (0..1); ids: components; ws: printed words that belong to it;
        inline: the text line it is a sign of (an arrow pasted between two typed formulas)"""
        W, H = self.w / S, self.h / S
        self.kind = [self.shape(i) if self.area[i] >= 4 else 'dot' for i in range(len(self.box))]
        frames = [i for i, k in enumerate(self.kind) if k == 'frame']
        self.framed = {k for k, w in enumerate(self.words) if any(self.inside(w, self.box[i]) for i in frames)}
        bad = set(frames)
        for l in self.lines:                                # the arrow in a typed row that has a part label of its own is that row's
            if LABS.match(self.words[l['ws'][0]][4]) and len(l['ws']) > 2:
                on = np.where((self.own < 0) & (self.cy > l['y0'] - 2) & (self.cy < l['y1'] + 2) & (self.cx > l['x0']) & (self.cx < l['x1']) & (self.h <= 1.3 * l['h']))[0]
                bad.update(int(i) for i in on)
        seeds = []

        def seed(box, w, ids, ws=(), img=-1, large=False):
            plain = not large and not any(self.kind[j] == 'big' and min(W[j], H[j]) >= 12 or self.kind[j] in ('arrow', 'bar') and sub != 'CHE' for j in ids)
            seeds.append({'plain': plain, 'box': [int(x) for x in box], 'w': w, 'ids': set(int(i) for i in ids), 'ws': set(ws), 'img': img >= 0, 'raw': [self.imgs[img]] if img >= 0 else []})
        for i, b in enumerate(self.imgs):
            ids = [j for j in np.where((self.img == i) & (self.area >= 4))[0] if j not in bad]
            if not ids:
                continue
            bx = self.box[ids]
            t = [int(bx[:, 0].min()), int(bx[:, 1].min()), int(bx[:, 2].max()), int(bx[:, 3].max())]
            w, h = (t[2] - t[0]) / S, (t[3] - t[1]) / S
            inside = [k for k, x in enumerate(self.words) if b[0] <= (x[0] + x[2]) / 2 <= b[2] and b[1] <= (x[1] + x[3]) / 2 <= b[3]]
            if sub == 'PHY' and any(self.kind[j] == 'arrow' for j in ids) and h < 12:
                seed(t, 0.5, ids, (), i)
                continue
            if h < 6 or w < 6 or len(ids) < 3 and h < 12:
                continue
            if sub == 'CHE':
                sure = 1.0 if h >= 28 and w >= 28 else 0.8 if h >= 11 and w >= 45 else 0.35
            else:
                sure = 0.2 if not any(self.kind[j] == 'big' and max(W[j], H[j]) >= 22 for j in ids) else 1.0 if h >= 24 and w >= 24 else 0.6
            if len(inside) >= 3 and self.area[ids].sum() < 0.35 * sum(int(self.area[self.own == k].sum()) for k in inside):
                sure = min(sure, 0.3)
            t, large = self.pale(b, t)
            if large and sub != 'CHE':
                sure = 1.0
            seed(t, sure, ids, [k for k in inside if self.inside(self.words[k], t)], i, large and sub != 'CHE')
        loose = [int(i) for i in np.where((self.own < 0) & (self.img < 0) & (self.area >= 4))[0] if i not in bad and int(i) not in bad]
        for i in loose:
            b = self.box[i]
            if self.kind[i] == 'arrow' and sub != 'CHE' and H[i] >= 2.6:
                if not any(w[1] >= b[1] and w[1] - b[3] < 4 * S and min(w[2], b[2]) - max(w[0], b[0]) > 0.4 * (b[2] - b[0]) for w in self.words):
                    seed(b, 0.5, [i])                       # not the arrow over a vector's name
            if self.kind[i] != 'big':
                continue
            inside = [k for k, x in enumerate(self.words) if self.inside(x, b)]
            cover = sum((self.words[k][2] - self.words[k][0]) * (self.words[k][3] - self.words[k][1]) for k in inside) / max(1, (b[2] - b[0]) * (b[3] - b[1]))
            if H[i] < 48 and cover > 0.22:
                continue                                    # a bracket or root of an unusual form round typed words
            seed(b, 1.0 if W[i] >= 40 and H[i] >= 28 else 0.75 if H[i] >= 14 and W[i] >= 14 else 0.5, [i])
        if sub == 'CHE':                                    # structures and reactions typed as outlines: strokes and letters without a text layer
            for ids in self.clumps([i for i in loose if self.kind[i] != 'bar' or not self.underline(i)], 9 * S, 5 * S):
                bx = self.box[ids]
                b = [bx[:, 0].min(), bx[:, 1].min(), bx[:, 2].max(), bx[:, 3].max()]
                if len(ids) >= 5 and b[2] - b[0] >= 25 * S and b[3] - b[1] >= 8 * S:
                    seed(b, 0.8 if any(max(W[j], H[j]) >= 14 for j in ids) else 0.55, ids)
            for i in loose:                                 # bonds between typed letters: C over C joined by an upright or slanting stroke
                if W[i] <= 2.2 and 5 <= H[i] <= 30:
                    b = self.box[i]
                    m = (b[0] + b[2]) / 2
                    if any(x[3] <= b[1] + 6 and b[1] - x[3] < 7 * S and x[0] - 2 * S <= m <= x[2] + 2 * S for x in self.words) and \
                            any(x[1] >= b[3] - 6 and x[1] - b[3] < 7 * S and x[0] - 2 * S <= m <= x[2] + 2 * S for x in self.words):
                        seed(b, 0.7, [i])
        cl = self.merge(seeds, sub)
        runline = {k for l in self.lines if l['running'] or LABS.match(self.words[l['ws'][0]][4]) for k in l['ws']}
        for _ in range(6):                                  # small strokes, arrows and labels that touch a drawing
            grown = False
            for c in cl:
                g = (1 if sub != 'CHE' else 3) * S if c['img'] else 4 * S
                for i in loose:
                    if i not in c['ids'] and self.near(c['box'], self.box[i], g, g) and not (self.kind[i] == 'bar' and self.w[i] > 0.6 * (self.x1 - self.x0)):
                        if self.kind[i] in ('post', 'root') and c['w'] < 0.6:
                            continue
                        c['ids'].add(i)
                        c['box'] = self.join(c['box'], self.box[i])
                        grown = True
                for k, x in enumerate(self.words):
                    if k in c['ws'] or k in self.framed or k in runline and not self.inside(x, c['box']):
                        continue
                    if self.inside(x, c['box']) or not c['img'] and self.near(c['box'], x, 3 * S, 2.5 * S) and not LABS.match(x[4]):
                        c['ws'].add(k)
                        c['box'] = self.join(c['box'], x)
                        grown = True
                if sub != 'CHE' and c['box'][3] - c['box'][1] < 30 * S and any(self.kind[i] == 'arrow' for i in c['ids']):      # v ---> B : a line of nothing but labels beside an arrow
                    for l in self.lines:
                        if l['y0'] < c['box'][3] and c['box'][1] < l['y1'] and len(l['ws']) <= 4 and all(len(self.words[k][4]) <= 3 for k in l['ws']):
                            for k in l['ws']:
                                if k not in c['ws'] and self.near(c['box'], self.words[k], 45 * S, 0) and k not in self.framed and not LABS.match(self.words[k][4]):
                                    c['ws'].add(k)
                                    c['box'] = self.join(c['box'], self.words[k])
                                    grown = True
                if sub != 'CHE' and c['img'] and c['w'] >= 0.5:
                    b = c['box']
                    for l in self.lines:
                        ws = [k for k in l['ws'] if k not in self.framed]
                        if not ws or any(k in c['ws'] for k in ws) or len(ws) > 3 or l['running'] or NAMELESS.search(l['t']) or LABS.match(self.words[ws[0]][4]):
                            continue
                        x = [l['x0'], l['y0'], l['x1'], l['y1']]
                        over = min(x[2], b[2]) - max(x[0], b[0]) > 0.6 * (x[2] - x[0]) and max(x[1] - b[3], b[1] - x[3]) < 3 * S
                        aside = b[1] < l['c'] < b[3] and max(x[0] - b[2], b[0] - x[2]) < 8 * S
                        if (over or aside) and not self.parted(x, b):
                            c['ws'].update(ws)
                            c['box'] = b = self.join(b, x)
                            grown = True
            cl = self.merge(cl, sub)
            if not grown:
                break
        out = []
        for c in cl:
            out += self.by_labels(c)
        for c in out:
            c['inline'] = None
            b = c['box']
            if b[3] - b[1] < (14 if not c['plain'] else 30) * S:
                for li, l in enumerate(self.lines):
                    if not b[1] < l['c'] < b[3] and b[3] - b[1] >= 14 * S:
                        continue
                    ws = [self.words[k] for k in l['ws'] if k not in c['ws']]
                    if min(l['y1'], b[3]) - max(l['y0'], b[1]) > 0.5 * min(b[3] - b[1], l['y1'] - l['y0']) and any(x[0] - b[2] < 12 * S and b[0] - x[2] < 12 * S for x in ws) \
                            and (sub == 'CHE' or len(ws) > 4 or any(len(x[4]) > 3 for x in ws)):
                        c['inline'] = li
        return sorted(out, key=lambda c: (c['box'][1], c['box'][0]))

    def underline(self, i):
        """is a level stroke the line under or over a typed word, or a fraction bar?"""
        b = self.box[i]
        return any(min(w[2], b[2]) - max(w[0], b[0]) > 0.5 * (b[2] - b[0]) and (abs(w[3] - b[1]) < 4 * S or abs(b[3] - w[1]) < 4 * S) for w in self.words)

    def clumps(self, ids, dx, dy):
        """the components ids in groups that lie nearer than dx, dy to one another"""
        ids = sorted(ids, key=lambda i: self.box[i][0])
        root = {i: i for i in ids}

        def find(i):
            while root[i] != i:
                root[i] = root[root[i]]
                i = root[i]
            return i
        for a, i in enumerate(ids):
            for j in ids[a + 1:]:
                if self.box[j][0] > self.box[i][2] + dx and self.box[j][0] > self.box[i][0] + 400:
                    break
                if self.near(self.box[i], self.box[j], dx, dy):
                    root[find(j)] = find(i)
        out = collections.defaultdict(list)
        for i in ids:
            out[find(i)].append(i)
        return list(out.values())

    @staticmethod
    def join(a, b):
        return [int(min(a[0], b[0])), int(min(a[1], b[1])), int(max(a[2], b[2])), int(max(a[3], b[3]))]

    @staticmethod
    def inside(x, b):
        return b[0] - 2 <= (x[0] + x[2]) / 2 <= b[2] + 2 and b[1] - 2 <= (x[1] + x[3]) / 2 <= b[3] + 2

    def parted(self, a, b):
        """does a rule of the table lie between the two boxes?"""
        lo, hi = (a, b) if a[1] < b[1] else (b, a)
        return any(lo[3] - 3 <= (r0 + r1) / 2 <= hi[1] + 3 for r0, r1 in self.rows)

    def touch(self, o, c, sub):
        """do two finds belong to one drawing?"""
        a, b = o['box'], c['box']
        if self.parted(a, b):
            return False
        if max(a[3] - a[1], b[3] - b[1]) < 9 * S and self.near(a, b, 5 * S, 5 * S):
            return True                                     # two arrows one below the other
        if o['img'] and c['img']:
            if self.near(a, b, -2, -2):
                return True
            for r in o['raw']:                              # one picture stored in strips
                for q in c['raw']:
                    if abs(r[0] - q[0]) < 2 * S and abs(r[2] - q[2]) < 2 * S and self.near(r, q, 0, 1.5 * S) or abs(r[1] - q[1]) < 2 * S and abs(r[3] - q[3]) < 2 * S and self.near(r, q, 1.5 * S, 0) and sub != 'CHE':
                        return True
        elif o['img'] or c['img']:
            if self.near(a, b, 3 * S, 1.5 * S):
                return True
        elif self.near(a, b, 5 * S, (5 if sub != 'CHE' else 3) * S):
            return True
        if sub == 'CHE':                                    # one row of a reaction, from the start to the product
            ov = min(a[3], b[3]) - max(a[1], b[1])
            l, r = (a, b) if a[0] < b[0] else (b, a)
            if ov > 0.4 * min(a[3] - a[1], b[3] - b[1]) and r[0] - l[2] < 70 * S:
                y0, y1 = max(a[1], b[1]), min(a[3], b[3])
                return not any(LABS.match(w[4]) and l[2] - 4 <= w[0] and w[2] <= r[0] + 4 and w[1] < y1 and y0 < w[3] for w in self.words)
        return False

    def merge(self, cs, sub):
        cs = [dict(c) for c in cs]
        again = True
        while again:
            again = False
            out = []
            for c in cs:
                for o in out:
                    if o['ids'] & c['ids'] or self.touch(o, c, sub):
                        o['box'] = self.join(o['box'], c['box'])
                        o['ids'] = o['ids'] | c['ids']
                        o['ws'] = o['ws'] | c['ws']
                        o['raw'] = o['raw'] + c['raw']
                        o['w'], o['img'], o['plain'] = max(o['w'], c['w']), o['img'] or c['img'], o['plain'] and c['plain']
                        again = True
                        break
                else:
                    out.append(c)
            cs = out
        return cs

    def by_labels(self, c):
        """a find that stands beside two part labels, (b) and (c), cut at the white between them"""
        b = c['box']
        at = []
        for l in self.lines:
            w = self.words[l['ws'][0]]
            if LABS.match(w[4]) and w[0] < b[0] + 6 * S and b[1] < l['c'] < b[3] and l['ws'][0] not in c['ws'] and l['ws'][0] not in self.framed:
                at.append(l['c'])
        if len(at) < 2:
            return [c]
        ids = sorted(c['ids'])
        full = np.zeros(b[3] - b[1] + 1, bool)
        for bx in [self.box[i] for i in ids] + [self.words[k] for k in c['ws']]:
            full[max(0, int(bx[1]) - b[1]):max(0, int(bx[3]) - b[1])] = True
        cuts = []
        for y0, y1 in zip(sorted(at), sorted(at)[1:]):
            best, run = None, 0
            for y in range(int(y0) - b[1], int(y1) - b[1] + 1):
                run = 0 if full[y] else run + 1
                if run >= 3 and (best is None or run > best[0]):
                    best = (run, y - run // 2 + b[1])
            if best:
                cuts.append(best[1])
        out = []
        for y0, y1 in zip([-1] + cuts, cuts + [10 ** 6]):
            i2 = [i for i in ids if y0 <= self.cy[i] < y1]
            w2 = [k for k in c['ws'] if y0 <= (self.words[k][1] + self.words[k][3]) / 2 < y1]
            if i2:
                bx = np.array([self.box[i] for i in i2] + [self.words[k][:4] for k in w2])
                out.append(dict(c, ids=set(i2), ws=set(w2), box=[int(bx[:, 0].min()), int(bx[:, 1].min()), int(bx[:, 2].max()), int(bx[:, 3].max())]))
        return out or [c]

    def numbers(self):
        """[(y of the row's top, number)] the question numbers printed in the first column"""
        out = []
        for w in sorted(self.left, key=lambda w: w[1]):
            m = NUM.match(w[4])
            if m and 1 <= int(m.group(1)) <= 40:
                up = [r for r in self.rows if r[1] <= w[1] + 6 and w[1] - r[1] < 45 * S]
                out.append((up[-1][1] + 1 if up else int(w[1] - 7 * S), int(m.group(1)), w))
        return out


_P = {}


def page(sub, fid, p):
    path = index()[sub][fid]
    if (fid, p) not in _P:
        if len(_P) > 14:
            _P.pop(next(iter(_P)))
        doc = pymupdf.open(path)
        _P[(fid, p)] = Page(doc, p, crops.sha_of(path), sub) if 1 <= p <= len(doc) else None
    return _P[(fid, p)]


# ------------------------------------------------------------------ the scheme's lines beside the page

NAMES = set("""alpha beta gamma delta epsilon theta lambda sigma omega sqrt vec hat bar frac times degree degrees prime printed drawn pasted
picture figure graph diagram cell sic mark marks line lines beside above below box scheme name names ring benzene carbon""".split())


def bare(t):
    """the words of a scheme line that the board printed, without the miner's brackets"""
    for _ in range(3):
        t = re.sub(r"[(\[](?=[^()\[\]]*\b(?:drawn|printed|pasted|picture|figure|graph|sic|scheme|box|mark|marks|rounded|exact|labelled|name)\b)[^()\[\]]*[)\]]", ' ', t)
    return t


def toks(t):
    return [w.lower() for w in re.findall(r'[A-Za-z]{3,}|\d+\.\d+|\d{2,}', t or '') if w.lower() not in NAMES]


def labels(t):
    """the part labels a text opens with: '(b) (i) (I) CH3' -> ['b', 'i', 'I']"""
    out = []
    for w in re.sub(r'([)\]])(?=[(\[])', r'\1 ', (t or '').strip()).split()[:4]:
        m = LAB.match(w)
        if not m:
            break
        out.append(m.group(1))
    return out


def origin(sub, l):
    """the printed scheme line a line rests on (a TRANSFERRED line names the award it was taken from), or None when the board printed none"""
    v = vault(sub)
    if l['provenance'].startswith('TRANSFERRED:'):
        aid = l['provenance'].split(':', 1)[1]
        u = re.sub(r'^SA-|-\d+$', '', aid)
        return next((x for x in v.steps.get(u, []) if x['award_id'] == aid and x['provenance'] == 'PRINTED'), None)
    return l if l['provenance'] == 'PRINTED' else None


class Question:
    """one question of one scheme: its printed lines and drawings in reading order, and which scheme line each belongs to"""

    def __init__(self, sub, pid, q, fid):
        self.sub, self.pid, self.q, self.fid = sub, pid, int(q), fid
        v = vault(sub)
        self.L = [l for r in v.I if r['paper_id'] == pid and r['q_no'] == q for l in v.steps.get(r['instance_id'], [])
                  if l['file_id'] == fid and l['provenance'] == 'PRINTED' and l['source_page'].isdigit()]
        self.d = [is_drawn(sub, l) for l in self.L]
        ps = [int(l['source_page']) for l in self.L]
        self.p0, self.p1 = min(ps), max(ps)
        self.items, self.region = [], {}
        self.read_region()
        self.align()

    def read_region(self):
        on = None
        for p in range(self.p0, self.p1 + 2):
            g = page(self.sub, self.fid, p)
            if g is None:
                break
            nums = g.numbers()
            mine = [t for t in nums if t[1] == self.q]
            a = g.top
            if p == self.p0:
                if mine:
                    a = mine[0][0]
                    self.how = 'number'
                else:
                    self.how = 'carried'
            nxt = [t for t in nums if t[0] > a + 5 and t[1] != self.q and (0 < t[1] - self.q <= 4 or self.how == 'carried' and p == self.p0)]
            if p > self.p0 and not mine and nums and nums[0][0] <= g.top + 12 * S and nums[0][1] != self.q:
                break
            b = nxt[0][0] if nxt else g.bot
            if self.sub == 'MAT':
                sol = [w for w in g.left if re.match(r'^(Sol|Ans|SOL|ANS)', w[4]) and a - 4 <= w[1] <= b]
                if sol and p == self.p0 and mine:
                    y = min(w[1] for w in sol)
                    up = [r for r in g.rows if r[1] <= y + 6 and y - r[1] < 45 * S]
                    a = up[-1][1] + 1 if up else int(y - 7 * S)
            self.region[p] = (a, b)
            if nxt or p > self.p1:
                break
        for p, (a, b) in self.region.items():
            g = page(self.sub, self.fid, p)
            every = [c for c in g.drawings(self.sub) if a - 3 <= (c['box'][1] + c['box'][3]) / 2 <= b + 3]
            cl = [c for c in every if c['inline'] is None]
            took = set().union(*[c['ws'] for c in cl]) | g.framed if cl else set(g.framed)
            it = []
            for li, l in enumerate(g.lines):
                if a - 3 <= l['c'] <= b + 3:
                    ws = [k for k in l['ws'] if k not in took]
                    if ws:
                        it.append({'p': p, 'y': l['y0'], 'y1': l['y1'], 'x0': g.words[ws[0]][0], 'x1': max(g.words[k][2] for k in ws), 'text': ' '.join(g.words[k][4] for k in ws), 'ws': ws, 'run': l['running'],
                                   'more': [c for c in every if c['inline'] == li]})
            for c in cl:
                bx = c['box']
                near = [labels(x['text']) for x in it if 'draw' not in x and labels(x['text']) and bx[1] - 8 * S <= (x['y'] + x['y1']) / 2 <= bx[3] + 2 * S and x['x0'] < bx[0] + 30 * S]
                it.append({'p': p, 'y': c['box'][1], 'y1': c['box'][3], 'draw': c, 'lab': {t for n in near for t in n}})
            it.sort(key=lambda t: t['y'])
            self.items += it

    def align(self):
        """each printed item goes to one scheme line, in order (dynamic programming); drawings want lines that speak of one"""
        L, X = self.L, self.items
        n, m = len(X), len(L)
        self.at = [None] * n
        if not n or not m:
            return
        T = [collections.Counter(toks(bare(l['step_text']))) for l in L]
        df = collections.Counter(t for c in T for t in c)
        lab = [labels(l['step_text']) for l in L]
        pg = [int(l['source_page']) for l in L]
        want = [set(self.wanted(i)) for i in range(m)]
        fig = [l['step_kind'] in KINDS or bool(FIG.search(l['step_text'])) for l in L]
        sc = np.zeros((n, m))
        for j, x in enumerate(X):
            if 'draw' in x:
                w = x['draw']['w']
                for i in range(m):
                    sc[j, i] = (5 * w if self.d[i] == 'y' else 3 * w if self.d[i] else -2 * w) - (0 if pg[i] == x['p'] else 1.2 if pg[i] == x['p'] - 1 else 6)
                    if x['draw']['plain']:
                        sc[j, i] = (-1 if fig[i] else 4 * w if self.d[i] == 'y' else 2 * w if self.d[i] else -0.3) - (0 if pg[i] == x['p'] else 1.2 if pg[i] == x['p'] - 1 else 6)
                    if x['lab'] and want[i]:
                        sc[j, i] += 3 if x['lab'] & want[i] else -4
            else:
                t = toks(x['text'])
                lj = labels(x['text'])
                for i in range(m):
                    s = sum(1.2 / df[k] ** 0.5 for k in set(t) if k in T[i]) - 0.15 * sum(k not in T[i] for k in set(t))
                    s = max(-1.2, min(4, s))
                    if lj:
                        s += 2.5 if lab[i] and lab[i][-len(lj):] == lj or lab[i][:len(lj)] == lj else -2 if lab[i] else -0.8
                    sc[j, i] = s - (0 if pg[i] == x['p'] else 0.6 if pg[i] == x['p'] - 1 else 5)
        # state (i, got): line i, has it its drawing yet
        NEG = -1e9
        best = np.full((n, m, 2), NEG)
        back = {}
        miss = [4.0 if d == 'y' else 1.0 if d else 0.0 for d in self.d]
        skip = [m_ + 0.15 for m_ in miss]
        cum = np.concatenate([[0], np.cumsum(skip)])
        for j, x in enumerate(X):
            dr = 'draw' in x
            for i in range(m):
                if j == 0:
                    base, prev = -(cum[i]), None
                    cand = [(base, prev, 0)]
                else:
                    cand = [(best[j - 1, i, g], (i, g), g) for g in (0, 1) if best[j - 1, i, g] > NEG / 2]
                    for k in range(i):
                        for g in (0, 1):
                            if best[j - 1, k, g] > NEG / 2:
                                cand.append((best[j - 1, k, g] - (0 if g else miss[k]) - (cum[i] - cum[k + 1]), (k, g), 0))
                for v0, pr, g in cand:
                    if dr:
                        s = sc[j, i] if not g or not self.d[i] else min(sc[j, i], 1.0 * x['draw']['w'])
                        ng = 1 if self.d[i] and x['draw']['w'] >= 0.5 else g
                    else:
                        s, ng = sc[j, i], g
                    if v0 + s > best[j, i, ng]:
                        best[j, i, ng] = v0 + s
                        back[(j, i, ng)] = pr
        end = [(best[n - 1, i, g] - (0 if g else miss[i]) - (cum[m] - cum[i + 1]), i, g) for i in range(m) for g in (0, 1)]
        _, i, g = max(end)
        for j in range(n - 1, -1, -1):
            self.at[j] = i
            pr = back.get((j, i, g))
            if pr is None:
                break
            i, g = pr

    # ---- the picture of a line

    def found(self, i):
        xs = [x for x, a in zip(self.items, self.at) if a == i and 'draw' in x]
        return [x for x in xs if x['draw']['w'] >= 0.5] or xs

    def wanted(self, i):
        """the part labels that may be printed beside line i: its own, that of the line above it in the same part, and those of its uid"""
        u = self.L[i]['instance_id']
        own = next((labels(self.L[j]['step_text']) for j in range(i, -1, -1) if self.L[j]['instance_id'] == u and labels(self.L[j]['step_text'])), [])
        return own + [t for t in re.sub(r'^.*-Q\d+[AB]?', '', u).split('-') if t and not re.match(r'd\d', t) and t not in own]

    def beside(self, i, p, box):
        """does the part label printed beside a drawing agree with line i? -> '' or what is wrong"""
        want = self.wanted(i)
        g = page(self.sub, self.fid, p)
        near = [labels(x['text']) for x in self.items if 'draw' not in x and x['p'] == p and labels(x['text']) and box[1] - 8 * S <= (x['y'] + x['y1']) / 2 <= box[3] + 2 * S and x['x0'] < box[0] + 30 * S]
        if want and near and not any(set(n) & set(want) for n in near):
            return f"label ({'), ('.join(sorted({t for n in near for t in n}))}) stands beside it, ({')('.join(want)}) is wanted"
        return ''

    def groups(self, i):
        """the drawings of line i, those that belong together joined: [(page, [drawings])]"""
        out = []
        for x in self.found(i):
            if out and out[-1][0] == x['p'] and not any('draw' not in t and t['p'] == x['p'] and out[-1][2] - 4 <= t['y'] and t['y1'] <= x['y'] + 4
                                                        and (t['run'] or self.sub != 'CHE' or re.match(r'\W*(or|alternativ\w*)\W*$', t['text'], re.I)) for t in self.items):
                out[-1][1].append(x['draw'])
                out[-1][2] = max(out[-1][2], x['y1'])
            else:
                out.append([x['p'], [x['draw']], x['y1']])
        return [(p, ds) for p, ds, _ in out]


def prose(t):
    return len(re.findall(r'\b[a-z]{4,}\b', t)) >= 2


def slash(a):
    """is a component the stroke of '/' that parts two accepted answers?"""
    ys, xs = np.where(a)
    return len(ys) > 20 and 1.2 * a.shape[1] < a.shape[0] < 5 * a.shape[1] and a.shape[0] > 8 * S and abs(np.corrcoef(xs, ys)[0, 1]) > 0.96


def cut(sub, Q, i, p, ds):
    """(image, box, problems, notes) of the drawings ds of line i on page p"""
    g = page(sub, Q.fid, p)
    ids, ws, box = set(), set(), ds[0]['box']
    for d in ds:
        ids |= d['ids']
        ws |= d['ws']
        box = g.join(box, d['box'])
    bad, note = [], []

    def take(x, words):
        nonlocal box
        ws.update(words)
        for w in words:
            box = g.join(box, g.words[w])
        for c in x['more']:
            ids.update(c['ids'])
            box = g.join(box, c['box'])
    if sub == 'CHE':                                 # what stands on the same printed row belongs to the reaction: "CH3CN +", "A =", "or"
        mine = [(n, x) for n, x in enumerate(Q.items) if 'draw' not in x and x['p'] == p and Q.at[n] == i]
        core = list(box)
        for n, x in mine:
            mid = (x['y'] + x['y1']) / 2
            k = list(x['ws'])
            while k and LABS.match(g.words[k[0]][4]):
                k.pop(0)
            if core[1] + 2 <= mid <= core[3] - 2:
                first = [w for w in k if g.words[w][2] <= core[0] + 4]
                up = [t for _, t in mine if t['run'] and 0 < x['y'] - t['y'] < 2.2 * (t['y1'] - t['y']) + 12]
                if up and first or first and prose(' '.join(g.words[w][4] for w in first)) and first == k:
                    k = [w for w in k if w not in first]     # the end of a sentence that began on the line above
                if k and not x['run'] or k and first == [] and k:
                    take(x, k)
            elif k and not x['run'] and not prose(x['text']) and min(abs(x['y'] - core[3]), abs(core[1] - x['y1'])) < 14 * S and re.search(r'[A-Z][A-Za-z]?\d|[+→=]', x['text']):
                take(x, k)
    if sub != 'CHE':
        for x in typed(g, Q, i, p, ds, ids, box):
            take(x, x['ws'])
    for _ in range(4):                               # nothing that the box cuts through stays outside
        more = [j for j in range(len(g.box)) if g.own[j] < 0 and j not in ids and g.area[j] >= 4 and g.kind[j] != 'frame' and g.near(box, g.box[j], 0, 0)]
        if not more:
            break
        for j in more:
            ids.add(j)
            box = g.join(box, g.box[j])
    box = trim(g, ids, ws, box)
    box = light(g, ids, ws, box)
    keep = np.zeros(len(g.box) + 1, bool)
    keep[[j + 1 for j in ids]] = True
    for w in ws:
        keep[np.where(g.own == w)[0] + 1] = True
    x0, y0, x1, y1 = box
    im = g.im[y0:y1, x0:x1].copy()
    lab = g.lab[y0:y1, x0:x1]
    foreign = (lab > 0) & ~keep[lab] & (np.concatenate([[9], g.area]) > 3)[lab]     # a speck is nobody's: the white round it would eat a comma
    if foreign.any():
        im[ndimage.binary_dilation(foreign, iterations=3) & ~keep[lab]] = 255
    im[ndimage.binary_dilation(g.rule[y0:y1, x0:x1], iterations=1) & ~keep[lab]] = 255
    im[im >= 250] = 255
    if not ((lab > 0) & keep[lab]).any():
        bad.append('no ink inside')
    wide = np.where(keep)[0] - 1
    wide = wide[wide >= 0]
    if len(wide) and (g.box[wide, 0].min() < x0 or g.box[wide, 2].max() > x1 or g.box[wide, 1].min() < y0 or g.box[wide, 3].max() > y1):
        bad.append('ink cut at an edge')
    w_mm, h_mm = (x1 - x0) * MM, (y1 - y0) * MM
    if w_mm < 6 or h_mm < 2.5 or w_mm > 175 or h_mm > 240:
        bad.append(f'size {w_mm:.0f} x {h_mm:.0f} mm')
    # the right row: the number printed in the first column, or the scheme's words round the drawing; the right part: the label beside it
    seen = row_of(sub, Q.fid, p, (y0 + y1) / 2)
    words = [x for x, a in zip(Q.items, Q.at) if 'draw' not in x and a is not None and len(set(toks(x['text'])) & set(toks(bare(Q.L[a]['step_text'])))) >= 2]
    if seen == Q.q:
        pass
    elif words:
        note.append(f'number {seen if seen else "not"} read, row known by its words')
    else:
        bad.append(f'the row reads question {seen}' if seen else 'row not proved: no number, no words of the scheme found')
    t = Q.beside(i, p, box)
    if t:
        bad.append(t)
    if g.scan:
        note.append('scanned page: look at it, and set it by hand (BY_HAND) if it is not whole')
    return np.pad(im, 12, constant_values=255), box, bad, note


def typed(g, Q, i, p, ds, ids, box):
    """the names of the axes typed beside a pasted graph: a short item that stands alone in its row, at an end of the drawing; never a piece of a formula"""
    said = set(re.findall(r'[a-z]+', Q.L[i]['step_text'].lower().replace('micro', 'mu ')))
    lines = [x for x in Q.items if 'draw' not in x and x['p'] == p]
    out = []
    for x in lines:
        if x['run'] or len(x['ws']) > 3 or NAMELESS.search(x['text']) or LABS.match(g.words[x['ws'][0]][4]) and x['x0'] < box[0] + 6 * S or '=' in x['text']:
            continue
        b = [x['x0'], x['y'], x['x1'], x['y1']]
        if any(g.parted(b, d['box']) for d in ds):
            continue
        over = box[0] - 5 * S < (b[0] + b[2]) / 2 < box[2] + 5 * S and g.near(box, b, 0, 8 * S)
        aside = box[1] - 2 * S < (b[1] + b[3]) / 2 < box[3] + 2 * S and g.near(box, b, 25 * S, 0)
        if not over and not aside:
            continue
        if any(o is not x and min(o['y1'], b[3]) - max(o['y'], b[1]) > 0.3 * min(o['y1'] - o['y'], b[3] - b[1]) and g.near([o['x0'], o['y'], o['x1'], o['y1']], b, 40 * S, 0) for o in lines):
            continue                                 # more text in its row
        if any(g.own[j] < 0 and g.img[j] < 0 and g.area[j] >= 4 and j not in ids and g.near(b, g.box[j], 3 * S, 3 * S) for j in range(len(g.box))):
            continue                                 # a fraction bar, a root, a bracket
        t = [GREEK.get(w, w).lower() for w in re.findall(r'[A-Za-z]+|[α-ωΩΔΦ]', x['text'].replace('µ', 'μ'))]
        known = bool(t) and all(w in said for w in t)
        unit = re.match(r'^\S{1,3}\s*[(\[]\s*\S{1,4}\s*[)\]]$', x['text'].strip()) or g.scan and len(x['text'].strip()) <= 7 and re.search(r'[()]', x['text'])
        if known and any(len(w) >= 3 for w in t) or unit or aside and (known or len(x['text'].strip()) <= 2):
            out.append(x)
    return out


def trim(g, ids, ws, box):
    """the box without specks, without the cut-off top of a caption at the lower edge of a pasted picture, without a '/' that stands alone at its edge"""
    def gap(a, b):
        return max(0, a[0] - b[2], b[0] - a[2], a[1] - b[3], b[1] - a[3])
    groups = g.clumps(sorted(ids), 6 * S, 6 * S)
    whole = [(q, [min(g.box[j][0] for j in q), min(g.box[j][1] for j in q), max(g.box[j][2] for j in q), max(g.box[j][3] for j in q)], sum(int(g.area[j]) for j in q)) for q in groups]
    if len(whole) > 1:
        lone = []
        for q, b, z in whole:
            rest = [t for r, t, y in whole if r is not q and y > z] + [g.words[w] for w in ws]
            d = min([gap(b, t) for t in rest], default=0)
            if len(q) <= 3 and (z < 60 and d > 8 * S or z < 110 and d > 16 * S):
                lone.append((q, b, z))
        r = np.array([t for q, t, _ in whole if not any(q is o[0] for o in lone)] + [g.words[w][:4] for w in ws])
        for q, b, z in lone:                         # a mark inside the drawing is a part of it; five and more of a size are the crosses and dots of a field
            if (len(lone) < 5 or z < 30) and len(r) and (b[0] < r[:, 0].min() or b[1] < r[:, 1].min() or b[2] > r[:, 2].max() or b[3] > r[:, 3].max()):
                ids.difference_update(q)
    for x0, y0, x1, y1 in g.imgs:                    # a caption cut through by the edge of the pasted picture
        cutoff = [j for j in ids if g.box[j][3] >= y1 - 3 and x0 <= g.cx[j] <= x1 and g.h[j] < 2.6 * S and g.w[j] < 12 * S]
        cutoff = [j for j in cutoff if not any(i not in cutoff and g.h[i] < 12 * S and g.box[i][0] <= g.box[j][2] and g.box[j][0] <= g.box[i][2] and gap(g.box[i], g.box[j]) < 2 * S for i in ids)]
        rest = [g.box[j] for j in ids if j not in cutoff and g.img[j] >= 0]
        if cutoff and rest and max(t[3] for t in rest) < min(g.box[j][1] for j in cutoff) and min(gap(g.box[j], t) for t in rest for j in cutoff) > (1.5 if sum(g.area[j] for j in cutoff) > 120 else 0.4) * S:
            ids.difference_update(cutoff)
    for _ in range(4):
        have = [(j, g.box[j]) for j in ids] + [(None, g.words[w]) for w in ws]
        out = None
        for j, b in have:
            if j is not None and len(have) > 3 and (b[0] <= box[0] + 3 or b[2] >= box[2] - 3 or g.kind[j] == 'post') and slash(g.lab[b[1]:b[3], b[0]:b[2]] == j + 1):
                rest = [t for i, t in have if i is not j]
                if (all(t[2] <= b[0] for t in rest) or all(t[0] >= b[2] for t in rest)) and min(gap(b, t) for t in rest) > 4 * S:
                    out = j
        if out is None:
            break
        ids.discard(out)
    b = np.array([g.box[j] for j in ids] + [g.words[w][:4] for w in ws])
    return [int(b[:, 0].min()), int(b[:, 1].min()), int(b[:, 2].max()), int(b[:, 3].max())] if len(b) else box


def light(g, ids, ws, box):
    """the box widened to the pale strokes that begin inside it (axes and grids in light grey), never over foreign words"""
    if not hasattr(g, 'plab'):
        m = (g.im < 236) & ~ndimage.binary_dilation(g.rule, iterations=2)
        m[:, :g.x0 + 2] = False
        m[:, g.x1 - 2:] = False
        g.plab, _ = ndimage.label(m, structure=np.ones((3, 3)))
        g.pbox = ndimage.find_objects(g.plab)
    others = [w for k, w in enumerate(g.words) if k not in ws]
    for _ in range(3):
        new = box
        for j in np.unique(g.plab[box[1]:box[3], box[0]:box[2]]):
            if j:
                o = g.pbox[j - 1]
                b = [o[1].start, o[0].start, o[1].stop, o[0].stop]
                if b[0] < new[0] or b[1] < new[1] or b[2] > new[2] or b[3] > new[3]:
                    n = g.join(new, b)
                    if (n[2] - n[0]) * (n[3] - n[1]) < 1.5 * (box[2] - box[0]) * (box[3] - box[1]) and not any(g.near(n, w, 0, 0) and not g.near(new, w, 0, 0) for w in others):
                        new = n
        if new == box:
            break
        box = new
    return box


# ------------------------------------------------------------------ places set by hand

# uid: [(page, x0, y0, x1, y1[, white, ...])] in mm on the page of the scheme, one for each picture, in the order of the key. Set by eye where the
# finding goes wrong: most scanned pages (the Physics schemes of 2026), a neighbour's drawing, a caption cut through, a value table beside a graph.
# The box may end anywhere in the white round the drawing (it is drawn in to the ink); what lies in a `white` (x0, y0, x1, y1) is left out.
BY_HAND = {
    '2024-5651-Q19A-ii': [(3, 51.7, 212.9, 120.9, 231.4, 'page')],
    '2023-5511-Q30A': [(11, 36.5, 46.5, 161, 110.5)],
    '2023-5521-Q24': [(6, 30.5, 12.8, 155, 76)],
    '2023-5521-Q31A-iii': [(10, 44, 222, 95, 269)],
    '2023-5521-Q33B-i-d1': [(14, 25.2, 34.6, 168.8, 105.9, (26, 42.4, 31.6, 47.6))],
    '2023-5551-Q22-b': [(6, 46.5, 33, 117, 64.5)],
    '2024-5511-Q33A-i-d1': [(22, 32.6, 47.6, 147, 132.3, (48, 96, 54, 102))],
    '2024-5512-Q28-b': [(35, 31.4, 32.9, 145.4, 89.6)],
    '2024-5531-Q31B-i-ii': [(11, 38.7, 11.7, 115.2, 52.7)],
    '2024-5551-Q17A': [(3, 28, 185, 91.5, 253.9)],
    '2024-5552-Q24-ii': [(24, 32.4, 118.8, 156, 179.4, (32, 120.4, 38.6, 126), (98.5, 117, 109, 120.6))],
    '2024-5611-Q25-a': [(5, 32.5, 108.5, 78, 124.5)],
    '2024-5611-Q30A-c': [(6, 30.5, 128.3, 112.5, 144.5, (57, 128, 63, 130.7))],
    '2024-5621-Q32B-v': [(7, 39, 224.5, 84.5, 233.6)],
    '2024-5621-Q33A-i': [(7, 40, 238.5, 68, 253.4)],
    '2024-5621-Q33B-i': [(8, 39.5, 135.2, 82.5, 159)],
    '2024-5631-Q25-b': [(5, 36, 58.5, 142, 75.5)],
    '2024-5631-Q28-b': [(6, 101.5, 47.2, 142.5, 60.2)],
    '2024-5631-Q32A-ii-1': [(8, 34, 37.3, 142, 82.6)],
    '2024-5641-Q20A': [(4, 38, 23, 112.5, 62)],
    '2024-5641-Q24-b': [(5, 41, 109.8, 143.5, 120.6)],
    '2024-5641-Q24-d': [(5, 42, 164.5, 150, 191.3)],
    '2024-5641-Q33A': [(8, 41, 100.6, 123, 157.8)],
    '2024-6511-Q34': [(14, 27.8, 157.5, 78.5, 193.2)],
    '2024-6511-Q38A-iii': [(18, 54, 15.4, 91, 61.5)],
    '2024-6531-Q30': [(13, 37, 18.8, 140, 112.2)],
    '2024-6531-Q35B': [(16, 37, 218, 122.5, 249.5)],
    '2024-6541-Q30': [(11, 40, 9.9, 171.6, 81.6)],
    '2024-6541-Q32B': [(13, 40, 93.6, 137, 165.4)],
    '2025-5511-Q28-a': [(12, 30, 170.5, 115, 218.7, (53, 211.3, 59, 214)), (13, 30, 27, 115, 75.5, (49, 69.2, 58, 70.7))],
    '2025-5521-Q26-b': [(10, 41.4, 201.6, 176.4, 245.6, (41, 201, 47.4, 206.7))],
    '2025-5521-Q33B-ii-1': [(19, 67, 153.5, 149, 195.5)],
    '2025-5541-Q32B-ii-I': [(17, 52, 100.9, 125, 153.6), (17, 52, 167.4, 125, 220.6)],
    '2025-5551-Q22-a-d1': [(5, 45, 165, 160, 192.7), (5, 42, 202.5, 176.5, 238)],
    '2025-5551-Q25-d1': [(7, 41, 99, 172, 174, (40, 97, 173, 99.4), (40, 97, 106.5, 122.5), (75, 121, 84, 125.3))],
    '2025-5551-Q25-d2': [(7, 41, 178.2, 146, 220.3, (93.6, 218.4, 101, 221))],
    '2025-5551-Q31A-ii': [(11, 62, 178.5, 107, 215, (60, 177, 84.2, 180.4))],
    '2025-5551-Q32A-ii-I': [(13, 77.4, 139.2, 139.6, 188.2), (13, 41.5, 247.4, 137, 253.6)],
    '2025-5551-Q32A-ii-II': [(13, 41.5, 204.5, 140, 253.1)],
    '2025-5561-Q20': [(5, 34.7, 113.6, 147.6, 177.6)],
    '2025-5561-Q26': [(9, 34.8, 46.8, 172.3, 99, (99.6, 42, 112, 94.2))],
    '2025-5561-Q32A-i': [(14, 43.8, 76.9, 146, 140)],
    '2025-5571-Q33A-i': [(15, 40.5, 220.9, 151.8, 267)],
    '2025-5611-Q21-a': [(4, 31.5, 13.3, 100, 45)],
    '2025-5611-Q26B-c': [(5, 24.5, 189.5, 106.5, 209.3)],
    '2025-5621-Q30-a': [(6, 29, 102.5, 94, 137.3)],
    '2025-5621-Q33A': [(8, 27.3, 119.5, 167.5, 177.5)],
    '2025-5621-Q33B-a-iii': [(9, 29, 13.6, 138.5, 33.2)],
    '2025-5641-Q29B-b-ii': [(4, 22.5, 242, 77, 259.2, (22, 242.5, 33.6, 249.7))],
    '2025-5651-Q32B-ii': [(7, 33, 124.8, 67.5, 150.2, (28, 124, 34.1, 131))],
    '2025-5661-Q33A-i': [(7, 23.5, 203.3, 70.5, 249.3, (60, 211.3, 73, 215.4))],
    '2025-5661-Q33B-i-I': [(8, 28.5, 28.5, 72, 39)],
    '2025-6511-Q27': [(11, 30, 71, 119, 149.5)],
    '2025-6511-Q31': [(15, 118.6, 33.4, 182, 66.5)],
    '2025-6521-Q21B': [(8, 30, 240.8, 102, 256.3)],
    '2025-6521-Q28': [(13, 28.2, 25.4, 151, 132)],
    '2025-6541-Q36-i': [(18, 34, 230, 182, 285.5)],
    '2025-6571-Q24': [(10, 33, 54, 184, 111)],
    '2025-6571-Q30': [(14, 30.3, 27.2, 103.5, 110.7)],
    '2026-5511-Q21': [(6, 73, 169.5, 121, 204.4)],
    '2026-5511-Q22A-a': [(7, 75, 70, 128, 113.5)],
    '2026-5511-Q22B-a': [(8, 74, 33, 119, 67.3)],
    '2026-5511-Q25-b': [(9, 78, 176, 116, 204.2)],
    '2026-5511-Q27-a': [(11, 68, 26, 140, 62.5)],
    '2026-5511-Q31A-a': [(12, 82, 157.3, 127, 185)],
    '2026-5511-Q32A-a': [(15, 72, 87, 130, 118)],
    '2026-5511-Q32A-b': [(16, 69, 26.5, 133, 53), (16, 78, 168.5, 141, 202)],
    '2026-5511-Q32B-a': [(17, 68, 43, 129, 79)],
    '2026-5511-Q33B-a': [(19, 71, 14, 132, 48), (19, 71, 53, 128, 80)],
    '2026-5521-Q25B': [(9, 45.4, 183, 156, 218.3, (106, 182, 118, 186)), (10, 119, 79, 153, 110)],
    '2026-5521-Q31A-a-d2': [(13, 58, 107.5, 149, 135.5)],
    '2026-5521-Q32A-a': [(15, 59, 46, 134, 90)],
    '2026-5521-Q33A-a': [(17, 62, 52, 134, 111)],
    '2026-5521-Q33B-i': [(18, 58, 59, 130, 125)],
    '2026-5531-Q25-a': [(8, 58, 18.5, 120, 40)],
    '2026-5531-Q28': [(9, 44, 54.6, 96, 87.7), (9, 44, 98.3, 93, 135.5)],
    '2026-5531-Q32B-i': [(13, 54, 22, 122, 53)],
    '2026-5531-Q33B-i': [(14, 51, 132, 117, 160)],
    '2026-5541-Q18B-i': [(5, 48, 29, 157, 98, (47, 27, 53, 33))],
    '2026-5541-Q19': [(5, 48, 137, 83, 162)],
    '2026-5541-Q20': [(6, 52, 50, 117, 104)],
    '2026-5541-Q22-d2': [(7, 63, 85, 129, 133.2, (45, 132.5, 78, 137))],
    '2026-5541-Q28': [(11, 64, 137, 146, 173.5), (12, 46, 29, 128, 94)],
    '2026-5541-Q31A-ii': [(13, 60, 153, 133, 196)],
    '2026-5541-Q31A-iii': [(14, 69, 98, 140, 168), (15, 57, 29, 122, 82.5)],
    '2026-5541-Q31B-i': [(15, 73.5, 156.5, 136, 182)],
    '2026-5541-Q32B-i': [(18, 47.4, 34, 163, 74.5, (46, 31, 54, 37))],
    '2026-5551-Q18-a': [(6, 80, 36.5, 152, 67.2), (6, 85, 109, 159, 143)],
    '2026-5551-Q18-b': [(6, 79.5, 67.2, 152, 97), (6, 84, 148, 159, 180)],
    '2026-5551-Q20': [(7, 52.5, 120.3, 141, 153)],
    '2026-5551-Q26B-i': [(13, 85, 52, 151, 97)],
    '2026-5551-Q28': [(14, 67, 38.4, 158, 79, (99, 77.3, 107, 80)), (14, 60, 129.5, 150, 205, (92, 128, 100, 131.2))],
    '2026-5551-Q31A-i': [(16, 69, 63.5, 129, 135)],
    '2026-5551-Q31A-ii': [(17, 68, 29, 147, 95.5)],
    '2026-5551-Q31B-i': [(18, 80, 43, 142, 67.5)],
    '2026-5551-Q32A-i': [(19, 52, 110.5, 161, 156, (51, 108, 60, 113))],
    '2026-5551-Q33A-i-I': [(22, 64, 47.5, 146, 96)],
    '2026-5551-Q33B-i': [(23, 61, 121, 156, 182, (110, 172, 170, 184))],
}
NOTHING = {                                          # flagged by its words, but the board draws nothing there
    '2025-5651-Q17B': 'the board pasted no drawing here but a second formula, which the key sets in type',
}


def by_hand(sub, fid, b):
    """(image, box) of a place set by hand, all its ink as printed, without the rules of the scheme's table"""
    g, k = page(sub, fid, b[0]), DPI / 25.4
    x0, y0, x1, y1 = (int(round(v * k)) for v in b[1:5])
    if 'page' in b[5:]:                                       # a pasted picture whose own edge carries ink: straight from the page
        px = pymupdf.open(index()[sub][fid])[b[0] - 1].get_pixmap(dpi=DPI, colorspace=pymupdf.csGRAY); a = np.frombuffer(px.samples, np.uint8).reshape(px.height, px.width)
        return np.pad(a[y0:y1, x0:x1], 12, constant_values=255), [x0, y0, x1, y1]
    im = g.im[y0:y1, x0:x1].copy()
    im[ndimage.binary_dilation(g.rule[y0:y1, x0:x1], iterations=2)] = 255
    for w in b[5:]:
        a = [max(0, int(round(v * k)) - o) for v, o in zip(w, (x0, y0, x0, y0))]
        im[a[1]:a[3], a[0]:a[2]] = 255
    im[im >= 250] = 255
    lab, n = ndimage.label(im < 225, structure=np.ones((3, 3)))
    size = np.bincount(lab.ravel(), minlength=n + 1)
    size[0] = 0
    ys, xs = np.where((size >= 20)[lab])
    t = int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1
    return np.pad(im[t[1]:t[3], t[0]:t[2]], 12, constant_values=255), [x0 + t[0], y0 + t[1], x0 + t[2], y0 + t[3]]


def row_of(sub, fid, p, y):
    """the question number printed last at or above this height, looking back over at most four pages"""
    for back in range(5):
        g = page(sub, fid, p - back) if p - back >= 1 else None
        if g is None:
            return None
        ns = [t for t in g.numbers() if back or t[0] <= y]
        if ns:
            return ns[-1][1]
    return None


# ------------------------------------------------------------------ jobs and the log

def read_log():
    if not os.path.exists(LOG):
        return []
    with open(LOG, newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f))


def dump(rows):
    tmp = f'{LOG}.{os.getpid()}'
    with open(tmp, 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, LOG_COLS)
        w.writeheader()
        w.writerows(rows)
    os.replace(tmp, LOG)


def write_log(sub, uid, rows):
    """the rows of one uid, in place of its old ones; the file is written new each time, so a stopped run leaves a good log"""
    os.makedirs(WORK, exist_ok=True)
    with open(LOG + '.lock', 'w') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        have = [r for r in read_log() if not (r['sub'] == sub and r['uid'] == uid)]
        have += [{c: r.get(c, '') for c in LOG_COLS} for r in rows]
        have.sort(key=lambda r: (r['sub'], r['uid'], int(r['k'] or 0)))
        dump(have)


def save_png(img, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    a = np.round(img.astype(float) / 255 * 15).astype(np.uint8)
    im = Image.fromarray(a, 'P')
    im.putpalette([int(round(i / 15 * 255)) for i in range(16) for _ in range(3)])
    tmp = f'{path}.{os.getpid()}.tmp'
    im.save(tmp, 'PNG', optimize=True, bits=4, dpi=(DPI, DPI))
    os.replace(tmp, path)


_Q = {}


def question(sub, l):
    r = vault(sub).by[l['instance_id']]
    k = (sub, r['paper_id'], r['q_no'], l['file_id'])
    if k not in _Q:
        if len(_Q) > 40:
            _Q.clear()
        _Q[k] = Question(sub, r['paper_id'], r['q_no'], l['file_id'])
    return _Q[k]


def cut_uid(sub, uid):
    """cut and log every drawing of one uid's scheme -> its log rows"""
    rows, where = [], {}
    k = 0

    def fail(why, l=None):
        rows.append({'sub': sub, 'uid': uid, 'k': str(len(rows) + 1), 'path': '', 'page': l['source_page'] if l else '', 'box': '', 'ok': 'n', 'note': why, 'same_as': ''})
    lines = needs(sub, [uid]).get(uid, [])
    if uid in NOTHING:
        fail(NOTHING[uid], lines[0])
        lines = []
    elif uid in BY_HAND:
        fid = next(o['file_id'] for o in (origin(sub, l) for l in lines) if o)
        for k, b in enumerate(BY_HAND[uid], 1):
            img, box = by_hand(sub, fid, b)
            path = os.path.join('figures', sub, f'MS-{uid}-{k}.png')
            save_png(img, os.path.join(ROOT, path))
            rows.append({'sub': sub, 'uid': uid, 'k': str(k), 'path': path, 'page': str(b[0]), 'box': ' '.join(map(str, box)), 'width_mm': f'{img.shape[1] * MM:.1f}',
                         'height_mm': f'{img.shape[0] * MM:.1f}', 'ok': 'y', 'note': 'place set by hand', 'same_as': ''})
        lines = []
    for l0 in lines:
        l = origin(sub, l0)
        if l is None:
            fail('the board printed no scheme for this question (line worked out by the miner)', l0)
            continue
        if l is not l0 and difflib.SequenceMatcher(None, l0['step_text'], l['step_text'], autojunk=False).ratio() < 0.7:
            fail(f"the board printed no scheme for this question; the line was worked out from {l['instance_id']}, whose drawing shows something else", l0)
            continue
        if l['file_id'] not in index()[sub]:
            fail('the scheme PDF is in no repository here: ' + next((f"{f['year']} {f['exam']} {f['paper_code']}, {f['name']}" for f in load_table(sub, 'l1/FILES.csv') if f['file_id'] == l['file_id']), l['file_id']), l0)
            continue
        Q = question(sub, l)
        i = next(j for j, x in enumerate(Q.L) if x['award_id'] == l['award_id'])
        gs, shared = Q.groups(i), ''
        if not gs:                                   # a formula or an arrow pasted into a typed line
            gs = [(x['p'], x['more']) for x, t in zip(Q.items, Q.at) if t == i and 'draw' not in x and x['more']]
        if not gs:                                   # one drawing for several lines of one cell
            near = [j for j in range(len(Q.L)) if j != i and Q.d[j] and abs(j - i) <= 3 and Q.L[j]['source_page'] == l['source_page'] and Q.groups(j)
                    and (Q.L[j]['instance_id'] == l['instance_id'] or 'in one cell' in l['step_text'] or 'one graph' in l['step_text'] + Q.L[j]['step_text'])]
            near.sort(key=lambda j: (Q.L[j]['instance_id'] != l['instance_id'], abs(j - i), j))
            if near:
                gs, shared, i = Q.groups(near[0]), 'the drawing of the line beside it', near[0]
        if not gs:
            other = [t for t in re.findall(r'\bp(\d{1,2})\b', l['step_text']) if t != l['source_page']]
            fail('no drawing found on the page' + (f'; the scheme line names page {other[0]}' if other else ''), l0)
            continue
        for p, ds in gs:
            img, box, bad, note = cut(sub, Q, i, p, ds)
            key = (l['file_id'], p, tuple(box))
            if key in where:                         # the same drawing again: two lines of this uid, one picture
                continue
            k += 1
            path = os.path.join('figures', sub, f'MS-{uid}-{k}.png')
            save_png(img, os.path.join(ROOT, path))
            where[key] = path
            rows.append({'sub': sub, 'uid': uid, 'k': str(k), 'path': path, 'page': str(p), 'box': ' '.join(map(str, box)), 'width_mm': f'{img.shape[1] * MM:.1f}',
                         'height_mm': f'{img.shape[0] * MM:.1f}', 'ok': 'n' if bad else 'y', 'note': '; '.join(bad + note + ([shared] if shared else [])), 'same_as': ''})
    write_log(sub, uid, rows)
    return rows


def twins():
    """write into same_as the first picture of the log that is the same to the last byte"""
    with open(LOG + '.lock', 'w') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        rows, first = read_log(), {}
        for r in rows:
            fn = os.path.join(ROOT, r['path'])
            if r['path'] and os.path.exists(fn):
                with open(fn, 'rb') as f:
                    t = first.setdefault(hashlib.sha1(f.read()).hexdigest(), r['path'])
                r['same_as'] = t if t != r['path'] else ''
        dump(rows)


def scheme_pictures(sub, uids, redo=False):
    """{uid: [dict(path, page, width_mm, height_mm, ok, note, k, same_as, uid)]} in the order of the scheme's lines; cuts what the log does not hold yet"""
    have = collections.defaultdict(list)
    for r in read_log():
        if r['sub'] == sub:
            have[r['uid']].append(r)
    out = {}
    need = {}
    for u in uids:
        w, _ = shown(sub, u)
        need[u] = w
    for w in dict.fromkeys(need.values()):                   # a uid that needs no picture any more leaves the log
        if w in have and not needs(sub, [w]):
            for r in have.pop(w):
                if re.fullmatch(rf'figures/{sub}/MS-{re.escape(w)}-\d+\.png', r['path']) and os.path.exists(os.path.join(ROOT, r['path'])):
                    os.remove(os.path.join(ROOT, r['path']))
            write_log(sub, w, [])
    todo = [w for w in dict.fromkeys(need.values()) if needs(sub, [w]) and (redo or w not in have or any(
        r['path'] and not (r['path'].startswith(f'figures/{sub}/MS-{w}-') and os.path.exists(os.path.join(ROOT, r['path']))) for r in have[w]))]
    v = vault(sub)
    todo.sort(key=lambda w: (v.steps[w][0]['file_id'], v.by[w]['paper_id'], int(v.by[w]['q_no']), w))
    for w in todo:
        old = {r['path'] for r in have[w] if r['path']}
        have[w] = cut_uid(sub, w)
        for path in old - {r['path'] for r in have[w]}:      # a picture that is no longer one of this uid's
            if re.fullmatch(rf'figures/{sub}/MS-{re.escape(w)}-\d+\.png', path) and os.path.exists(os.path.join(ROOT, path)):
                os.remove(os.path.join(ROOT, path))
    other = [(u, [dict(r, uid=u) for r in have[w]]) for u, w in need.items() if u != w and have.get(w)]
    other = [(u, rows) for u, rows in other if todo or [r['path'] for r in have.get(u, [])] != [r['path'] for r in rows]]
    for u, rows in other:                                    # a uid that shows another row's scheme is found in the log by its own name too
        write_log(sub, u, rows)
    if todo or other:
        twins()
    for u, w in need.items():
        if have.get(w):
            out[u] = [dict(r, path=os.path.join(ROOT, r['path']) if r['path'] else '', width_mm=float(r.get('width_mm') or 0), height_mm=float(r.get('height_mm') or 0)) for r in have[w]]
    return out


# ------------------------------------------------------------------ contact sheets

def sheets(sub, uids, name, per=12):
    """12 pictures a sheet with the uid, the size and the vault's description -> the files written"""
    from PIL import ImageDraw, ImageFont
    os.makedirs(SHEETS, exist_ok=True)
    ft = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 13)
    fb = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 14)
    log = collections.defaultdict(list)
    for r in read_log():
        if r['sub'] == sub:
            log[r['uid']].append(r)
    cells = [(u, r) for u in dict.fromkeys(shown(sub, u)[0] for u in uids) for r in log.get(u, []) if r['path']]
    files = []
    for f in glob.glob(os.path.join(SHEETS, f'{name}-*.png')):
        os.remove(f)
    CW, CH = 520, 400
    for s in range(0, len(cells), per):
        part = cells[s:s + per]
        sh = Image.new('RGB', (3 * CW, ((len(part) + 2) // 3) * CH), 'white')
        d = ImageDraw.Draw(sh)
        for i, (u, r) in enumerate(part):
            X, Y = (i % 3) * CW, (i // 3) * CH
            d.rectangle([X, Y, X + CW - 1, Y + CH - 1], outline=(170, 170, 170))
            d.text((X + 6, Y + 4), f"{u} #{r['k']}  {float(r['width_mm']):.0f}x{float(r['height_mm']):.0f}  {r['ok']}" + ('  =' if r['same_as'] else ''), font=fb, fill=(0, 90, 0) if r['ok'] == 'y' else (200, 0, 0))
            im = Image.open(os.path.join(ROOT, r['path'])).convert('L')
            z = min((CW - 20) / im.width, 268 / im.height, 0.75)
            im = im.resize((max(1, int(im.width * z)), max(1, int(im.height * z))), Image.LANCZOS)
            sh.paste(im, (X + 10, Y + 26))
            d.rectangle([X + 9, Y + 25, X + 10 + im.width, Y + 26 + im.height], outline=(120, 170, 255))
            t = ' // '.join(l['step_text'] + (' ALT ' + l['alt_accepted'] if is_drawn(sub, l) == 'alt' else '') for l in needs(sub, [u]).get(u, []))
            t = f"[{r['note']}] " * bool(r['note']) + t
            line, y = '', Y + 298
            for w in t.split():
                if d.textlength(line + ' ' + w, font=ft) > CW - 14:
                    d.text((X + 6, y), line, font=ft, fill=(60, 60, 60))
                    line, y = '', y + 16
                    if y > Y + CH - 18:
                        break
                line = (line + ' ' + w).strip()
            else:
                d.text((X + 6, y), line, font=ft, fill=(60, 60, 60))
        fn = os.path.join(SHEETS, f'{name}-{s // per + 1:02d}.png')
        sh.save(fn)
        files.append(fn)
    return files


# ------------------------------------------------------------------ command line

def mock_uids(sub):
    import mocks
    return list(dict.fromkeys(u for papers in mocks.Mocks(sub).plans.values() for p in papers for us in p['sides'].values() for u in us))


UIDS = {'bank': bank_uids, 'papers': paper_uids, 'mocks': mock_uids}


def main(a):
    if not a:
        print(__doc__)
        return
    cmd, a = a[0], a[1:]
    if cmd == 'index':
        build_index()
        return
    if cmd == 'report':
        rows = read_log()
        for sub in SUBS:
            rs = [r for r in rows if r['sub'] == sub]
            for nm, fn in UIDS.items():
                us = {shown(sub, u)[0] for u in needs(sub, fn(sub))}
                mine = [r for r in rs if r['uid'] in us]
                bad = sorted({r['uid'] for r in mine if r['ok'] != 'y'})
                print(f"{sub} {nm}: {len(us)} uids need a picture, {len({r['uid'] for r in mine})} done, {sum(r['ok'] == 'y' for r in mine)} pictures ok, "
                      f"{sum(r['ok'] != 'y' for r in mine)} not" + (': ' + ' '.join(bad) if bad else ''))
        return
    sub = a[0]
    which = [x for x in a[1:] if x in UIDS] or ['bank', 'papers']
    named = [x for x in a[1:] if x in vault(sub).by]
    us = named or [u for w in which for u in UIDS[w](sub)]; us = list(dict.fromkeys(us + lenders(sub, us)))
    if cmd == 'need':
        for w in which:
            all_ = UIDS[w](sub)
            print(f'{sub} {w}: {len(all_)} uids, {len(needs(sub, all_))} need a picture')
    elif cmd == 'cut':
        got = scheme_pictures(sub, us, redo='--redo' in a)
        rows = [r for x in {k: v for k, v in got.items()}.values() for r in x]
        print(f"{sub} {'named' if named else ' '.join(which)}: {len(got)} uids, {sum(r['ok'] == 'y' for r in rows)} pictures ok, {sum(r['ok'] != 'y' for r in rows)} not")
    elif cmd == 'sheets':
        for f in sheets(sub, us, f"{sub}-{'named' if named else '-'.join(which)}"):
            print(f)
    else:
        print(__doc__)


if __name__ == '__main__':
    main(sys.argv[1:])
