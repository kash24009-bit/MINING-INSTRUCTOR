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
    cls = 'four' if size <= 15 else 'two' if size <= 46 else 'one'
    return f'<div class="opts {cls}">' + ''.join(f'<div><b>({x.group(1)})</b>{tx(sub, x.group(2))}</div>' for x in o) + '</div>'


def question(v, rows, side=''):
    """HTML of the question's words and answers, or None"""
    sub = v.sub; st = [r['stem'].strip() for r in rows]
    if any('...' in s for s in st) or any(r.get('case_id') for r in rows):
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
    body = ''.join(para(sub, q) for p in ps for q in series(p)); ops = [options(sub, r['options'] or '') for r in rows]
    if any(o is None for o in ops) or (any(ops) and len(rows) > 1):
        return None
    return body + ''.join(ops)


# ------------------------------------------------------------------------------------------------------------- the board's own print
@functools.lru_cache(None)
def _log():
    p = os.path.join(ROOT, 'work', 'crops', 'log.csv')
    return {(r.get('sub') or r.get('subject'), r['figure_id']): r for r in csv.DictReader(open(p, encoding='utf-8'))}


@functools.lru_cache(None)
def _index():
    return json.load(open(os.path.join(ROOT, 'work', 'crops', 'index.json'), encoding='utf-8'))


def sharp(sub, fid, up=2):
    """the crop again at 400 dpi: same boxes, and ink only where the cleaned 200 dpi crop has ink"""
    out = os.path.join(ROOT, 'work', 'crops', 'sharp', sub, fid + '.png'); low_p = os.path.join(ROOT, 'figures', sub, fid + '.png')
    if os.path.exists(out) and os.path.getmtime(out) >= os.path.getmtime(low_p):
        return out
    import numpy as np, pymupdf
    from PIL import Image
    from scipy import ndimage
    low = np.asarray(Image.open(low_p).convert('L')); r = _log().get((sub, fid)); pid = re.match(r'QN-(.*)-Q\d+[AB]?$', fid).group(1); doc = _index()[sub].get(pid)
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
    w = Image.open(os.path.join(ROOT, 'figures', sub, fid + '.png')).width / 200 * 25.4 * scale
    return f'<div class="crop">{sheet.img(sharp(sub, fid), f"{w:.1f}mm")}</div>'


# ------------------------------------------------------------------------------------------------------------- the scheme
NOTE = re.compile(r'\s*\((?:[^()]|\((?:[^()]|\([^()]*\))*\))*\)')
WORDS = re.compile(r'\b(printed|drawn|pasted|legible|sic|this row|the paper|crop|image|picture|no equation|names? not|scheme)\b|\binferred split|\bof its own\b|\bis written\b|\bp\d+\b|\bmarks? (?:cell|column)', re.I)
CLERK = re.compile(r'\bcell\b|\bof (?:its|their) own\b|^(?:hand-)?drawn$|^pasted pictures?$|\bnames? not (?:printed|given)|^box\b|\bfoot of\b|\bthis row\b|\bp\d+\b|\bmarks? column'
                   r'|\bprinted (?:just |a little |about |level |two |once |one )?(?:beside|level|between|below|above|under|over|lines|in the marks|with no|on the|as one|to the|after|before|against|at the|here|twice|in brackets|in bold|separately)'
                   r'|^(?:its|the|their|each|first|second|two|one|both) (?:\w+ )?(?:mark|half|halves|½|1/2|0\.5|1|0\.5s|marks)\b.*|^printed [\d½/. x×+,=&and]+\b.*|\binferred split|^no equation|^in a pasted picture|^pasted (?:NCERT )?picture|^equation a pasted|\bwatermark|^a white patch|^line marks kept|^use$|^table$'
                   r'|^printed as (?:a )?(?:two|three)-column|^printed (?:in one|with a) brace|^printed "|^printed with its mark|^printed label|^stray\b|^(?:four |five |two |three )?(?:structures?|reactions?|ring|rings) drawn$'
                   r'|^no key letter|^the OR side is|^the scheme labels|^the scheme prints a label|^identification; marks|^marks from|^loss \d+ of \d+$|^line \d+ of|^given in order', re.I)
SEEN = collections.Counter()


