#!/usr/bin/env python3
"""qrender.py - one question, and one printed scheme, as HTML for sheet.py: the same in the bank, the prediction papers, the mocks and
every KEY (MI-00 D17, D18).

    question(v, rows)            the question typeset from the vault's own words; None when its rows can't be put together word for word
                                 (then print the board's own picture of it: crop())
    crop(sub, figure_id)         the board's own print from crops.py, redrawn at 400 dpi from the same box of the same PDF
    key(v, rows, pics)           the printed scheme: every line with its marks, the board's drawings, other accepted answers once
    marks(x)                     0.5 -> ½, 1.5 -> 1½

Nothing is reworded. What is left out are the miner's reading notes in brackets ("(printed 1/2 + 1/2 in one cell)"); a "(sic …)" stays as
a small note, and a described drawing stays as a note where the picture itself couldn't be cut."""
import collections, csv, functools, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path[:0] = [p for p in (HERE, os.path.join(ROOT, 'tools')) if p not in sys.path]
import chemtext, mathtext, sheet                          # noqa: E402

LAB = r'\((?:[a-hA-H]|[ivx]{1,4}|[IVX]{1,4}|\d)\)'
LABEL = re.compile(LAB + '$')
LEAD = re.compile(rf'((?:{LAB}\s*)+)(.*)$', re.S)
SERIES = ['abcdefgh', 'ABCDEFGH', ['i', 'ii', 'iii', 'iv', 'v', 'vi', 'vii'], ['I', 'II', 'III', 'IV', 'V', 'VI', 'VII'], '12345678']


def tx(sub, s):
    s = ' '.join(s.split()); h = chemtext.html(s) if sub == 'CHE' else mathtext.html(s, sub)
    return ''.join(x if x.startswith('<tex') else re.sub(r'(?:(?<=\S)|^) (?=[:?!;](?:[\s<]|$))', '\u00a0', x) for x in re.split(r'(<tex.*?</tex>)', h, flags=re.S))      # "equal to :" the board puts a space there; the sign never starts a line


def marks(x):
    x = float(x); n = int(x)
    return ('½' if n == 0 else f'{n}½') if x - n == .5 else (str(n) if x == n else f'{x:g}')


# ------------------------------------------------------------------------------------------------------------- the question
def isl(t):
    return bool(LABEL.match(t))


def together(stems):
    """the rows of one printed question as its paragraphs: a lead the vault repeats on every row is printed once, as the board did"""
    T = [s.split() for s in stems]; out = [T[0]]; cut = []
    for a, b in zip(T, T[1:]):
        if b == a or a[:len(b)] == b:
            continue
        if b[:len(a)] == a:
            out[-1] = out[-1] + b[len(a):]; continue
        n = 0
        while n < min(len(a), len(b)) and a[n] == b[n]:
            n += 1
        k = n
        while k and not (isl(b[k]) and k < len(a) and isl(a[k])):
            k -= 1
        if k == 0 and n >= 4:
            return None
        if k and len(out) == 1:
            cut.append(k)
        out.append(b[k:])
    first, res, i = out[0], [], 0
    for k in sorted(set(cut)):
        if all(isl(t) for t in first[i:k]):
            continue                                          # "(b) (i) Write …": the labels stay in one line
        res.append(first[i:k]); i = k
    return [' '.join(x) for x in res + [first[i:]] + out[1:] if x]


def closing(stems, ps):
    """(the paragraphs, the closing sentence): "Justify your answer." that the vault repeats on every part stands once, after the last"""
    T = [s.split() for s in stems]
    if len(T) < 2 or len(ps) < 2:
        return ps, ''
    n = 0
    while n < min(map(len, T)) - 1 and len({t[-1 - n] for t in T}) == 1:
        n += 1
    while n and T[0][-n - 1][-1] not in '.?:!)' or n and T[0][-n][:1].islower():
        n -= 1
    if n < 2 or any(isl(x) for x in T[0][-n:]):
        return ps, ''
    end = ' '.join(T[0][-n:])
    if not re.search(r"\byour\b|\babove\b|\beach\b|\bsupport\b|\bboth\b|^[\[(]|^(?:Given|Take|Use|Justify|Explain why|Give reasons?)\b", end):
        return ps, ''                                         # "Give one example." can stand in every part of the board's print
    cut = [p[:-len(end)].rstrip() if p.endswith(end) and p != end else p for p in ps]
    return (cut, end) if sum(a != b for a, b in zip(ps, cut)) == len(T) and all(cut) else (ps, '')


def series(p):
    """a paragraph cut before (i), (ii), (iii) … when the first of them follows a colon or a full stop, or opens the paragraph"""
    t = p.split(); at = []
    for S in SERIES:
        names = [f'({x})' for x in S]
        if names[0] not in t:
            continue
        i = t.index(names[0]); pos = [i]
        for x in names[1:]:
            j = next((q for q in range(pos[-1] + 1, len(t)) if t[q] == x), None)
            if j is None:
                break
            pos.append(j)
        if len(pos) < 2:
            continue
        head = i == 0 or all(isl(x) for x in t[:i])
        if (head and all(t[q - 1][-1] in '.?:;)]!' or t[q - 1] == 'OR' for q in pos[1:])) or (not head and t[i - 1][-1] in ':?.' and t[i - 1] != 'Fig.'):
            at += pos if not head else pos[1:]
    at = sorted(set(at)); out, i = [], 0
    for q in at:
        if q > i and not all(isl(x) for x in t[i:q]):
            out.append(' '.join(t[i:q])); i = q
    return out + [' '.join(t[i:])]


def opened(ps):
    """a label inside a paragraph, when the next one of its row opens a later paragraph, opens a line too: "… : (a) x" before "(b) y" """
    head = lambda p: re.findall(r'\((\w+)\)', LEAD.match(p).group(1)) if LEAD.match(p) else []
    out = list(ps); i = 0
    while i < len(out):
        t = out[i].split(); later = [head(p) for p in out[i + 1:]]
        for q in range(1, len(t)):
            if not isl(t[q]) or all(isl(x) for x in t[:q]) or q == len(t) - 1:
                continue
            n = t[q][1:-1]; k = ltype(n); j = STEP[k].index(n) + 1 if k >= 0 else 99; nxt = STEP[k][j] if j < len(STEP[k]) and k >= 0 else None
            if nxt and any(nxt in h[:2] for h in later) and not any(n in h[:1] for h in later[:next(x for x, h in enumerate(later) if nxt in h[:2])]):
                out[i:i + 1] = [' '.join(t[:q]), ' '.join(t[q:])]; break
        i += 1
    return out


def alone(p, inner):
    """a part shown without its neighbours keeps its label at the head of a line: "(b) The rate … : (i) How …" """
    t = p.split(); q = next((k for k in range(1, len(t) - 1) if t[k] in inner and not all(isl(x) for x in t[:k])), 0)
    if q and (re.fullmatch('[a-z]+,?', t[q - 1]) or any(isl(x) and ltype(x[1:-1]) == ltype(t[q][1:-1]) for x in t[q + 1:])):
        return [p]                                            # "the products of (i) lactose, (ii) maltose": a list inside the sentence
    return [' '.join(t[:q]), ' '.join(t[q:])] if q else [p]


def para(sub, p, deep=0):
    m = LEAD.match(p)
    if m and m.group(2):
        two = len(re.findall(LAB, m.group(1))) > 1
        return f'<div class="pt{f" in{deep}" if deep else ""}"{" style=" + chr(34) + "padding-left:18mm;text-indent:-18mm" + chr(34) if two else ""}><b{" class=" + chr(34) + "two" + chr(34) if two else ""}>{sheet.esc(" ".join(re.findall(LAB, m.group(1))))}</b>{tx(sub, m.group(2))}</div>'
    return f'<p>{tx(sub, p)}</p>'


def levels(ps):
    """how deep each paragraph stands: "(a) (i) …", "(ii) …", "(b) …" are 0, 1, 0"""
    out, at = [], []
    for p in ps:
        m = LEAD.match(p); ls = [x for x in re.findall(r'\((\w+)\)', m.group(1))] if m and m.group(2) else []
        if not ls:
            out.append(0); continue
        k = ltype(ls[0]); d = at.index(k) if k in at else len(at) if at else 0
        at = at[:d] + [ltype(x) for x in ls]; out.append(min(d, 2))
    return out


def options(sub, s):
    o = [re.match(r'\s*([A-D])\)\s*(.*)', x, re.S) for x in s.split(' | ')]
    if not s.strip():
        return ''
    if len(o) != 4 or not all(o):
        return None
    say = sheet.esc if all(re.fullmatch('[IVX]+', x.group(2).strip()) for x in o) else lambda x: tx(sub, x)       # I, II, III, IV are numerals
    size = max(len(re.sub(r'<[^>]*>|[\\{}^_]', '', x.group(2))) for x in o); frac = any('/' in x.group(2) for x in o)
    cls = ('four' if size <= 12 else 'two' if size <= 46 else 'one') + (' tall' if frac else '')
    return f'<div class="opts {cls}">' + ''.join(f'<div><b>({x.group(1)})</b>{say(x.group(2))}</div>' for x in o) + '</div>'


DESCRIBED = re.compile(r'\b(?:printed|drawn|pasted|legible|crop|blurred|picture|image|shaded in)\b', re.I)


