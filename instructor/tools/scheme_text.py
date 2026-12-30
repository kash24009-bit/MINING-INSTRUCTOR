"""scheme_text.py - the board's scheme lines without the mine's own reading notes (L-33), for print. The notes stand in brackets,
sometimes brackets in brackets; the board's own brackets, such as "(any three)", stay."""
import re
NOTE = re.compile(r"borrowed on her word|one '[\d½]+' beside|extract \([ab]\) closes|print|paper's|question cell|kind (accuracy|organisation|content)|\bsic\b|the scheme|\bcell\b|\bdpi\b|headed '|\bp\d+\b|CONVENTIONS|question on p|question total|written here|captioned|OR side|rounded|miners?'|the paper|letter and words|marks? beside|text layer|value point|marks column|mark in the", re.I)

def MINE(t):
    """the mine's own remarks that stand without brackets: an answer carried over from another set's scheme, where a line is printed"""
    t = re.sub(r'TRANSFERRED:\S+\s*(?:p\d+(?:-p?\d+)?)?\s*:?\s*', '', t); t = re.sub(r"\bpoints printed under '[^']*'\s*:\s*", '', t)
    t = re.sub(r"no FORMAT list printed for Q ?\d+; the answer is headed '([^']+)'[^\]]*", r'\1', t); t = re.sub(r'\[printed after the four components[^\]]*\]?', '', t); t = re.sub(r'of the (\d+) borrowed points of SA-\S+', r'of the \1 points', t); t = re.sub(r';\s*the same idea in the \d+ scheme[^;]*', '', t); t = t.replace("' printed]", "']")
    return re.sub(r",?\s*printed (?:after|at|on|beside|below|above|under|as a bullet)\b[^;\])]*?(?:\bp\d+|cell|points|box|answer [AB])[^;\])]*", '', t)

def RAW(t):
    """remarks whose brackets don't close where they should, taken out before the brackets are read"""
    if t.startswith('UNK'): return "The board's scheme prints no answer to this question (it answers another one here)."
    t = re.sub(r"\b(model answer|layout|opening line) printed (?:under|above|after|below)(?: '[^']*')?[^:\]]*:", r'\1:', t); t = re.sub(r"\s*\(the scheme reprints the options numbered[^;]*; written A\)-D\) on the row\); numeral and word agree.*$", '', t)
    t = re.sub(r"\s*\(printed '\([ivx]+\)', the paper's \w+ option, written [A-D]\) in the row;.*$", '', t); t = re.sub(r"\s*\[every point stands on p\d+[^\]]*\]", '', t); t = re.sub(r"\s*\(paragraph \d+ of the passage supports options.*$", '', t); t = re.sub(r", printed under the two dashed answers[^)]*$", '', t); t = re.sub(r"(\)), printed after the last point(?=\])", r'\1', t); t = re.sub(r"[;,.]\s*(?:no (?:answer|Ans\.?|key|Step|mark|format line)\b[^;]*(?:print|this part)|the scheme(?:'s)? (?:reprint|print|restat|answers|gives)|no Ans)[^\]]*$", '', t); return t

def lent(s):
    """a scheme that leaves the answer of a question out: the line is the board's own from another set's scheme, and it says so (MI-02)"""
    m = re.match(r'TRANSFERRED:(?:SA-)?\d{4}C?-(\w)(\w)(\w)(?:-Q(\d+)([AB]?)(?:-([ivx]+|[a-f]))?-\d+)?$', s.get('provenance') or '')
    if not m or s['step_kind'] in ('accuracy', 'organisation', 'format'): return ''
    return f"the scheme of this set prints no answer here; this is the board's own from its scheme of {m[1]}/{m[2]}/{m[3]}" + (f', Q{int(m[4])}' + (f'({m[5]})' if m[5] else '') + (f'({m[6]})' if m[6] else '') + ', which asks nearly the same' if m[4] else ', the same question')

def context(t):
    """a passage or extract in short, without remarks on how it is printed"""
    t = strip(t).replace('printed titled', 'titled'); t = re.sub(r",?\s*(?:all )?printed (?:in|as|with|after|before|beside)\b[^,;:.)]*", '', t); return ' '.join(x for x in re.split(r'(?<=[.])\s+', t) if not re.search(r'\bprint(ed|s)\b|elision|ellips', x)) or t

