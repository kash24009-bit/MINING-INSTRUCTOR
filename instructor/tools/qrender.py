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
    s = ' '.join(s.split())
    return chemtext.html(s) if sub == 'CHE' else mathtext.html(s, sub)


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


def para(sub, p):
    m = LEAD.match(p)
    if m and m.group(2):
        return f'<div class="pt"><b>{sheet.esc(m.group(1).strip())}</b>{tx(sub, m.group(2))}</div>'
    return f'<p>{tx(sub, p)}</p>'


def options(sub, s):
    o = [re.match(r'\s*([A-D])\)\s*(.*)', x, re.S) for x in s.split(' | ')]
    if not s.strip():
        return ''
    if len(o) != 4 or not all(o):
        return None
    size = max(len(re.sub(r'<[^>]*>|[\\{}^_]', '', x.group(2))) for x in o); frac = any('/' in x.group(2) for x in o)
    cls = ('four' if size <= 12 else 'two' if size <= 46 else 'one') + (' tall' if frac else '')
    return f'<div class="opts {cls}">' + ''.join(f'<div><b>({x.group(1)})</b>{tx(sub, x.group(2))}</div>' for x in o) + '</div>'


DESCRIBED = re.compile(r'\b(?:printed|drawn|pasted|legible|crop|blurred|picture|image|shaded in)\b', re.I)


def own(t):
    """the board's words of a stem or its options without the miner's "(sic)"; None where the vault only describes what is printed"""
    if re.search(r'\[(?:table|figure|graph|diagram|picture)\b', t):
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
    return any(re.search(r'\(sic\b', r['stem'] + (r['options'] or '')) for r in rows)


def question(v, rows, side=''):
    """HTML of the question's words and answers, or None"""
    sub = v.sub; st = [own(r['stem']) for r in rows]; op = [own(r['options'] or '') for r in rows]
    if None in st + op or any('...' in s for s in st) or any(r.get('case_id') for r in rows):
        return None
    if side:                                                  # "(a) …" and "(b) …" only name the two sides of a choice
        lead = {s.split()[0] for s in st}
        if len(lead) == 1 and re.fullmatch(r'\([abAB]\)', next(iter(lead))) and all(len(s.split()) > 1 for s in st):
            st = [s.split(None, 1)[1] for s in st]
        elif re.fullmatch(r'\([abAB]\)', st[0].split()[0]) and not any(re.match(r'\([abAB]\)', s) for s in st[1:]):
            st[0] = st[0].split(None, 1)[1]
    if len(rows) == 1 and st[0].startswith('Assertion (A)'):
        m = re.match(r'Assertion \(A\)\s*:?\s*(.*?)\s*Reason \(R\)\s*:?\s*(.*)$', st[0], re.S)
        return m and f'<p><b>Assertion (A):</b> {tx(sub, m.group(1))}</p><p><b>Reason (R):</b> {tx(sub, m.group(2))}</p>'
    ps = together(st)
    if ps is None:
        return None
    body = ''.join(para(sub, q) for p in ps for q in series(p)); ops = [options(sub, o) for o in op]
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
    d = pymupdf.open(doc); rows = [np.full((6 * up, low.shape[1] * up), 255, np.uint8)]; k = 72 / 200
    boxes = [tuple(map(int, b)) for b in re.findall(r'p(\d+):\((\d+),(\d+),(\d+),(\d+)\)', r['crop box'])]
    for i, (p, x0, y0, x1, y1) in enumerate(boxes):
        if i:
            rows.append(np.full((int(4 * 200 / 72) * up, low.shape[1] * up), 255, np.uint8))
        pm = d[p - 1].get_pixmap(dpi=200 * up, colorspace=pymupdf.csGRAY, clip=pymupdf.Rect(x0 * k, y0 * k, x1 * k, y1 * k))
        a = np.frombuffer(pm.samples, np.uint8).reshape(pm.height, pm.stride)[:, :pm.width]; w = np.full(((y1 - y0) * up, low.shape[1] * up), 255, np.uint8)
        h, b = min(a.shape[0], w.shape[0]), min(a.shape[1], w.shape[1]); w[:h, :b] = a[:h, :b]; rows.append(w)
    hi = np.vstack(rows + [np.full((6 * up, low.shape[1] * up), 255, np.uint8)])
    if hi.shape != (low.shape[0] * up, low.shape[1] * up):
        return plain()
    hi = hi.copy(); hi[hi >= 205] = 255
    ink = ndimage.binary_dilation(low < 250, iterations=2); hi[~np.kron(ink, np.ones((up, up), bool))] = 255
    small = hi.reshape(low.shape[0], up, low.shape[1], up).mean((1, 3)); lost = ndimage.binary_opening((low < 150) & (small > 235), iterations=1)
    if lost.any():                                            # a printed label that crops.py had set in: take it from the crop
        z = ndimage.binary_dilation(lost, iterations=8); big = np.asarray(Image.fromarray(low).resize((low.shape[1] * up, low.shape[0] * up), Image.LANCZOS)); m = np.kron(z, np.ones((up, up), bool))
        hi[m] = np.minimum(hi, big)[m]; small = hi.reshape(low.shape[0], up, low.shape[1], up).mean((1, 3))
    if np.abs(small - low.astype(float)).mean() > 9:
        return plain()
    lv = 15; q = Image.fromarray(np.round(hi / 255 * lv).astype(np.uint8), 'P'); q.putpalette([int(round(i / lv * 255)) for i in range(lv + 1) for _ in range(3)]); q.save(out, optimize=True, bits=4)
    return out