def own(t):
    """the board's words of a stem or its options without the miner's "(sic)"; None where the vault only describes what is printed"""
    if re.search(r'\[(?:table|figure|graph|diagram|picture)\b|\[[^\]]*(?:\bdrawn\b|\bF-\d{4}C?-\w)', t):
        return None
    out, i = [], 0
    for a, b in groups(t):
        x = t[a + 1:b - 1].strip()
        if re.match(r'sic\b', x):
            out.append(t[i:a].rstrip()); i = b
        elif DESCRIBED.search(x):
            return None
    t = (''.join(out) + t[i:]).strip(); m = re.match(rf'(?:{LAB}\s*)+', t)
    return re.sub(r'\)\(', ') (', m.group(0)) + t[m.end():] if m else t       # "(a)(i) Draw" -> "(a) (i) Draw"


def misprint(rows):
    """does the board's print of this question hold a slip the miner marked?"""
    _fixes(); return any(re.search(r'\(sic\b', r['stem'] + (r['options'] or '')) or r['instance_id'] in _SLIPS for r in rows)


def slipword(rows):
    """where the board's slip stands: in the wording, or where print-fixes.csv says"""
    _fixes(); return next((_SLIPS[r['instance_id']] for r in rows if r['instance_id'] in _SLIPS), 'wording')


def sidelabel(rows):
    """the side's own name where its stem opens with it, "a" of "(a) …" or "A" of "(A) …" (not the label of a part (a)), else nothing"""
    r = rows[0]; m = re.match(r'\(([a-zA-Z])\)', printed(r, r['stem'] or '').strip())
    return m.group(1) if m and r['side'] and m.group(1).lower() == r['side'].lower() and (path(r)[:1] or [''])[0] != m.group(1) else ''


_SLIPS = {}


@functools.lru_cache(None)
def _fixes():
    p = os.path.join(ROOT, 'instructor', 'predictions', '2027', 'print-fixes.csv'); out = collections.defaultdict(list)
    for x in csv.DictReader(open(p, encoding='utf-8')) if os.path.exists(p) else ():
        if x['find']:
            out[x['uid']].append((x['find'], x['put'], x['why'].startswith('KEY')))
        else:
            _SLIPS[x['uid']] = x['put'] or 'wording'          # no words to change: the board's own slip in this question's wording, seen by a reader
    return out


def printed(r, t, key=False):
    """the words as the board prints them, where the vault's notation can't tell: "1 x 10^-10" and "10^-10" are both 1e-10 there (print-fixes.csv);
    a row whose reason begins with KEY is for the scheme lines, every other one for the question"""
    for a, b, k in _fixes().get(r['instance_id'], ()):
        t = t.replace(a, b) if k == key else t
    return t


def question(v, rows, side=''):
    """HTML of the question's words and answers, or None"""
    sub = v.sub; st = [own(printed(r, r['stem'])) for r in rows]; op = [own(printed(r, r['options'] or '')) for r in rows]
    if None in st + op or any('...' in s for s in st) or any(r.get('case_id') for r in rows):
        return None
    if sidelabel(rows):                                       # "(a) …" and "(b) …" only name the two sides of a choice
        st = [s.split(None, 1)[1] if s.split()[0].lower() == f'({rows[0]["side"].lower()})' and len(s.split()) > 1 else s for s in st]
    if len(rows) == 1 and st[0].startswith('Assertion (A)'):
        m = re.match(r'Assertion \(A\)\s*:?\s*(.*?)\s*Reason \(R\)\s*:?\s*(.*)$', st[0], re.S)
        return m and f'<p><b>Assertion (A):</b> {tx(sub, m.group(1))}</p><p><b>Reason (R):</b> {tx(sub, m.group(2))}</p>'
    ps = together(st)
    if ps is None:
        return None
    ps, end = closing(st, opened([q for p in ps for q in series(p)])); inner = {f'({path(r)[-1]})' for r in rows if len(path(r)) > 1}; ps = [q for p in ps for q in alone(p, inner)]; body = ''.join(para(sub, q, d) for q, d in zip(ps, levels(ps))) + (f'<p>{tx(sub, end)}</p>' if end else ''); ops = [options(sub, o) for o in op]
    if any(o is None for o in ops) or (any(ops) and len(rows) > 1):
        return None
    return body + ''.join(ops)


# ------------------------------------------------------------------------------------------------------------- the board's own print
@functools.lru_cache(None)
def _log():
    p = os.path.join(ROOT, 'work', 'crops', 'log.csv')
    return {r['figure_id']: r for r in csv.DictReader(open(p, encoding='utf-8'))}


@functools.lru_cache(None)
def _index():
    return json.load(open(os.path.join(ROOT, 'work', 'crops', 'index.json'), encoding='utf-8'))


def cut_png(sub, fid):
    """the crop of crops.py: the one kept in figures/, else the ready one of the mocks (not in git), else the one its check didn't pass"""
    for p in (os.path.join('figures', sub, fid + '.png'), os.path.join('work', 'crops', 'ready', sub, fid + '.png'), os.path.join('work', 'crops', 'ready', sub, 'failed-' + fid + '.png')):
        if os.path.exists(os.path.join(ROOT, p)):
            return os.path.join(ROOT, p)
    raise FileNotFoundError(fid)


@functools.lru_cache(None)
def _often(doc):
    """the images of a paper that stand on more than two of its pages: watermarks and logos, no pictures of a question"""
    import pymupdf
    c = collections.Counter(x for g in pymupdf.open(doc) for x in {i[0] for i in g.get_images()}); return {x for x, n in c.items() if n > 2}


def photos(doc, page, box):
    """the pictures set on the page inside this box (points): their pale tones belong to them. Not the scan of a page, not a watermark"""
    import pymupdf
    A = page.rect.get_area(); out = []
    for i in page.get_image_info(xrefs=True):
        b = pymupdf.Rect(i['bbox']); c = b & box
        if i['xref'] not in _often(doc) and b.get_area() < .35 * A and not c.is_empty and c.get_area() > 100:
            out.append(c)
    return out


def sharp(sub, fid, up=2):
    """the crop again at 400 dpi: same boxes, and ink only where the cleaned 200 dpi crop has ink"""
    out = os.path.join(ROOT, 'work', 'crops', 'sharp', sub, fid + '.png'); low_p = cut_png(sub, fid)
    if os.path.exists(out) and os.path.getmtime(out) >= os.path.getmtime(low_p):
        return out
    import numpy as np, pymupdf
    from PIL import Image
    from scipy import ndimage
    low = np.asarray(Image.open(low_p).convert('L')); r = _log().get(fid); pid = re.match(r'QN-(.*)-Q\d+[AB]?$', fid).group(1); doc = _index()[sub].get(pid)
    os.makedirs(os.path.dirname(out), exist_ok=True)

    def plain():
        Image.fromarray(low).resize((low.shape[1] * up, low.shape[0] * up), Image.LANCZOS).save(out, optimize=True); return out
    if not r or not doc:
        return plain()
    d = pymupdf.open(doc); rows = [np.full((6 * up, low.shape[1] * up), 255, np.uint8)]; k = 72 / 200; keep = []
    boxes = [tuple(map(int, b)) for b in re.findall(r'p(\d+):\((\d+),(\d+),(\d+),(\d+)\)', r['crop box'])]
    for i, (p, x0, y0, x1, y1) in enumerate(boxes):
        if i:
            rows.append(np.full((int(4 * 200 / 72) * up, low.shape[1] * up), 255, np.uint8))
        pm = d[p - 1].get_pixmap(dpi=200 * up, colorspace=pymupdf.csGRAY, clip=pymupdf.Rect(x0 * k, y0 * k, x1 * k, y1 * k))
        a = np.frombuffer(pm.samples, np.uint8).reshape(pm.height, pm.stride)[:, :pm.width]; w = np.full(((y1 - y0) * up, low.shape[1] * up), 255, np.uint8)
        h, b = min(a.shape[0], w.shape[0]), min(a.shape[1], w.shape[1]); w[:h, :b] = a[:h, :b]
        for c in photos(doc, d[p - 1], pymupdf.Rect(x0 * k, y0 * k, x1 * k, y1 * k)):
            z = 200 * up / 72; t = sum(x.shape[0] for x in rows); keep.append((t + int((c.y0 - y0 * k) * z), t + int((c.y1 - y0 * k) * z), int((c.x0 - x0 * k) * z), int((c.x1 - x0 * k) * z)))
        rows.append(w)
    hi = np.vstack(rows + [np.full((6 * up, low.shape[1] * up), 255, np.uint8)])
    if hi.shape != (low.shape[0] * up, low.shape[1] * up):
        return plain()
    raw = hi; hi = hi.copy(); hi[hi >= 205] = 255
    ink = ndimage.binary_dilation(low < 250, iterations=2); hi[~np.kron(ink, np.ones((up, up), bool))] = 255
    small = hi.reshape(low.shape[0], up, low.shape[1], up).mean((1, 3)); lost = ndimage.binary_opening((low < 150) & (small > 235), iterations=1)
    if lost.any():                                            # a printed label that crops.py had set in: take it from the crop
        z = ndimage.binary_dilation(lost, iterations=8); big = np.asarray(Image.fromarray(low).resize((low.shape[1] * up, low.shape[0] * up), Image.LANCZOS)); m = np.kron(z, np.ones((up, up), bool))
        hi[m] = np.minimum(hi, big)[m]; small = hi.reshape(low.shape[0], up, low.shape[1], up).mean((1, 3))
    if np.abs(small - low.astype(float)).mean() > 9:
        return plain()
    pale = False
    for y0, y1, x0, x1 in keep:                               # a picture keeps its own pale tones
        z = raw[y0:y1, x0:x1]; pale |= bool(((z >= 205) & (z < 250)).mean() > .01); hi[y0:y1, x0:x1] = np.where(z >= 250, 255, z)
    lv = 31 if pale else 15; q = Image.fromarray(np.round(hi / 255 * lv).astype(np.uint8), 'P'); q.putpalette([int(round(i / lv * 255)) for i in range(lv + 1) for _ in range(3)]); q.save(out, optimize=True, bits=8 if pale else 4)
    return out