def strip(t):
    t = RAW(t); m = re.match(r'^Total \d+\b', t)                         # the mark stands beside the whole answer: say so, with the board's own bracket ("any two relevant value points")
    if m: p = re.search(r'\[\(([^()]+)\)', t); return 'The whole answer' + (': ' + p[1] if p else '')
    out, d, st = [], 0, 0; t = re.sub(r"""(?<=[\s'‘"])([a-h]|[ivx]+)\)|(?<=['‘"])([A-H])\)""", lambda m: (m[1] or m[2]) + '\u2060\u203a', ' ' + t)[1:]   # "a) ..." is a label, not a closing bracket
    for i, c in enumerate(t):
        if c == '(':
            if d == 0: st = i
            d += 1
        elif c == ')' and d:
            d -= 1
            if d == 0:
                p = t[st:i + 1]; out.append('' if NOTE.search(p) else p)
        elif d == 0: out.append(c)
    if d and not NOTE.search(t[st:]): out.append(t[st:])
    t = ''.join(out).replace('\u2060\u203a', ')'); t = MINE(t); t = re.sub(r'\s+([.,;:])', r'\1', re.sub(r'\s+', ' ', t)).strip()
    t = re.sub(r'^(Ans\.?|Answer\s*[-:])\s*[-:]?\s*', '', t); return re.sub(r'(;\s*)+$', '', t).replace('2^4', '2⁴').strip()

def plain(t):
    """the mine's words for a picture the scheme prints, turned into plain ones"""
    t = re.sub(r';\s*\w+ figures captioned [^;]*', '', t); t = re.sub(r'^Draw any one of the following: \w+ printed stick figures captioned', 'Draw any one of these:', t)
    t = re.sub(r'^\w+ pictures of a person in a pose, each captioned:', 'Any two of these:', t); t = re.sub(r'[;:]?\s*(?:printed )?figures? captioned [\w ]+', '', t); t = re.sub(r'\ba chart p\d+\b', 'a chart', t); t = re.sub(r'\s*\([^()]*image provided above\)', '', t)
    return re.sub(r';?\s*(no (procedure|benefits)[^;.]*printed[^;.]*)', '', t).replace('^2', '²').replace(':>', ':').lstrip('. ')

def also(t):
    """'any 2 of the 5 printed points; also accepted: ...' in plain words"""
    t = strip(t); t = re.sub(r'also accepted(?: \w+)*:\s*;?\s*$', '', t); t = re.sub(r'\bprinted\b\s*', '', t); t = re.sub(r'\balso \(p\d+\):', '', t)
    t = re.sub(r'^(any \w+ (?:and \w+ )?of the \d+ [^;]*?);?\s*also accepted[^:;]*:\s*', lambda z: f'{z[1]}. Also paid: ', t, flags=re.I); t = re.sub(r';?\s*also accepted[^:;]*:\s*', '. Also paid: ', t, flags=re.I)
    t = re.sub(r';?\s*\balso\s*:\s*', '; ', t); t = re.sub(r'^[.;:\s]+|[;:\s]+$', '', t); return t[:1].upper() + t[1:]

def cutview(path, k, outdir, tall=90, most=62):
    """the board's own print as HTML, k mm per pixel; a tall one is cut at white rows so that a page may end there: first above a
    line that starts at the left edge (a new part, a new paragraph), then, where a piece is still longer than `most` mm, between
    two lines of one paragraph (same left edge). A table or a chart is never cut, and no page end can go through a line of print."""
    import os
    import numpy as np
    from PIL import Image
    import sheet
    im = Image.open(path).convert('L'); H = im.height; mm = lambda px: px * k
    if mm(H) < tall: return f'<div class="crop">{sheet.img(path, f"{im.width * k:.1f}mm")}</div>'
    ik = np.asarray(im) < 170; r = ik.any(axis=1); left = int(np.argmax(ik.any(axis=0))); bands, y = [], 0        # bands of ink: (top, bottom, left edge)
    while y < H:
        if r[y]:
            z = y
            while z < H and r[z]: z += 1
            bands.append((y, z, int(np.argmax(ik[y:z].any(axis=0))))); y = z
        else: y += 1
    lines = [b for b in bands if mm(b[1] - b[0]) > 1.1]; gaps = [((a[1] + b[0]) // 2, b[0] - a[1], a, b) for a, b in zip(lines, lines[1:])]; cuts = [0]
    for m, g, a, b in gaps:
        if g >= 8 and int(np.argmax(ik[b[0]:b[0] + 12].any(axis=0))) <= left + 18 and mm(m - cuts[-1]) >= 18 and mm(H - m) > 12: cuts.append(m)
    same = [m for m, g, a, b in gaps if g >= 3 and abs(a[2] - b[2]) <= 7 and mm(a[1] - a[0]) < 6 and mm(b[1] - b[0]) < 6]; cuts.append(H); out = [0]
    for c in cuts[1:]:
        while mm(c - out[-1]) > most:
            can = [m for m in same if mm(m - out[-1]) >= 14 and mm(c - m) >= 9]
            if not can: break
            out.append(min(can, key=lambda m: abs(mm(m - out[-1]) - .8 * most)))
        out.append(c)
    html = []; os.makedirs(outdir, exist_ok=True)
    for i, (a, b) in enumerate(zip(out, out[1:])):
        f = os.path.join(outdir, f'{os.path.basename(path)[:-4]}-{i}.png'); im.crop((0, a, im.width, b)).quantize(16).save(f, optimize=True); html.append(sheet.img(f, f'{im.width * k:.1f}mm', 'cut'))
    return f'<div class="crop">{"".join(html)}</div>'