def crop(sub, fid, scale=.88):
    """the board's print at `scale` of its own size (its type then stands as large as ours)"""
    from PIL import Image
    w = Image.open(cut_png(sub, fid)).width / 200 * 25.4 * scale; P = pieces(sharp(sub, fid), w)
    return f'<div class="crop{" tall" if len(P) > 1 else ""}">{"".join(sheet.img(p, f"{w:.1f}mm") for p in P)}</div>'


TALL, LEAST = 105, 16                                       # mm on our page: a print higher than TALL may go over a page, in pieces of LEAST or more


def pieces(path, mm):
    """a print higher than TALL in pieces, so that a page ends between two printed lines, never in one: cut in the middle of a wide blank row whose
    neighbours above and below are single lines of print (never beside or inside a drawing, a table or a tall formula)"""
    import numpy as np
    from PIL import Image
    im = Image.open(path); k = mm / im.width
    if im.height * k <= TALL:
        return [path]
    ink = (np.asarray(im.convert('L')) < 150).any(1); e = np.flatnonzero(np.diff(np.r_[False, ink, False].astype(int))); B = [list(b) for b in zip(e[::2], e[1::2])]; L = []
    for b in B:                                              # dots, bars and accents belong to their line
        if L and (b[0] - L[-1][1]) * k < .75:
            L[-1][1] = b[1]
        else:
            L.append(b)
    out, a = [], 0
    for least_gap in (2.3, 1.5):
        cuts, a = [], 0
        for x, y in zip(L, L[1:]):
            c = (x[1] + y[0]) // 2
            if (y[0] - x[1]) * k >= least_gap and max(x[1] - x[0], y[1] - y[0]) * k <= 8 and (c - a) * k >= LEAST and (im.height - c) * k >= LEAST:
                cuts.append(c); a = c
        P = list(zip([0] + cuts, cuts + [im.height]))
        if max(b - a for a, b in P) * k <= 235:
            break
    for i, (a, b) in enumerate(P):
        p = f'{path[:-4]}.{i + 1}of{len(P)}.png'
        if not os.path.exists(p) or os.path.getmtime(p) < os.path.getmtime(path):
            im.crop((0, a, im.width, b)).save(p, optimize=True)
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
CLERK = re.compile(r'\bcell\b|\bof (?:its|their) own\b|^(?:hand-)?drawn$|^pasted pictures?$|\bnames? not (?:printed|given)|^box\b|\bfoot of\b|\bthis row\b|\bp\d+\b|\bmarks? column'
                   r'|\bprinted (?:just |a little |about |level |two |once |one )?(?:beside|level|between|below|above|under|over|lines|in the marks|with no|on the|as one|to the|after|before|against|at the|here|twice|in brackets|in bold|separately)'
                   r'|^(?:its|the|their|each|first|second|two|one|both) (?:\w+ )?(?:mark|half|halves|½|1/2|0\.5|1|0\.5s|marks)\b.*|^printed [\d½/. x×+,=&and]+\b.*|\binferred split|^no equation|^in a pasted picture|^pasted (?:NCERT )?picture|^equation a pasted|\bwatermark|^a white patch|^line marks kept|^use$|^table$'
                   r'|^printed as (?:a )?(?:two|three)-column|^printed (?:in one|with a) brace|^printed "|^printed with its mark|^printed label|^stray\b|^(?:four |five |two |three )?(?:structures?|reactions?|ring|rings) drawn$'
                   r'|^no key letter|^the OR side is|^the scheme labels|^the scheme prints a label|^identification; marks|^marks from|^loss \d+ of \d+$|^line \d+ of|^given in order', re.I)