def crop(sub, fid, scale=.88):
    """the board's print at `scale` of its own size (its type then stands as large as ours)"""
    from PIL import Image
    w = Image.open(cut_png(sub, fid)).width / 200 * 25.4 * scale; P = pieces(sharp(sub, fid), w)
    return f'<div class="crop{" tall" if len(P) > 1 else ""}">{"".join(sheet.img(p, f"{w:.1f}mm") for p in P)}</div>'


TALL, LEAST, MOST = 105, 13, 85                             # mm on our page: a print higher than TALL may go over a page, in pieces of LEAST or more; one higher than MOST is cut again
PART = re.compile(r"^[\[(|{G@]*[ivxl1I|]{0,4}[)\]}](?=\W|$|[A-Z])|^[\[(|{]*(?:[ivxl1]{1,4}|[IVX]{1,4}|[a-e]|Q|\d)[)\]}](?=\W|$|[A-Z])|^(?:OR|Or)$")
CHOICE = re.compile(r"^[\[(|{]*[A-D][)\]}]")


def _words(path):
    """the words of a picture with their places in pixels, read once and kept beside it"""
    fn = path[:-4] + '.words.json'
    if not os.path.exists(fn) or os.path.getmtime(fn) < os.path.getmtime(path):
        import crops
        with open(path, 'rb') as f:
            ws = [[round(x * 400 / 72) for x in w[:4]] + [w[4]] for w in crops.ocr_words(f.read(), dpi=400)]
        with open(fn, 'w', encoding='utf-8') as f:
            json.dump(ws, f)
    return json.load(open(fn, encoding='utf-8'))