def clean(t, pic=False):
    """(the board's words, [notes worth keeping])"""
    notes = []

    def one(m):
        x = m.group(0).strip()[1:-1].strip()
        if not WORDS.search(x) or re.search(r'above the arrow|below it|over the arrow|under the arrow', x):
            return m.group(0)
        keep = []
        for p in re.split(r';\s+', x):
            q = p.strip().rstrip('.')
            if CLERK.search(q) and not q.startswith('sic'):
                continue
            if re.match(r'(?:hand-)?drawn\b|figure\b|graph\b|picture\b|curved arrow', q):
                if not pic:
                    keep.append(re.sub(r'^(?:hand-)?drawn[:,;]?\s*', 'drawing: ', q))
                continue
            keep.append('so printed' if q == 'sic' else re.sub(r'^(rounded|truncated) in the scheme, not a slip', r'\1', q))
        if keep:
            notes.append('; '.join(keep)); SEEN[re.sub(r'[\d.]+', '#', ' '.join(notes[-1].split()[:5]))] += 1
        return ''
    out = NOTE.sub(one, t)
    return re.sub(r'\s+([.,;:])', r'\1', ' '.join(out.split())).strip(' ;'), notes


def label(r):
    m = LEAD.match(r['stem'].strip())
    return m.group(1).strip() if m else (f"({r['part'].replace('-', ')(')})" if r.get('part') else '')


ALT = re.compile(r'\s*(?:Alternatively|Alternate(?:ly| method)?|Alternative (?:method|solution|answer))\s*(?:\(\s*(?:printed\s*)?([^)]*)\))?\s*:?-?\s*(.*)', re.S | re.I)


def key(v, rows, pics=None, heads=True):
    """the printed scheme of these rows; pics: {uid: [dict(path, width_mm)]}"""
    sub, out, pics = v.sub, [], pics or {}
    for r in rows:
        st, src = v.scheme(r); mine = [p for p in pics.get(r['instance_id'], []) if p.get('ok')]
        if heads and len(rows) > 1:
            out.append(f'<div class="kh">{sheet.esc(label(r) or "part " + str(rows.index(r) + 1))}</div>')
        if not st:
            out.append('<p class="note">The board prints no scheme for this one.</p>'); continue
        cnt = collections.Counter(s['alt_accepted'] for s in st if s['alt_accepted']); block = [a for a in cnt if cnt[a] > 1 or ALT.match(a)]
        L = []
        for s in st:
            t, notes = clean(s['step_text'], bool(mine)); a = s['alt_accepted']
            if L and t and L[-1]['t'] == t:
                L[-1]['m'].append(s['marks']); continue
            L.append(dict(t=t, m=[s['marks']], n=notes, a='' if a in block else a, inf=s['provenance'] != 'PRINTED' and src == 'own'))
        for x in L:
            mk = ' + '.join(marks(m) for m in x['m'] if re.fullmatch(r'[\d.]+', m)) or '–'
            body = tx(sub, x['t']) if x['t'] else ('see the drawing' if mine else '')
            if x['a']:
                al, an = clean(x['a'], bool(mine)); body += f' <span class="note">(also accepted: {tx(sub, al)})</span>'; x['n'] += an
            if x['n']:
                body += ''.join(f' <span class="note small">[{tx(sub, n)}]</span>' for n in x['n'])
            out.append(f'<div class="step"><div class="t">{body}</div><div class="mk">{mk}{"*" if x["inf"] else ""}</div></div>')
        for p in mine:
            out.append(f'<div class="fig keep">{sheet.img(p["path"], f"""{min(float(p["width_mm"]), 150):.1f}mm""")}</div>')
        for a in block:
            m = ALT.match(a)
            t, n = clean(m.group(2) if m else a, bool(mine)); head = 'Another way the board accepts' if m else 'Note from the scheme'
            sp = m and m.group(1) and re.sub(r'^printed\s*', '', m.group(1)).strip()
            out.append(f'<div class="alt"><b>{head}</b>{" · marks as printed: " + sheet.esc(sp.replace("1/2", "½").replace("0.5", "½")) if sp else ""}: {tx(sub, t)}'
                       + ''.join(f' <span class="note small">[{tx(sub, x)}]</span>' for x in n) + '</div>')
    return ''.join(out)


CSS = """<style>
.pt{padding-left:9mm;text-indent:-9mm;margin:0 0 1.4mm} .pt>b{display:inline-block;min-width:9mm;padding-right:1.4mm;text-indent:0;font-weight:normal} .pt .katex{text-indent:0}
.opts.two{grid-template-columns:1fr 1fr} .crop{margin:0} .q .crop img{margin:.3mm 0 0}
.kh{font-weight:bold;margin:1.6mm 0 .4mm} .alt{font-size:9.6pt;color:#333;border-left:.5mm solid #cfcfcf;padding:.3mm 0 .3mm 2.6mm;margin:1mm 0} .note.small{font-size:8.6pt;color:#666}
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