SEEN = collections.Counter()


# the vault's way to write one table or one "any two" list over two marks
FIRST = re.compile(r"^first (?:mark|property|point|difference|reason|use)\b(?: of the difference between [^:]*?:)?\s*", re.I)
AGAIN = re.compile(r"^(?:second|third) (?:mark|property|point|difference|reason|use)\b.*(?:\bsame\b|\blisted\b)", re.I | re.S)
CUT = [re.compile(r";?\s*printed [\d/½ +x]+$"), re.compile(r"(?<=\)) printed below the table"), re.compile(r"the two halves stand beside the working printed after 'Alternatively':\s*")]
ASIDE = re.compile(r"\s*\[((?:the scheme|scheme|the OR)[^\]]*)\]")


def clean(t, pic=False):
    """(the board's words, [notes worth keeping])"""
    notes, out, i = [], [], 0
    t = FIRST.sub('', t)
    for c in CUT:
        t = c.sub('', t)
    t = ASIDE.sub(lambda m: notes.append(m.group(1)) or '', t)

    def kept(x):
        """None when the bracket is the board's own, else what is worth keeping of the note"""
        arrow = re.search(r'above the arrow|below it|over the arrow|under the arrow', x) and not re.search(r'\bpasted\b|legible|\bmark is\b', x)
        if not WORDS.search(x) or arrow:
            return None
        keep = []
        for p in re.split(r';\s+', x):
            q = p.strip().rstrip('.')
            if q in ('downward arrow', 'upward arrow') or CLERK.search(q) and not q.startswith('sic'):
                continue
            if re.match(r'(?:hand-)?drawn\b|figure\b|graph\b|picture\b|curved arrow', q):
                if not pic:
                    keep.append(re.sub(r'^(?:hand-)?drawn[:,;]?\s*', 'drawing: ', q))
                continue
            keep.append('so printed' if q == 'sic' else re.sub(r'^(rounded|truncated) in the scheme, not a slip', r'\1', q))
        return '; '.join(keep)
    for a, b in groups(t):
        k = kept(t[a + 1:b - 1].strip())
        if k is None:
            continue
        out.append(t[i:a].rstrip()); i = b
        if k:
            notes.append(k); SEEN[re.sub(r'[\d.]+', '#', ' '.join(k.split()[:5]))] += 1
    t = ''.join(out) + t[i:]
    return re.sub(r'\s+([.,;:])', r'\1', ' '.join(t.split())).strip(' ;'), notes


def path(r):
    """the part's own label, piece by piece: part "i-II" -> ["i", "II"]; "d1", "d2" are demands the board doesn't label"""
    return [x for x in (r.get('part') or '').split('-') if x and not re.fullmatch(r'd\d+', x)]


def bare(t, r):
    """a scheme line without the label that already stands beside it"""
    names = path(r) + ([r['side'], r['side'].lower()] if r.get('side') else []); pick = r['q_type'] in ('MCQ', 'AR') or bool((r['options'] or '').strip())
    m = re.match(rf'((?:{LAB}\s*)+)(?=' + (r'\(?[A-D]\)' if pick else r'\S') + ')', t)
    if pick and m and re.fullmatch(r'\s*\([A-D]\)\s*', m.group(1)):
        return t
    while m and not all(x in names for x in re.findall(r'\(([^)]+)\)', m.group(1))):
        n = re.match(rf'((?:{LAB}\s*)+?)(?={LAB}\s*$)', m.group(1)); m = n
    return t[m.end():] if m else t


def chosen(sub, r, t):
    """the words of the option an answer letter names"""
    m = re.fullmatch(r'\(?([A-D])\)?\.?', t.strip())
    if not m:
        return ''
    if r['q_type'] == 'AR' or r['stem'].startswith('Assertion'):
        return dict(A='both true, and R explains A', B='both true, but R does not explain A', C='A is true, R is false', D='both are false' if sub == 'PHY' else 'A is false, R is true')[m.group(1)]
    o = dict(re.findall(r'([A-D])\)\s*(.*?)(?=\s*\|\s*[A-D]\)|$)', r['options'] or '', re.S)); x = own(o.get(m.group(1), '')) or ''
    return '' if len(o) != 4 or not x or re.search(r'\b(?:figure|drawn|graph|structure|curve|picture|circuit|diagram)\b', x) else tx(sub, x)


ALT = re.compile(r'\s*(?:Alternatively|Alternate(?:ly| method)?|Alternative (?:method|solution|answer))\s*(?:\(\s*(?:printed\s*)?([^)]*)\))?\s*:?-?\s*(.*)', re.S | re.I)


