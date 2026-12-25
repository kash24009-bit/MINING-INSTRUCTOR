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

def also(t):
    """'any 2 of the 5 printed points; also accepted: ...' in plain words"""
    t = strip(t); t = re.sub(r'also accepted(?: \w+)*:\s*;?\s*$', '', t); t = re.sub(r'\bprinted\b\s*', '', t); t = re.sub(r'\balso \(p\d+\):', '', t)
    t = re.sub(r'^(any \w+ (?:and \w+ )?of the \d+ [^;]*?);?\s*also accepted[^:;]*:\s*', lambda z: f'{z[1]}. Also paid: ', t, flags=re.I); t = re.sub(r';?\s*also accepted[^:;]*:\s*', '. Also paid: ', t, flags=re.I)
    t = re.sub(r'^[.;:\s]+|[;:\s]+$', '', t); return t[:1].upper() + t[1:]
