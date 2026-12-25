"""scheme_text.py - the board's scheme lines without the mine's own reading notes (L-33), for print. The notes stand in brackets,
sometimes brackets in brackets; the board's own brackets, such as "(any three)", stay."""
import re
NOTE = re.compile(r"print|paper's|question cell|kind (accuracy|organisation|content)|\bsic\b|the scheme|\bcell\b|\bdpi\b|headed '|\bp\d+\b|CONVENTIONS|question on p|question total|written here|captioned|OR side|rounded|miners?'|the paper|letter and words|marks? beside|text layer|value point", re.I)

def strip(t):
    out, d, st = [], 0, 0; t = re.sub(r'(?<=\s)([a-h]|[ivx]+)\)', '\\1\u2060\u203a', ' ' + t)[1:]   # "a) ..." is a label, not a closing bracket
    for i, c in enumerate(t):
        if c == '(':
            if d == 0: st = i
            d += 1
        elif c == ')' and d:
            d -= 1
            if d == 0:
                p = t[st:i + 1]; out.append('' if NOTE.search(p) else p)
        elif d == 0: out.append(c)
    if d: out.append(t[st:])
    t = ''.join(out).replace('\u2060\u203a', ')'); t = re.sub(r'\s+([.,;:])', r'\1', re.sub(r'\s+', ' ', t)).strip()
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

def cutview(path, k, outdir, tall=120):
    """the board's own print as HTML, k mm per pixel; a tall one is cut at the white rows above a line that starts at the left edge
    (a new part, a new paragraph), so that a page may end there"""
    import os
    import numpy as np
    from PIL import Image
    import sheet
    im = Image.open(path).convert('L'); H = im.height; mm = lambda px: px * k
    if mm(H) < tall: return f'<div class="crop">{sheet.img(path, f"{im.width * k:.1f}mm")}</div>'
    ik = np.asarray(im) < 170; r = ik.any(axis=1); left = int(np.argmax(ik.any(axis=0))); cuts, y, last = [0], 0, 0
    while y < H:
        if not r[y]:
            z = y
            while z < H and not r[z]: z += 1
            if z - y >= 8 and z < H and int(np.argmax(ik[z:z + 12].any(axis=0))) <= left + 18 and mm((y + z) // 2 - last) >= 18 and mm(H - y) > 12: last = (y + z) // 2; cuts.append(last)
            y = z
        else: y += 1
    cuts.append(H); out = []; os.makedirs(outdir, exist_ok=True)
    for i, (a, b) in enumerate(zip(cuts, cuts[1:])):
        f = os.path.join(outdir, f'{os.path.basename(path)[:-4]}-{i}.png'); im.crop((0, a, im.width, b)).quantize(16).save(f, optimize=True); out.append(sheet.img(f, f'{im.width * k:.1f}mm', 'cut'))
    return f'<div class="crop">{"".join(out)}</div>'