FIG = re.compile(r'(?:^|(?<=[;:.] )|(?<=\) ))(?:figure|graph|diagram|circuit diagram|ray diagram|circuit)(?: [^:;=]{0,40})?:\s[^;]*(?:;\s*|$)', re.I)


def key(v, rows, pics=None, heads=True):
    """the printed scheme of these rows; pics: {uid: [dict(path, width_mm)]}"""
    sub, out, pics, shown = v.sub, [], pics or {}, set()
    lab = heads and len(rows) > 1 and any(path(r) for r in rows); last = None

    def row(l, body, mk):
        out.append(f'<div class="step{" lab" if lab else ""}">' + (f'<div class="lb">{l}</div>' if lab else '') + f'<div class="t">{body}</div><div class="mk">{mk}</div></div>')
    for r in rows:
        st, src = v.scheme(r); mine = [p for p in pics.get(r['instance_id'], []) if p.get('ok')]
        name = ''.join(f'({sheet.esc(x)})' for x in path(r)); l = name if name != last else ''; last = name
        if not st:
            row(l, '<span class="note">The board prints no scheme for this one.</span>', ''); continue
        cnt = collections.Counter(s['alt_accepted'] for s in st if s['alt_accepted']); block = [a for a in cnt if cnt[a] > 1 or ALT.match(a)]
        L = []
        for s in st:
            t, notes = clean(s['step_text'], bool(mine)); a = s['alt_accepted']
            if L and (t and L[-1]['t'] == t or AGAIN.match(s['step_text'])):
                L[-1]['m'].append(s['marks']); continue
            L.append(dict(t=t, m=[s['marks']], n=notes, a='' if a in block else a, inf=s['provenance'] != 'PRINTED' and src == 'own', draw=s['step_kind'] in ('diagram', 'graph')))
        for i, x in enumerate(L):
            mk = ' + '.join(marks(m) for m in x['m'] if re.fullmatch(r'[\d.]+', m)) or '–'; t = bare(x['t'], r) if i == 0 else x['t']
            if mine:
                t = '' if x['draw'] else FIG.sub('', t).strip(' ;:')
            body = tx(sub, t) if t else ('<span class="note">the drawing below</span>' if mine else ''); c = chosen(sub, r, t) if i == 0 else ''
            if c:
                body += f' <span class="note">&nbsp;{c}</span>'
            if x['a']:
                al, an = clean(x['a'], bool(mine)); body += f' <span class="note">(also accepted: {tx(sub, al)})</span>'; x['n'] += an
            if x['n']:
                body += ''.join(f' <span class="note small{" long" if len(n) > 60 else ""}">[{tx(sub, n)}]</span>' for n in x['n'])
            row(l, body, mk + ('*' if x['inf'] else '')); l = ''
        for p in mine:
            if p['path'] in shown or p.get('same_as') in shown:
                continue
            shown |= {p['path'], p.get('same_as') or p['path']}
            out.append(f'<div class="fig keep">{sheet.img(p["path"], f"""{min(float(p["width_mm"]), 150):.1f}mm""")}</div>')
        for a in block:
            m = ALT.match(a)
            t, n = clean(m.group(2) if m else a, bool(mine)); head = 'Another way the board accepts' if m else 'Note from the scheme'
            t = re.sub(r'^Note\s*:\s*', '', t)
            sp = m and m.group(1) and re.sub(r'^printed\s*', '', m.group(1)).strip()
            out.append(f'<div class="alt"><b>{head}</b>{" · marks as printed: " + sheet.esc(sp.replace("1/2", "½").replace("0.5", "½")) if sp else ""}: {tx(sub, t)}'
                       + ''.join(f' <span class="note small">[{tx(sub, x)}]</span>' for x in n) + '</div>')
    return ''.join(out)


CSS = """<style>
.pt{padding-left:9mm;text-indent:-9mm;margin:0 0 1.4mm} .pt>b{display:inline-block;min-width:9mm;padding-right:1.4mm;text-indent:0;font-weight:normal} .pt .katex{text-indent:0}
.opts.two{grid-template-columns:1fr 1fr} .crop{margin:0} .q .crop img{margin:.3mm 0 0}
.step.lab .lb{flex:none;min-width:13mm;margin-right:-2mm;font-weight:bold} .alt{font-size:9.6pt;color:#333;border-left:.5mm solid #cfcfcf;padding:.3mm 0 .3mm 2.6mm;margin:1mm 0} .note.small{font-size:8.6pt;color:#666} .note.long{display:block;margin-top:.9mm}
.fig img{max-width:150mm}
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