def pieces(path, mm):
    """a print higher than TALL in pieces, so that a page ends between two parts or paragraphs of the question: never inside a sentence, never between the
    four options, never behind the word OR. Cut in the middle of a blank row whose neighbours are single lines of print (never beside or inside a drawing,
    a table or a tall formula)"""
    import numpy as np
    from PIL import Image
    im = Image.open(path); k = mm / im.width
    if im.height * k <= TALL:
        return [path]
    a = np.asarray(im.convert('L')) < 150; ink = a.any(1); e = np.flatnonzero(np.diff(np.r_[False, ink, False].astype(int))); L = []
    for b in zip(e[::2], e[1::2]):                           # dots, bars and accents belong to their line
        if L and (b[0] - L[-1][1]) * k < .75:
            L[-1][1] = b[1]
        else:
            L.append(list(b))
    W = _words(path); X = []
    for y0, y1 in L:
        c = np.flatnonzero(a[y0:y1].any(0)); w = sorted(x for x in W if y0 <= (x[1] + x[3]) / 2 <= y1); X.append((c[0], c[-1], w[0][4] if w else '', ' '.join(x[4] for x in w)))
    right = np.percentile([x[1] for x in X], 90); left = min(x[0] for x in X); one = lambda b: (b[1] - b[0]) * k <= 8
    letters = [bool(CHOICE.match(x[2])) for x in X]; small = [re.match(r'[\[(|{]*([a-d])[)\]}]', x[2]) for x in X]; C = []
    for i in range(len(L) - 1):
        (x, y), (p, q) = (L[i], L[i + 1]), (X[i], X[i + 1]); gap = (y[0] - x[1]) * k
        if gap < 1.3 or not one(y) or re.fullmatch(r'(?:OR|Or)', p[3].strip()):
            continue
        listed = letters[i + 1] or small[i + 1] and small[i + 1].group(1) != 'a' and any(small[j] and small[j].group(1) == 'a' for j in range(max(0, i - 4), i + 1)) and any(m and m.group(1) == 'd' for m in small[i + 1:i + 6])
        short = p[1] < right - .1 * (right - left); part = bool(PART.match(q[2])) and not listed
        if not one(x) and not (part and gap >= 2.5):          # below a drawing only where a new part or the word OR stands
            continue
        on = not part and not listed and p[1] > right - .25 * (right - left) and not re.search(r'[.?!:;]\W*$', p[3])
        if on and re.match(r'\W*[a-z]', q[3]):
            continue                                          # the sentence goes on in the next line
        if part and re.match(r'[\[(|{]*(?:i|l|1|I|a|A)[)\]}]', q[2]) and any(PART.match(X[j][2]) for j in range(max(0, i - 1), i + 1)):
            continue                                          # "(b) (i) Give reasons:" is never left without its first part
        if part and '/MAT/' in path and re.match(r'[\[(|{]*(?:i|l|1|I|a|A)[)\]}]', q[2]) and re.search(r':\W*$', p[3]):
            j = i                                             # "Based on the above, answer the following:" goes with part (i): the cut comes before that sentence
            while j > 0 and i - j < 3 and X[j - 1][1] >= right - .1 * (right - left) and not re.search(r'[.?!:]\W*$', X[j - 1][3]):
                j -= 1
            if j > 0 and (L[j][0] - L[j - 1][1]) * k >= 1.3:
                C.append((0, (L[j - 1][1] + L[j][0]) // 2))
            continue
        C.append((-1 if re.fullmatch(r'\W*(?:OR|Or)\W*', q[3]) else 0 if part else 9 if listed else 3 if on else 1 if short else 2, (x[1] + y[0]) // 2))        # 3: the next line begins with a formula or a name, but the sentence goes on
    cuts = []
    for kind, most in ((-1, 0), (0, 0), (1, MOST), (2, MOST + 25), (3, MOST + 25), (9, 235)):           # before the word OR first, then parts, paragraphs, sentences, options
        for z, c in C:
            E = sorted([0] + cuts + [im.height]); n = next(q for q, t in enumerate(E) if t > c); lo, hi = E[n - 1], E[n]
            if z == kind and (hi - lo) * k > most and min(c - lo, hi - c) * k >= (LEAST if kind < 2 else 24):
                cuts.append(c)
    cuts.sort(); P = list(zip([0] + cuts, cuts + [im.height])); out = []
    for i, (a0, b0) in enumerate(P):
        p = f'{path[:-4]}.{i + 1}of{len(P)}-{a0}-{b0}.png'
        if not os.path.exists(p) or os.path.getmtime(p) < os.path.getmtime(path):
            im.crop((0, a0, im.width, b0)).save(p, optimize=True)
        out.append(p)
    return out


# ------------------------------------------------------------------------------------------------------------- the scheme
def groups(t):
    """(start, end) of every outermost bracket (…)"""
    out, depth, a = [], 0, 0
    for i, c in enumerate(t):
        if c == '(':
            a, depth = (i, 1) if not depth else (a, depth + 1)
        elif c == ')' and depth:
            depth -= 1
            if not depth:
                out.append((a, i + 1))
    return out


WORDS = re.compile(r'\b(printed|drawn|pasted|legible|sic|this row|the paper|crop|image|picture|no equation|names? not|scheme)\b|\binferred split|\bof its own\b|\bis written\b|\bp\d+\b|\bmarks? (?:cell|column)', re.I)
CLERK = re.compile(r'\bcell\b|\bof (?:its|their) own\b|^(?:hand-)?drawn$|^pasted pictures?$|\bpasted patch$|\bnames? not (?:printed|given)|^box\b|\bfoot of\b|\bthis row\b|\bp\d+\b|\bmarks? column'
                   r'|\bprinted (?:just |a little |about |level |two |once |one )?(?:beside|level|between|below|above|under|over|lines|in the marks|with no|on the|as one|to the|after|before|against|at the|here|twice|in brackets|in bold|separately)'
                   r'|^(?:its|the|their|each|first|second|two|one|both) (?:\w+ )?(?:mark|half|halves|½|1/2|0\.5|1|0\.5s|marks)\b.*|^printed [\d½/. x×+,=&and]+\b.*|\binferred split|^no equation|^in a pasted picture|^pasted (?:[\w-]+ ){0,3}(?:picture|patch|image|photo)|^low-res(?:olution)? (?:\w+ )?(?:picture|patch|image)|\bprint(?:s|ed) as a (?:dash|hyphen|dot|full stop|comma)\b|^the image does not decide|^equation a pasted|\bwatermark|^a white patch|^line marks kept|^use$|^table$'
                   r'|^printed as (?:a )?(?:two|three)-column|^printed (?:in one|with a) brace|^printed "|^printed with its mark|^printed label|^stray\b|^(?:four |five |two |three )?(?:structures?|reactions?|ring|rings) drawn$'
                   r'|^no key letter|^the OR side is|^the scheme labels|^the scheme prints a label|^identification; marks|^marks from|^loss \d+ of \d+$|^line \d+ of|^given in order', re.I)
FORMULA = re.compile(r'[-−+*/\s\d.]*(?:p(?:\d|_\w+)[-−+*/\s\d.]*)*[-−+*/][-−+*/\s\d.]*(?:p(?:\d|_\w+)[-−+*/\s\d.]*)+')      # (p0 - p_s): pressures, not page numbers
SEEN = collections.Counter()


def lines(s):
    """a long pattern written over several lines (the line ends and their indents don't count, every other space does)"""
    return re.compile(''.join(x.strip() for x in s.splitlines()), re.I)


# more of the miner's notes on where a mark stands on the page, how a label is printed, how the box above the scheme splits: nothing the board tells the student
SPOT = lines(r"""^(?:its|their|the|this|one|each|first|second|third|two|three|both|half|½|1½|a|an|OR|printed|with|and)\b.*\b(?:half|halves|1/2|0\.5s?|1s?|2|mark|marks|brace|bracket)\b.*\b(?:sits?|stands?|printed|beside|level|between|low|just (?:above|below)|on the blank line)\b
    |^½ .*\bbeside\b|^half\b.*\b(?:level|printed|beside|below|above)\b|^(?:the )?(?:description )?box\b|^cell(?=\s+[\d½])|^\d+ ?\([AB]\) prints\b|^the (?:answer|scheme's) heading prints|^the answer is headed|^the OR side (?:repeats|prints)|^OR printed\b
    |^beside (?:the heading|the brace|no text|this|text)|^one (?:brace|bracket|mark|½|1½)\b|^(?:the three )?matrices labelled|^(?:printed |both )?with no mark of (?:its|their) own|^this set prints|^the line .* is printed with no mark|^the arrows over
    |^axis letter|^x; leftmost|^leftmost label|^one more label|^end of the label|^label blurred|^its raster|^read (?:as|in order|from)|\bread from the\b|\btext layer\b|^labelled \(\w+\) in the scheme|^(?:no )?step labels? printed|^the label \(\w\) is printed
    |^the scheme (?:prints the formula line|prints no \(|gives \(\w+\) no separate)|^equations? \(\d\) and|^takes the question's|^under this heading the scheme|^(?:two|three|four|five|six|\d) (?:½|1/2|0\.5s?) are printed|^the paper prints the split|^printed once\b|^printed (?:label|just|'|as upsilon)|^one minus sign$
    |^(?:X|Cl|Br|OH|NH2|CH3|NO2) drawn (?:below|above|on)|^chains? drawn|^(?:the )?equations? pasted|^printed on (?:this|the same|the) line|^printed in the (?:same|first|second|third) \w+, with the\b|^printed in the same (?:box|cell)|\bwith no text beside\b|^(?:a |the )?(?:caption|label|name|word)s?\b.*\b(?:cut off|unreadable|not legible)|^printed as a (?:\w+ )?(?:picture|photo)|^label printed|^degree sign printed|^no text layer|^faint marks|^scanned$|^pasted picture$|^printed$|^award one mark$|^the \w+ of \w+ overprinted|^every H drawn$|^nothing printed over
    |^no condition printed over|^the (?:drawing|figure|graph) is pasted|^drawn$|^continued$|^flowchart(?:, continued)?$|^\d+ dpi crop$|^scanned\b|^note printed once|^single arrow$|^identification$|^it answers \(|\bfiled under\b|^halves printed|^read at \d+ dpi|^the \d\d/\w+/\d+ scheme prints|^x ticks|^the scheme labels this|^the scheme prints no \(|^textbook extract printed as an image$|^triple bond, printed as|^the question has no part|^its upper end labelled|^its label is|^wording as printed$|^no reaction printed$|^hidden by|^ends? cut off
    |\braster\b|\bglyph\b|\bpasted (?:picture|box)|\bsuperscript (?:height|0)\b|\b400 dpi\b|\b(?:is|as) a picture\b|^printed with a (?:space|superscript)|\bserves both\b|^covers lines?\b|\bcarr(?:y|ies) (?:the )?[\d.]+\b|\bhas its own [\d.]+|\balready has its\b|^given to \(\w+\), as
    |^taken in order|^after the OR|^second bullet|^printed in the line|^y ticks|^the (?:X|P\(X\)) row of|^the 2 here$|^dot, no coord|^two empty boxes|^this column sits|^charges? printed|^the charge printed|^the subscript of|^the labels under|^S_N1 and S_N2 printed|^part \(\w\) carries""")
# a drawing put into words, for the lines whose picture is there or not
DRAWING = lines(r"""^(?:(?:hand-)?drawn\b|(?:[\w-]+ )?structures? drawn\b|(?:figure|diagram|graph|picture|sign chart|number line|flowchart|table|rectangle figure|completed DNA strand|sketch|drawing)s?\b(?=[^;]*:|\s+(?:beside|on|marked|with|printed)\b|$)|with a number line marked|a? ?curved arrows?\b|arrows?\b|triangle ABC with|printed: (?:the|lines?|y =|a |circle|parabola|region)
    |printed below it with no mark of its own: a|sign of f)""")
# a remark of the miner on the scheme's content: worth a small note, never a part of the board's line
REMARK = lines(r"""^inferred\b|\bnot a slip\b|^doubtful key|\bis not (?:written|mentioned|printed|used)\b|^the (?:page|figure|drawing|text|working|set-up|graph|paper|given list|question|axis|length|relation)\b.*\b(?:does not|do not|writes?|labels?|prints?|says?|integrates|marked|asks|shows?|is written)\b
    |^with the correct\b|^the positive half of|^without the\b|\b(?:SA|EQ|Q)-\d|^exact\b|^expansion along\b|^dilute form\b|^[\d.]+ is [\d.]+/2|\bstruck through\b|^in place of\b|^the local \w+;|^given in the question|^Z = 1$|^the product\b|\bthe question does not print\b|^see the (?:first|last|next) line""")
BOARDS = re.compile(r"^\(?(?:answer |or |differences? \()?any (?:one|two|three|four|five|other)\b(?!.*\b(?:above|below) equation)|^correct answer\b|^as per\b|^award\b|^deduct\b|^note\b|^full credit\b", re.I)
VAULTID = re.compile(r"(?:\s*[;,:])?\s*(?:\b(?:see|as in|as|in|and)\s+)*\b(?:SA|EQ|Q)-\d[\w-]*(?:\s+(?:to|and)\s+-?\d+)?")


# the vault's way to write one table or one "any two" list over two marks: "first reason (any two of: (1) …; (2) …)", "second reason from the same list"
LISTED = r'(?:mark|propert(?:y|ies)|point|difference|reason|use|factor|advantage|disadvantage|example|convention|application|characteristic|conclusion|feature|limitation|cause|similarity|condition|way|observation|assumption|drawback|merit|demerit|function|effect|instance|evidence|precaution|equation|diagram)s?'
SPLIT = r'\((?:printed|cell)\b[^()]*(?:\([^()]*\)[^()]*)*\)'                    # "(printed 1/2 + 1/2 in one cell)"
ORDINAL = re.compile(rf'^((?:\(\w+\)\s*)*)(first|second|third|fourth|fifth) (?:of any (?:two|three|four|five) )?{LISTED}\b(.*)$', re.S)      # "First feature …" with a capital is the board's own
SAME = re.compile(r'\bsame (?:lists?|table|difference|cell|pair)\b|\blisted\)|\b(?:list|described) in the line above\b', re.I)
_IN = r"[^()]*(?:\([^()]*(?:\([^()]*\)[^()]*)*\)[^()]*)*"                             # what stands in a bracket, brackets of its own included
LEFT = [re.compile(rf"\s*\((?!{_IN}\b(?:for any|for every|figure|graph)\b)(?:(?:the|a|one) )?(?:(?:first|second|last|one|two|three|both) )?(?:1|1\.5|2|0\.5|1/2|½|half|halves|marks?|cell|column)\b(?={_IN}\b(?:printed|stands?|sits)\b){_IN}\)"),    # where a mark stands, when kept() didn't know it
        re.compile(rf"\s*\((?!{_IN}\b(?:for any|for every|figure|graph)\b)printed (?:0\.5|1/2|1) ?\+ ?(?:0\.5|1/2|1)\b{_IN}\)"),
        re.compile(r"(?<=[A-H]=)\s*drawn:")]
CUT = [re.compile(r"(?:;\s*|(?<=\))\s+)printed [\d/½ +x()]+(?: in one cell)?$"), re.compile(r"(?<=\)) printed below the table"), re.compile(r"the two halves stand beside the working printed after 'Alternatively'\s*(?:\([^()]*\))?:\s*"),
       re.compile(r";\s*marks as printed beside the lines\b.*$", re.S), re.compile(r"\s*[;(][^;()]*\bQ-QUEUE\b[^;()]*\)?$"), re.compile(rf";\s*first [a-z]+ {SPLIT}$"),
       re.compile(r"^second half of the same cell:\s*")]


def again(t):
    """does this line only say that the list or table of the line before carries one more mark?"""
    m = ORDINAL.match(t.strip()); return bool(m and m.group(2).lower() != 'first' and SAME.search(re.split(r':\s', m.group(3), maxsplit=1)[0]))


def listline(t):
    """a line of a list without the miner's count in front: the board's list as it stands, or this line's own point"""
    m = ORDINAL.match(t.strip())
    if not m:
        return t
    many = re.search(r'\bany (two|three|four|five)\b', ' '.join(re.findall(SPLIT, m.group(3))), re.I); x = re.sub(rf'^\s*{SPLIT}', '', m.group(3)).strip(); x = re.sub(rf'\s*{SPLIT}(?=:|$)', '', x).strip()
    a = re.match(r'\((any \w+ of): (.*)\)$', x, re.S | re.I); b = re.match(r'\(((?:[^()]|\([^()]*\))*?\(any \w+\)\s*:.*)\)$', x, re.S | re.I); c = re.match(r'(?:of|for|in|between|with|from)\b[^:]{0,120}:\s+(.*)$|,?[^:,(]{0,60}?,? any \w+[^:(]{0,60}:\s+(.*)$', x, re.S | re.I)
    x = f'{a.group(1)[0].upper()}{a.group(1)[1:]}: {a.group(2)}' if a else b.group(1) if b else (c.group(1) or c.group(2)) if c else x.lstrip(':,. ')
    x = re.sub(rf'^{SPLIT}\s*', '', x).strip(); x += f' (any {many.group(1).lower()})' if many and x and not re.search(r'\bany (?:two|three|four|five)\b', x, re.I) else ''
    return m.group(1) + x if x else t


ASIDE = re.compile(r"\s*\[((?:the scheme|scheme|the OR|figure printed|figure beside|sign chart|sign of f|graph printed|number line|textbook extract|flowchart|completed DNA|triple bond, printed)[^\[\]]*(?:\[[^\]]*\][^\[\]]*)*)\]")


PRODOT = re.compile(r'(?<![A-Za-z]{3})(?<=[\w)\]^]) \. (?=[(\[]|(?:log|ln|sin|cos|tan|sec|cot|cosec|vec|sqrt|Delta)\b|[A-Za-z](?:_|\b|\^)|d[a-z]\b|-?\d|e\^)')      # K_f . (W_B/M_B), V . I: a product, no full stop


# notes that only tell how the scheme's page looks
LOOKS = re.compile(r'\bprinted (?:as|with) (?:a )?r\w+ dot\b|^(?!so printed).*\bprinted as (?:a|the) (?:l\w+ o|c\w+ p\w+)$|^(?!so printed)[^;]*\bcarries a \w+ printed as an e\w+ b\w+$|^this line opens page|^no [^;:]{2,60} drawn$|^printed as ten to the power\b|\bprinted double-\w+$|^printed with the \w+ s\w+$|^sic: a \w+ \w+ as printed$|^(?!drawing)[^;:]{3,40}(?<! is) drawn$|^ring drawn\b|\bover the (?:arrow|first|second|third)\b[^;:]*\bunder it$')
# where on the scheme's page something stands: of no use in a KEY, and never the board's words
PLACE = [(re.compile(x), y) for x, y in (
    (r'^Note \(printed (?:below|once|under|above)[^()]*(?:\([^()]*\)[^()]*)*\): ', 'Note: '), (r'^As the Note printed below [^:]*: with', 'With'),
    (r';\s*the scheme(?:\'s)? \w+ (?:\w+\)(?:, | and )?)+ answer the paper\'s (?:\(\w+\)(?:, | and )?)+', ''),
    (r'\s*\(the scheme(?:\'s)? \w+ (?:\w+\)(?:, | and )?)+ answer the paper\'s (?:\(\w+\)(?:, | and )?)+\)', ''), (r'\s*\(the \(\w+\) side prints no \(\w+\) label\)', ''),
    (r'^((?:\(\w+\)\s*)*\(\w{1,4})\s+\)', r'\1)'), (r'^\s*,\s+(?=[a-z])', ''), (r'\(\s+(?=[a-z])', '('),
    (r'\s*\(sic: labelled \(?\w+\)? for the paper\'s \(\w+\)\)', ''), (r'\s*[(\[]sic[;:,]\s*the paper\'s part is (?:\(\w+\)\s*)+[)\]]', ''), (r',\s+,\s*', ', '),
    (r'\s*\(no [^()]*\bprinted (?:over|above|below) the arrow[^()]*(?:\([^()]*\)[^()]*)*\)', ''),
    (r'\(Note printed below \([ivx]+\), for the whole question: ', '(Note for the whole question: '),
    (r'; printed below it with no mark of its own: ', '; '),
    (r'; the cell is printed beside the .*? line and the \([ivx]+\) line has no mark(?: of its own)?', ''),
    (r'; stray letters? [^;]*printed beside the [^;]*$', ''),
    (r'\s*\(the line [^;]*? is printed with no mark; the [\d½/]+ is printed beside [^;]*\)$', ''),
    (r'\s*[(\[][^()\[\]]*\bdrawn on p(?:age )?\s?\d+[^()\[\]]*[)\]]', ''))]


def clean(t, pic=False):
    """(the board's words, [notes worth keeping]): the miner's notes leave the line. What only says where a mark stands is dropped, a drawing put into
    words becomes a note where the picture isn't there (pic), a remark on the content becomes a small note"""
    notes, out, i = [], [], 0
    if re.match(r'(?:\(\w+\)\s*)*(?:the )?(?:1|2|½|1½|1/2|0\.5)?\s*printed at the (?:foot|top|head) of p\d+\b.*\bwith no text beside it', t):
        return '(the board prints this mark with no words beside it)', []
    for c in CUT:
        t = c.sub('', t)
    for c, p in PLACE:
        t = c.sub(p, t)
    t = listline(t)

    m = re.match(r'(\([A-H]\)\s*)?\(?([a-h])\)\s*(.*?)\s*\(printed label \(\2\) for ([A-H])\)', t)
    if m:                                                    # the scheme's (b), (c) for the compounds B and C of its first line
        t = f'{m[4]} = {m[3]}{t[m.end():]}'

    def kept(x):
        """None when the bracket is the board's own, else (words that go back into the line, what is worth keeping of the note)"""
        if FORMULA.fullmatch(x):
            return None
        if re.match(r'pasted low-res (?:patch|picture)', x):
            return '', ''
        arrow = re.search(r'above the arrow|below it|over the arrow|under the arrow|beside the (?:downward |upward )?arrow', x) and not re.search(r'\bpasted\b|legible|\bmark is\b|\bpaper asks\b|\bprinted at the\b|\bwith no mark of its own\b', x)
        if arrow or BOARDS.match(x) and not WORDS.search(x) or not (WORDS.search(x) or SPOT.search(x) or REMARK.search(x) or DRAWING.match(x) and re.search(r':|\bbeside\b|\bmarked\b|^sign|^curved|^a curved', x)):
            return None
        back, keep, boxed, slip = [], [], False, bool(re.match(r'sic\b', x)); parts = [x] if re.match(r'inferred\b|doubtful key', x, re.I) else re.split(r';\s+', x); drawn = False
        for k, p in enumerate(parts):
            q = re.sub(r'(?<=\w),\s+(?:in a )?pasted (?:[\w-]+ ){0,2}pictures?$', '', p.strip().rstrip('.')); q = re.sub(r'^sic,\s*', 'sic; ', q)
            if slip:                                         # the board's own slip and what was meant: kept whole
                q = VAULTID.sub('', re.sub(r',? see Q\d+[AB]?(?:-\w+)*', '', q)).strip(' ,;:')
                if q and not re.search(r'\btext layer\b|^checked in Python|^read (?:at|from)\b|\bstruck\b', q):
                    keep.append('so printed' if q == 'sic' else 'meant: ' + q if k == 1 and len(q) < 25 and ':' not in q else re.sub(r'^sic;\s*', 'so printed; ', q))
                continue
            q = re.sub(r'^(\(?any (?:one|two|three|four|five|six)\)?)\s+printed (?:once |only )?(?:below|after|beside|under|above|at)\b.*$', r'\1', q, flags=re.I)
            if BOARDS.match(q):
                back.append(q.strip('()') if q.count('(') == q.count(')') else q); continue
            q = re.sub(r'^printed: (?=award|deduct)', '', q)
            boxed = boxed or bool(re.match(r'(?:the )?(?:description )?box\b|cell\s+[\d½]|this set prints|under this heading the scheme', q, re.I))
            if boxed and not q.startswith('sic'):
                continue                                     # how the box above the scheme splits the marks, to the end of the bracket
            if q in ('downward arrow', 'upward arrow') or not q.startswith('sic') and 'struck through' not in q and (CLERK.search(q) or SPOT.search(q)):
                if re.match(r'printed: |printed below it with no mark of its own: a', q) and DRAWING.match(q):
                    pass
                else:
                    continue
            if DRAWING.match(q) or drawn and not REMARK.search(q) and not q.startswith('sic'):
                drawn = True                                 # the rest of a described drawing belongs to it
                if not pic:
                    q = re.sub(r'^(?:(?:hand-)?drawn|printed below it with no mark of its own|printed|with a(?= number line)|number line printed(?=:)|(?:figure|diagram|graph|picture|drawing)s?(?: (?:printed )?beside)?(?: lines? [IVX, -]+)?)\s*[:,;]?\s*', '', q, flags=re.I)
                    if q and q not in ('beside', 'pasted', 'pasted picture', 'pasted pictures', 'scanned', 'flowchart'):
                        keep.append(q if keep and keep[-1].startswith('drawing: ') else 'drawing: ' + q)
                continue
            q = re.sub(r'^inferred(?: split)?\s*:\s*', 'worked out: ', q); q = VAULTID.sub('', q).strip(' ,;:')
            if len(q) > 2:
                keep.append('so printed' if q == 'sic' else re.sub(r'^sic;\s*', 'so printed; ', re.sub(r'^(rounded|truncated) in the scheme, not a slip', r'\1', q)))
        return '; '.join(back), '; '.join(keep)

    def aside(m):
        k = kept(m.group(1)) or ('', m.group(1))
        if k[1]:
            notes.append(k[1])
        return ''
    t = ASIDE.sub(aside, t)
    for a, b in groups(t):
        k = None if (t[b:b + 1] in ('/', '^', '_') or t[a - 1:a] == '/') and not re.search(r'[A-Za-z]{3}|^p\d+$', t[a + 1:b - 1]) else kept(t[a + 1:b - 1].strip())        # (p1 V1)/(p2 V2): a formula
        if k is None:
            continue
        out.append(t[i:a].rstrip() + (f' ({k[0]})' if k[0] else '')); i = b
        if k[1]:
            notes.append(k[1]); SEEN[re.sub(r'[\d.]+', '#', ' '.join(k[1].split()[:5]))] += 1
    say = lambda m: '(meant: ' + m.group(1) + ')' if len(m.group(1)) < 32 and ':' not in m.group(1) else '(so printed; ' + m.group(1) + ')'
    plainly = lambda x: re.sub(r'\(sic[;,]\s*', '(so printed; ', re.sub(r'\(sic[;,]\s*([^()]*)\)', say, re.sub(r'^\(\(sic\)\s*(?=\()|\s*[(\[]sic[)\]]', '', x)))       # no "sic" is left standing in a KEY
    t = plainly(''.join(out) + t[i:])
    for c in LEFT:
        t = c.sub('', t)
    return re.sub(r'\s+(?=[.,;:])', '', PRODOT.sub('\x00', ' '.join(t.split()))).replace('\x00', ' . ').strip(' ;'), [plainly(n) for n in notes if not LOOKS.search(n)]


def path(r):
    """the part's own label, piece by piece: part "i-II" -> ["i", "II"]; "d1", "d2" are demands the board doesn't label"""
    return [x for x in (r.get('part') or '').split('-') if x and not re.fullmatch(r'd\d+', x)]


SMALL = r'\(?(?:[a-hA-H]|[ivx]{1,4}|[IVX]{1,4}|\d)\)'                        # "(a)" and "a)"
CHAIN = re.compile(rf'\s*((?:OR|Or)\b\s*:?\s*)?((?:{SMALL}\s*)+)(?=\S)')
STEP = ([*'abcdefgh'], ['i', 'ii', 'iii', 'iv', 'v', 'vi', 'vii', 'viii'], ['I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII'], [*'12345678'], [*'ABCDEFGH'])


def ltype(x):
    """the row of labels a label belongs to: a, i, I, 1 or A"""
    return next((k for k, s in enumerate(STEP) if x in s), -1)


def picks(r):
    return r['q_type'] in ('MCQ', 'AR') or bool((r['options'] or '').strip())


def chain(t):
    """[(label, end of it)] at the head of a line, and where the word OR before them ends"""
    m = CHAIN.match(t)
    return ([(x.group(1), m.start(2) + x.end()) for x in re.finditer(r'\(?(\w+)\)\s*', m.group(2))], m.start(2) if m.group(1) else 0) if m else ([], 0)


def bare(t, r, first=True, others=()):
    """(a scheme line without the labels that already stand beside or above it, '' or the other label the scheme gives this part).
    others: the row's other lines; a label whose next one also opens a line there belongs to a list inside the part and stays"""
    if any(re.match(rf'\s*\({x}\)\s', t) and all(re.search(rf'\s\({y}\)\s', t) for y in z) for x, z in (('i', ('ii', 'iii')), ('a', ('b', 'c')))):
        return t, ''                                          # a whole list (i) … (ii) … (iii) … inside this part: its first label stays
    mine = path(r); side = {r['side'], r['side'].lower()} - {''}; ls, cut = chain(t); wrong = ''
    if not ls:
        return (re.sub(r'^\s*(?:OR|Or)\b\s*:?\s+(?=\S)', '', t) if first and 'B' in side else t), ''
    if picks(r) and re.fullmatch('[A-Da-d]', ls[-1][0]) and not t[ls[-1][1]:].startswith('('):
        ls = ls[:-1]                                          # the last one is the answer itself
    if len(ls) > 1 and t[ls[-1][1]:].startswith('/'):
        ls = ls[:-1]                                          # "(b) (b)/…": the second one is what the question asks for
    heads = {x for o in others for x, _ in chain(o)[0][:2]}; cut = cut if first and 'B' in side else 0

    def listed(n):
        k = ltype(n); s = STEP[k] if k >= 0 else []; i = s.index(n) + 1 if n in s else 99
        return i < len(s) and s[i] in heads and s[i] not in mine
    for n, e in ls:
        if n in mine and not listed(n) or n in side:
            cut = e
        elif first and mine and not listed(n) and (n.lower() in [x.lower() for x in mine]):
            cut = e                                           # "(i)" in the scheme for the paper's "(I)"
        elif first and mine and not listed(n) and ltype(n) in [ltype(x) for x in mine] and not {x for x, _ in ls} & {x for x in mine if ltype(x) == ltype(n)}:
            cut, wrong = e, n
        else:
            break
    return t[cut:].lstrip(), wrong


def chosen(sub, r, t):
    """the words of the option an answer letter names"""
    m = re.fullmatch(r'\(?([A-Da-d])\)?\.?', t.strip())
    if not m:
        return ''
    k = m.group(1).upper()
    if r['q_type'] == 'AR' or r['stem'].startswith('Assertion'):
        return dict(A='both true, and R explains A', B='both true, but R does not explain A', C='A is true, R is false', D='both are false' if sub == 'PHY' else 'A is false, R is true')[k]
    o = dict(re.findall(r'([A-D])\)\s*(.*?)(?=\s*\|\s*[A-D]\)|$)', r['options'] or '', re.S)); x = own(o.get(k, '')) or ''
    return '' if len(o) != 4 or not x or re.search(r'\b(?:figure|drawn|graph|structure|curve|picture|circuit|diagram)\b', x) else sheet.esc(x) if all(re.fullmatch('[IVX]+', y.strip()) for y in o.values()) else tx(sub, x)


@functools.lru_cache(None)
def _inner(sub):
    """the questions with a choice inside: parts everybody answers, and a part with two sides"""
    from milib import Vault
    S = collections.defaultdict(set)
    for r in Vault(sub).I:
        S[r['paper_id'], r['q_no']].add(r['side'])
    return {k for k, s in S.items() if '' in s and s & {'A', 'B'}}


def name(sub, r):
    """the label of a part as the board prints it: (i), (b)(ii), and (iii)(a) for one side of a choice inside a question"""
    p = path(r)
    if r['side'] and (r['paper_id'], r['q_no']) in _inner(sub):
        m = re.match(rf'(?:{LAB}\s*)+', (r['stem'] or '').strip()); ls = re.findall(r'\((\w+)\)', m.group(0)) if m else []; s = r['side'].lower()
        if s in [x.lower() for x in ls[1:]] and s not in [x.lower() for x in p]:
            i = next(k for k, x in enumerate(ls) if k and x.lower() == s); p = p[:i] + [ls[i]] + p[i:]
    return ''.join(f'({sheet.esc(x)})' for x in p)


def worked(v, r, s):
    """a line the board has not printed for this question: worked out (INFERRED), or taken over from the scheme of another question and fitted to this one"""
    if not s['provenance'].startswith('TRANSFERRED:'):
        return s['provenance'] == 'INFERRED'
    aid = s['provenance'].split(':', 1)[1]; flat = lambda t: re.sub(r'\s+', '', t).lower().rstrip('.')
    o = next((x for x in v.steps.get(re.sub(r'^SA-|-\d+$', '', aid), []) if x['award_id'] == aid), None)
    return o is None or flat(o['step_text']) != flat(s['step_text'])


def unprinted(v, rows, said=None):
    """what a KEY has to say where the board has published no scheme for a question (MI-02: never without saying so)"""
    from milib import label
    P = [(s['provenance'], worked(v, r, s)) for r in rows for s in v.scheme(r)[0] if s['provenance'] != 'PRINTED']
    if not P or said is not None and said & {'unprinted'}:
        return ''
    if said is not None:
        said.add('unprinted')
    src = []
    for p, _ in P:
        m = re.match(r'TRANSFERRED:SA-(.+)-\d+$', p); u = m and m.group(1)
        if u in v.by:
            l = re.sub(r'\([^)]*\)$', '', label(dict(v.by[u], side='', part=''))).strip()
            src += [l] if l not in src else []
    a = 'The board has published no marking scheme for this question.'
    if src:
        src = sheet.esc('; '.join(src))
        if all(w for _, w in P):
            return f'<p class="small sans">{a} The lines with * are worked out, after the board’s scheme for the same kind of question ({src}).</p>'
        return f'<p class="small sans">{a} The lines are the board’s own for the same kind of question ({src})' + ('; those with * are worked out.' if any(w for _, w in P) else '.') + '</p>'
    return f'<p class="small sans">{a} The lines with * are worked out.</p>'


def slipnote(sub, rows):
    """for a KEY: the board's own slip in the question, and what was meant where the vault says it"""
    N = []
    for r in rows:
        for s in (r['stem'] or '', r['options'] or ''):
            N += [re.sub(r'^so printed;?\s*', '', n) for n in clean(s)[1] if n.startswith('so printed')]
    if not N:
        return ''
    N = [n for n in dict.fromkeys(N) if n]
    return '<p class="small sans">The slip in the question’s wording is the board’s own' + (': ' + '; '.join(tx(sub, n) for n in N) if N else '') + '.</p>'


CARRIED = re.compile(r'TRANSFERRED:SA-(.+)-\d+$')


@functools.lru_cache(None)
def _said():
    """a word of ours beside an answer (key-notes.csv): how the board reads its own question, where a second reading is possible"""
    p = os.path.join(ROOT, 'instructor', 'predictions', '2027', 'key-notes.csv')
    return {x['uid']: x['note'] for x in csv.DictReader(open(p, encoding='utf-8'))} if os.path.exists(p) else {}


@functools.lru_cache(None)
def _lent():
    p = os.path.join(ROOT, 'instructor', 'predictions', '2027', 'drawings-lent.csv')
    return {x['uid']: x['from_uid'] for x in csv.DictReader(open(p, encoding='utf-8'))} if os.path.exists(p) else {}


def lent(v, r, pics):
    """(drawings the board made for the same thing in another scheme, that question's name): for a line of our own that only describes one"""
    u = _lent().get(r['instance_id'])
    if u not in v.by:
        return [], ''
    from milib import label
    return [p for p in pics.get(u, []) if p.get('ok')], re.sub(r'\([^)]*\)$', '', label(dict(v.by[u], side='', part=''))).strip()


def drawings(v, r, pics, st):
    """the board's drawings for a row: its own, else those of the scheme its drawing's line was taken from"""
    own_ = [p for p in pics.get(r['instance_id'], []) if p.get('ok')]
    if own_:
        return own_
    u = [(m.group(1), s['step_text']) for s in st if s['step_kind'] in ('diagram', 'graph') for m in [CARRIED.match(s['provenance'])] if m]
    return [p for x in dict.fromkeys(a for a, _ in u) if fits(v, r['instance_id'], x, [t for a, t in u if a == x]) for p in pics.get(x, []) if p.get('ok')]


def fits(v, uid, src, T):
    """does the other scheme's drawing show what this question's lines describe? By eye where drawings-borrowed.csv says so, else by the words of both"""
    import difflib
    eye = _borrowed().get((uid, src))
    if eye:
        return eye == 'yes'
    n = lambda t: re.sub(r'[^a-z0-9 ]+', ' ', t.lower()).split()
    O = [s['step_text'] for s in v.scheme(v.by[src])[0] if s['step_kind'] in ('diagram', 'graph')] if src in v.by else []
    return max([difflib.SequenceMatcher(None, n(a), n(b)).ratio() for a in T for b in O] or [0]) >= .6


_EYE = None


def _borrowed():
    """instructor/predictions/2027/drawings-borrowed.csv: uid, from_uid, fits (yes or no), why"""
    global _EYE
    if _EYE is None:
        import csv
        f = os.path.join(ROOT, 'instructor', 'predictions', '2027', 'drawings-borrowed.csv')
        _EYE = {(x['uid'], x['from_uid']): x['fits'].strip().lower() for x in csv.DictReader(open(f, encoding='utf-8'))} if os.path.exists(f) else {}
    return _EYE


ALT = re.compile(r'\s*(?:Alternatively|Alternate(?:ly| method)?|Alternative (?:method|solution|answer))\s*(?:\(\s*(?:printed\s*)?([^)]*)\))?\s*:?-?\s*(.*)', re.S | re.I)


FIG = re.compile(r'(?:^|(?<=[;:.] )|(?<=\) ))(?:(?:labelled |neat |ray |circuit |phasor |vector |energy level |energy band |schematic |block |free body )*(?:figure|graph|diagram|sketch)|circuit)(?: [^:;=]{0,40})?:\s[^;]*(?:;\s*|$)', re.I)


PT = r'([A-Z]?\s*\([^()]*(?:\([^()]*\)[^()]*)*\))'; CORNER = re.compile(r'(.*?)(?:(?:[Ff]or (?:correct )?)?[Tt]able:?,? ?(?:of )?)?\s*([Cc]orner [Pp]oints?) (?:and|with) (?:the )?((?:[Vv]alues? of )?[A-Z] = [^:;]+):\s*(' + PT[1:-1] + r'.*)$', re.S)


def cells(sub, t, table=False):
    """a comparison that the scheme prints as a table and the vault writes with bars, as two columns: "Table: A | B: a1 | b1; a2 | b2",
    "1. A: a | B: b", "1. a | 1. b"; None for a cell of electrochemistry, a modulus, a flow chart or anything it can't read for certain"""
    k = re.match(r'(.*?)\b(Corner [Pp]oints?) \| ([^:|]+): ((?:[A-Z]?\s*\([^()]*(?:\([^()]*\)[^()]*)*\)\s+[^;]+(?:;\s*|$)){2,})$', t)
    if k:                                                 # linear programming: "Corner Point | z = 3x + 8y: A(0, 11/2) 44; B(2, 1/2) 10"
        R = [re.match(r'([A-Z]?\s*\([^()]*(?:\([^()]*\)[^()]*)*\))\s+(.+)$', x.strip()) for x in k.group(4).split(';') if x.strip()]
        if all(R):
            return (f'<div>{tx(sub, k.group(1).strip())}</div>' if k.group(1).strip() else '') + '<div style="display:grid;grid-template-columns:max-content max-content;column-gap:9mm;row-gap:.4mm">' \
                + f'<b>{tx(sub, k.group(2))}</b><b>{tx(sub, k.group(3))}</b>' + ''.join(f'<span>{tx(sub, x.group(1))}</span><span>{tx(sub, x.group(2))}</span>' for x in R) + '</div>'
    k = CORNER.match(t)
    if k:                                                     # "corner points and Z = 3x - 4y: A(0, 8) -> -32; B(2, 1) -> 2; …"
        X = [x.strip() for x in k.group(4).split(';') if x.strip()]; R = [re.match(PT + r'\s*(?:->|=|:)?\s*(\S.*)$', x) for x in X]; n = next((i for i, x in enumerate(R) if not x), len(R))
        if n >= 2:
            return (f'<div>{tx(sub, k.group(1).strip())}</div>' if k.group(1).strip() else '') + '<div style="display:grid;grid-template-columns:max-content max-content;column-gap:9mm;row-gap:.4mm">' + f'<b>Corner point</b><b>{tx(sub, k.group(3).strip())}</b>' \
                + ''.join(f'<span>{tx(sub, x.group(1))}</span><span>{tx(sub, x.group(2))}</span>' for x in R[:n]) + '</div>' + (f'<div>{tx(sub, "; ".join(X[n:]))}</div>' if X[n:] else '')
    if ' | ' not in t or re.search(r'\|\||\|\S[^|]*\S\||\((?:aq|s|g|l)\)|\bM\)|log\s*\||->|=>', t):
        return None
    if table and t.count(' | ') == 1 and ':' not in t:       # one more row of the table that the line before began
        return '<div style="display:grid;grid-template-columns:1fr 1fr;column-gap:5mm">' + ''.join(f'<div>{tx(sub, x.strip(" ;"))}</div>' for x in t.split(' | ')) + '</div>'
    t = re.sub(r'^((?:\(\w+\)\s*)?)[Tt]able:\s+(?=[A-Z][^:|]{2,45}:[^|]+ \| [A-Z][^:|]{2,45}:)', r'\1', t)
    m = re.match(r'(.*?)\b[Tt]able:?\s+([^|:]{2,60}?) \| ([^|:;]{2,60}?)(?:, row \d+)?:\s+(.+)$', t)
    q = None if m else re.match(r'([a-z][^:|]{5,60}):\s+(?=[A-Z])(.+)$', t)
    pre, head, body = (m.group(1).strip(), (m.group(2), m.group(3)), m.group(4)) if m else (q.group(1) + ':', None, q.group(2)) if q else ('', None, re.sub(r'^row \d+:\s+', '', t))
    P = body.split(' | '); R = [P[0]]
    for x in P[1:-1]:                                     # "b1; a2": the row ends at the only semicolon, or at the one after a full stop
        c = [y.start() for y in re.finditer(r';\s+', x)]; f = [y for y in c if x[y - 1] == '.']; c = c if len(c) == 1 else f
        if len(c) != 1:
            return None
        R += [x[:c[0]], x[c[0] + 1:].strip()]
    R.append(P[-1])
    if any(not re.search(r'[a-z]{3,}|\w\s*[<>=]\s*\w', x) for x in R):
        return None
    lead = r'((?:\(?\w{1,4}[.)]\s+)*)([A-Z][^:|]{2,45}): (.+)$'
    if not head and not t.startswith('row ') and not (all(re.match(lead, x, re.S) for x in R) or len(R) == 2 and re.match(r'\(?\w{1,3}[.)] ', R[1]) and R[0].split(' ' + R[1].split()[0])[0] != R[0]
                                                      or len(R) == 2 and R[0].split()[0] == R[1].split()[0]):
        return None                                      # without a heading both sides must be built alike

    def cell(x):
        n = None if head else re.match(lead, x, re.S)
        return f'{sheet.esc(n.group(1))}<b>{tx(sub, n.group(2))}:</b> {tx(sub, n.group(3))}' if n else tx(sub, x.strip(' ;'))
    return (f'<div>{tx(sub, pre)}</div>' if pre else '') + '<div style="display:grid;grid-template-columns:1fr 1fr;column-gap:5mm;row-gap:.8mm">' \
        + ''.join(f'<div><b>{tx(sub, h)}</b></div>' for h in head or ()) + ''.join(f'<div>{cell(x)}</div>' for x in R) + '</div>'


def key(v, rows, pics=None, heads=True, parts=0, said=None):
    """the printed scheme of these rows; pics: {uid: [dict(path, width_mm)]}; parts: how many parts the whole question has, when these rows are only
    some of them; said: a set that remembers what this question's KEY has already said"""
    sub, pics, shown = v.sub, pics or {}, set(); out = [unprinted(v, rows, said)]
    lab = heads and max(len(rows), parts) > 1 and any(path(r) for r in rows); last = None

    def row(l, body, mk, near=''):
        out.append(f'<div class="step{" lab" if lab else ""}{near}">' + (f'<div class="lb">{l}</div>' if lab else '') + f'<div class="t">{body}</div><div class="mk">{mk}</div></div>')
    for r in rows:
        st, src = v.scheme(r); mine = drawings(v, r, pics, st); loan, whose = ([], '') if mine else lent(v, r, pics)
        nm = name(sub, r); l = nm if nm != last else ''; last = nm; bars = re.split(r'\s*\|\s*(?=\(?[A-D]\))', r['options'] or '')
        named_ = len(bars) == 4 and all(re.fullmatch(r'\(?[A-D]\)\s*[A-Z]\.?', o.strip()) for o in bars); pair = bool(re.search(r'\bReason ?\(R\)', r['stem'] or ''))

        def up(h):                                            # options that are the letters of a drawing, A and R of an assertion: words, not quantities
            return re.sub(r'<tex>([A-Z])((?:\\text\{[.,;:)]+\})?)</tex>', lambda m: m.group(1) + re.sub(r'\\text\{(.*)\}', r'\1', m.group(2)) if named_ or pair and m.group(1) in 'AR' else m.group(0), h)
        if not st:
            row(l, '<span class="note">The board prints no scheme for this one.</span>', ''); continue
        cnt = collections.Counter(a for a in (printed(r, s['alt_accepted'], True) for s in st) if a); block = [a for a in cnt if cnt[a] > 1 or ALT.match(a)]
        L = []
        for s in st:
            t, notes = clean(printed(r, s['step_text'], True), bool(mine)); a = printed(r, s['alt_accepted'], True)
            if L and (t and L[-1]['t'] == t or again(s['step_text'])):
                L[-1]['m'].append(s['marks']); continue
            L.append(dict(t=t, m=[s['marks']], n=notes, a='' if a in block else a, inf=worked(v, r, s), draw=s['step_kind'] in ('diagram', 'graph')))
        if L and r['instance_id'] in _said():
            L[-1]['n'].append(_said()[r['instance_id']])
        for x, y in zip(L, L[1:]):                            # one cell taken into two lines: its last sentence isn't said twice
            if len(y['t']) > 40 and x['t'].endswith(y['t']) and len(x['t']) > len(y['t']) + 15:
                x['t'] = x['t'][:-len(y['t'])].rstrip()
        if l and path(r) and L and sub == 'MAT':                               # "Let E be … . (i) P(E) = …": the part's name stands beside the line already
            L[0]['t'] = re.sub(rf'(?<=[.;]) \(({re.escape(path(r)[-1])})\) (?=[A-Z])', ' ', L[0]['t'], count=1)
        at = max([i for i, x in enumerate(L) if x['draw'] or FIG.search(x['t'])] or [len(L) - 1])       # the drawing stands right under the line that names it
        grid = ''
        for i, x in enumerate(L):
            mk = ' + '.join(marks(m) for m in x['m'] if re.fullmatch(r'[\d.]+', m)) or '–'
            t, wrong = bare(x['t'], r, i == 0, [y['t'] for y in L if y is not x])
            if wrong:
                x['n'].append(f'the scheme calls this part ({wrong})')
            seen = bool(mine) and (x['draw'] or bool(FIG.search(t)))
            if mine:
                t = '' if x['draw'] else bare(FIG.sub('', t).strip(' ;:'), r, i == 0, [y['t'] for y in L if y is not x])[0]
            elif x['inf'] and (x['draw'] or FIG.search(t)):    # our own line: what the drawing has to show, in full
                t = re.sub(r'^((?:\(\w+\)\s*)*)(?:(?:the )?(?:figure|drawing)\s*:\s*)?', r'\1Drawing: ', t, count=1)
            elif FIG.search(t):                               # a drawing put into words, and no picture of it
                x['n'] = ['drawing: ' + re.sub(r'^[^:]*:\s*', '', m.strip(' ;')) for m in FIG.findall(t)] + x['n']; t = bare(FIG.sub('', t).strip(' ;:'), r, i == 0, [y['t'] for y in L if y is not x])[0]
            m = i == 0 and picks(r) and re.match(r'\(?([A-Da-d])\)?(?=\s|\.?$)\.?\s*', t); c = chosen(sub, r, t) if m else ''
            if m:                                             # an answer letter, always as our papers print the options: (A) to (D)
                rest = t[m.end():].strip(); body = f'<b>({m.group(1).upper()})</b>' + (f' {up(tx(sub, rest))}' if rest else '') + (f' <span class="note">&nbsp;{up(c)}</span>' if c else '')
            else:
                grid = cells(sub, t, grid) if t else ''; body = (grid or tx(sub, t)) if t else ('<span class="note">the drawing below</span>' if mine else '<span class="note">the drawing the question asks for</span>' if x['draw'] else '')
            if sub == 'CHE' and re.search(r'\bdrawn\b', t) and '<span class="note">' not in body:      # the board drew it; the words are the miner's
                body = f'<span class="note">drawn, in words:</span> {body}'
            if x['a']:
                al, an = clean(x['a'], bool(mine)); al = re.sub(r'^(?:or|OR|Or)\s+(?=\S)', '', al[1:-1].strip() if al[:1] == '(' and groups(al)[:1] == [(0, len(al))] else al); body += f' <span class="note">(also accepted: {tx(sub, al)})</span>'; x['n'] += an
            if x['n']:
                body += ''.join(f' <span class="note small{" long" if len(n) > 60 else ""}">[{up(tx(sub, n))}]</span>' for n in x['n'])
            row(l, body, mk + ('*' if x['inf'] else ''), ' near' if (mine or loan) and i == at else ''); l = ''
            for p in loan if i == at else ():
                out.append(f'<div class="fig keep">{sheet.img(p["path"], f"""{min(float(p["width_mm"]), 150):.1f}mm""")}<p class="small sans">The board’s own drawing of it: {sheet.esc(whose)}</p></div>')
            for p in mine if i == at else ():
                if p['path'] in shown or p.get('same_as') in shown:
                    continue
                if p is not mine[0] and (re.search(r'\bOR\b(?! are\b)', ' '.join(s['step_text'] for s in st if s['step_kind'] in ('diagram', 'graph')))
                                         or any(re.search(r'\b(?:graph|figure|diagram|curve|plot)\b', s['alt_accepted'][:60], re.I) for s in st if s['step_kind'] in ('diagram', 'graph'))):
                    out.append('<div class="or">OR</div>')      # two drawings, either of them
                shown |= {p['path'], p.get('same_as') or p['path']}
                out.append(f'<div class="fig keep">{sheet.img(p["path"], f"""{min(float(p["width_mm"]), 150):.1f}mm""")}</div>')
        for a in block:
            m = ALT.match(a)
            t, n = clean(m.group(2) if m else a, bool(mine)); ours = all(worked(v, r, s) for s in st if printed(r, s['alt_accepted'], True) == a); head = ('Another way' if ours else 'Another way the board accepts') if m else 'Note' if ours else 'Note from the scheme'
            t = re.sub(r'^Note\s*:\s*', '', t); t = bare(t, r, False)[0] if m else t; flat = lambda z: re.sub(r'[^a-z0-9]', '', z.lower())
            if not m and flat(t) and flat(t) in flat(' '.join(y['t'] for y in L)):
                continue                                      # the line above says it already
            sp = m and m.group(1) and re.sub(r'(?:^|[,;]\s*)(?:printed\b\s*)?(?:(?:on )?p\d+(?:\s*-\s*p?\d+)?)?(?=\s*(?:$|[,;]))|^printed\s+', '', m.group(1)).strip(' ,;:')
            sp = sp and ' · marks as printed: ' + sheet.esc(sp.replace('1/2', '½').replace('0.5', '½')) if sp and re.match(r'[\d(]', sp) else f' ({tx(sub, sp)})' if sp else ''
            out.append(f'<div class="alt"><b>{head}</b>{sp}: {tx(sub, t)}'
                       + ''.join(f' <span class="note small">[{tx(sub, x)}]</span>' for x in n) + '</div>')
    return ''.join(out)


CSS = """<style>
.pt{padding-left:9mm;text-indent:-9mm;margin:0 0 1.4mm} .pt>b{display:inline-block;min-width:9mm;padding-right:1.4mm;text-indent:0;font-weight:normal} .pt .katex{text-indent:0}
.opts.two{grid-template-columns:1fr 1fr} .crop{margin:0} .q .crop img{margin:.3mm 0 0}
.step{align-items:baseline} .step.lab .lb{flex:none;min-width:13mm;margin-right:-2mm;font-weight:bold} .alt{font-size:9.6pt;color:#333;border-left:.5mm solid #cfcfcf;padding:.3mm 0 .3mm 2.6mm;margin:1mm 0} .note.small{font-size:8.6pt;color:#666} .note.long{display:block;margin-top:.9mm}
.pt,.q p,.opts,.opts div{break-inside:avoid} .opts{break-before:avoid} .fig img{max-width:150mm} .step.near{break-after:avoid} .pt.in1{margin-left:9mm} .pt.in2{margin-left:18mm} .pt>b.two{min-width:18mm}
</style>"""


if __name__ == '__main__':                                    # what clean() keeps and drops over every scheme line of a vault
    from milib import Vault
    for sub in sys.argv[1:] or ['PHY', 'CHE', 'MAT']:
        v = Vault(sub); SEEN.clear(); n = 0
        for st in v.steps.values():
            for s in st:
                clean(s['step_text']); n += 1
        print(sub, n, 'lines;', sum(SEEN.values()), 'notes kept,', len(SEEN), 'kinds')
        for k, c in SEEN.most_common(60):
            print('  ', c, '|', k)
