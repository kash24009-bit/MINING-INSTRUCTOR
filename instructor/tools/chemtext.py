#!/usr/bin/env python3
"""chemtext.py - the Chemistry vault's linear notation as typeset HTML (mathtext.py does Maths and Physics).

    html(text)   -> HTML; formulae are <tex>…</tex> runs for sheet.py (KaTeX + mhchem), words stay words, escaped
    plain(text)  -> the vault's text as one canonical line; plain(html) reads the typeset HTML back into the same line
    bag(x)       -> that line's letters, digits and signs, counted (vault text or HTML)
    check(text)  -> [] when html(text) holds every letter, digit and sign of the vault's text, in the same order; else what differs
    how(text)    -> 'set', 'flat' (no stacked fraction, no maths run) or 'plain' (escaped only): which of the three ways html() took

Nothing is reworded and no slip is mended. html() proves its own output with check(): when a run would lose or move a sign it
falls back to the flat way, and then to the escaped text. Notation read: K2Cr2O7 [Fe(CN)6]^3- Cu^2+(aq) CoCl3 . 6NH3 CH3-CH=CH2
CH2 = CH - CH2 - Cl >C=C< o-(O^- Na^+)C6H4CHO · -> <=> <-> => -[KCN]-> -[X (above the arrow); Y (below it)]-> -[X over, Y under]->
<=>[Fast] <=[NaOH]=> <-[Br2]- · 3d^5 d^2sp^3 t_2g^3 e_g^1 d_(x^2-y^2) SN1 S_N1 · E0_cell E0(cell) E0_Zn^2+/Zn Delta_r G0 Lambda0_m
T0_f p0_A [R]0 t_1/2 t_99% pK_a Ea nFE0_cell e^(-Ea/RT) d[A]/dt log ln sqrt() · 3.0e-3 1e-3 " x " * · S cm^2 mol^-1 · deg C.
A fraction a/b is stacked only when it can't be misread; its own brackets then go, as do those that only group an index."""
import collections, functools, html as _h, re, sys

GREEK = dict(alpha='α', beta='β', gamma='γ', Gamma='Γ', delta='δ', Delta='Δ', epsilon='ε', eta='η', theta='θ', Theta='Θ', kappa='κ', Lambda='Λ', mu='μ', nu='ν', xi='ξ', pi='π',
             rho='ρ', sigma='σ', Sigma='Σ', tau='τ', phi='φ', Phi='Φ', chi='χ', psi='ψ', Psi='Ψ', omega='ω', Omega='Ω', **{'lambda': 'λ'})
GTEX = {g: '\\' + g for g in GREEK}; GTEX['epsilon'] = '\\varepsilon'
GSIGN = {v: GTEX[g] + ' ' for g, v in GREEK.items()}
GN = '|'.join(sorted(GREEK, key=len, reverse=True))
METAL = set('Li Na K Rb Cs Be Mg Ca Sr Ba Sc Ti V Cr Mn Fe Co Ni Cu Zn Y Zr Nb Mo Ru Rh Pd Ag Cd W Re Ir Pt Au Hg Al Ga Tl Sn Pb Bi La Ce Pr Nd Sm Eu Gd Lu Th U'.split())
ELEM = METAL | set('H He B C N O F Ne Si P S Cl Ar As Se Br Kr Sb Te I Xe Os'.split()); GROUP = {'R', 'X', 'Ph', 'Et', 'Me', 'Nu', 'M', 'L'}
WORDY = {'He', 'As', 'I', 'Os', 'Be'}                       # a lone one is a word or a numeral, not an element
ATOM = re.compile('|'.join(sorted(ELEM | GROUP, key=len, reverse=True))); LIG = re.compile(r'(?:acac|edta|EDTA|dmg|gly|en|ox|py)(?![a-z])')
STOP = set('II III IV VI VII VIII IX XI XII UV UNK NOW HOW WHO BM OF ON IN IS SO SIC RBC HIS OUR VBT XV'.split())
ANION = set('CN OH HCOO CH3COO Cl Br I F NO3 NO2 MnO4 COO SCN HSO4'.split())
STATE = re.compile(r'\s?\((s|l|g|aq\.?)\)')
CHG = re.compile(r'\^(?:\((\d*[+-]|[+-]\d+)\)|(\d*[+-])(?!\d)|([+-]\d+)|delta([+-]))')
U1 = r'(?:mmHg|mmol|mol|kbar|torr|year|time|[kK]J|[kK]g|mg|m[Ll]|dm|cm|mm|nm|pm|km|min|sec|atm|bar|ohm|kPa|Pa|ppm|BM|eV|[SJKVMCFAWLNmgshu])'
UA = U1 + r'(?:\^(?:\(-\d+/\d+\)|-?\d+)(?![\d+\-]))?'
USEQ = re.compile(r'(?:%s)+(?:(?: ?/ ?| )(?:%s)+)*(?![A-Za-z0-9_^\[*])' % (UA, UA)); UBARE = re.compile(r'%s(?: ?/ ?%s)*(?![A-Za-z0-9_^\[*])' % (U1, UA))
NUM = re.compile(r'(?:\d{1,3}(?:,\d{3})+(?![\d,])(?:\.\d+)?|\d+(?:[.·]\d+)?|\.\d+)(?:e(?:[+-]?\d+(?!\d)|\([-+\d]+\)))?%?')
PRE = re.compile(r"(?:\d+'?(?:, ?\d+'?)*|[ompn]|cis|trans|tert|sec|iso)-(?=[A-Z(\[])")
EXPO = r'\^(?:\d+(?:-\d+(?![\da-z]))?|\(\d+(?:-\d+)?\))'
ORB = re.compile(r'(?:n|\d)?[spdf](?:%s)?(?:[spdf](?:%s)?)*' % (EXPO, EXPO))
KNOWN = re.compile(r'(E|K|T|w|W|M|k|x|y|Q)(cell|sp|a|b|c|f|w|p|H|C|A|B|1|2)(?![A-Za-z0-9_^])')
KSET = set('Ea Ecell Ka Kb Kc Kf KH KC Kw Ksp Kp Tb Tf T1 T2 wA wB MA MB WA WB k1 k2 x1 x2 y1 y2 Qc'.split())
PROD = re.compile(r'(?:RT|nF|nRT|i?CRT|nFE|PV|RA|kt)(?![A-Za-z0-9_^°])'); GLUE = re.compile(r'(?:nF|n|i|A)(?=E0|E_|E°|K_[bf]|Kb|Kf|CRT|e\^\()')
OPS = {'+': '+', '-': '-', '=': '=', '<': '<', '>': '>', '<=': '\\le ', '>=': '\\ge ', '!=': '\\ne ', '=>': '\\Rightarrow ', '+-': '\\pm ', '/': '/', '*': '*', '~': '\\sim '}
REL = {'=', '<', '>', '<=', '>=', '!=', '=>', '~'}
esc = lambda s: _h.escape(s, quote=False)


def close(s, i):
    """index of the bracket that closes the one at s[i], or -1"""
    o = s[i]; c = {'(': ')', '[': ']'}[o]; d = 0
    for j in range(i, len(s)):
        d += (s[j] == o) - (s[j] == c)
        if d == 0:
            return j
    return -1


# -------------------------------------------------------------------------------------------- chemical formulae
def _charge(s, k):
    m = CHG.match(s, k)
    return ('^{\\delta%s}' % m.group(4) if m.group(4) else '^{%s}' % (m.group(1) or m.group(2) or m.group(3)), m.end()) if m else ('', k)


def _fits(s, k, n, strong):
    """a formula may end at k: what follows doesn't belong to it"""
    c, p = s[k:k + 1], s[k - 1]
    if not c:
        return True
    if c.islower():
        return (p.isdigit() or p in ')]+') and n > 1 and s[k + 1:k + 2].islower()
    if c.isalnum() or c in '_^':
        return False
    if c == '-' and s[k + 1:k + 2].isalnum():
        return strong or n > 1
    return True


def body(s, i, shut=''):
    """the longest formula from s[i]: (end, mhchem source, atoms, strong) or None; inside a bracket it must reach the bracket's end"""
    k, x, n, strong, best, last = i, '', 0, False, None, 'start'
    while k < len(s):
        c = s[k]
        if shut and c == shut:
            return (k, x, n, strong) if n else None
        a = ATOM.match(s, k); lig = LIG.match(s, k) if shut else re.compile(r'EDTA(?=\^\d-)').match(s, k)
        if c in '([' and not (c == '(' and last != 'start' and STATE.match(s, k)):
            r = body(s, k + 1, ')' if c == '(' else ']')
            if r is None:
                break
            k = r[0] + 1; m = re.compile(r'[1-9]\d*(?![\d.])|n(?![a-z])').match(s, k); cnt = m.group() if m else ''; k += len(cnt)
            ch, k = _charge(s, k); x += c + r[1] + s[r[0]] + cnt + ch; n += max(1, r[2]); strong = strong or bool(cnt or ch) or r[3] or c == '['; last = 'atom'
        elif lig or a:
            v = (lig or a).group(); k += len(v); x += v
            if v == 'R' and not (k == i + 1 and s[i - 1:i] == "'"):
                m = re.compile(r"'{1,3}(?![A-Za-z])").match(s, k); x += m.group() if m else ''; k += len(m.group()) if m else 0
            if v == 'C' and s[k:k + 1] == '*' and s[k + 1:k + 2].isupper():
                x += '^{*}'; k += 1
            m = re.compile(r'(_?)([1-9]\d*)').match(s, k)
            if m and (not m.group(1) or shut):
                if v in METAL and re.compile(r'\d[+-](?![\w(\[])').match(s, k):
                    x += '^{%s}' % s[k:k + 2]; k += 2; strong = True
                else:
                    x += m.group(2); k = m.end(); strong = True
            ch, k = _charge(s, k)
            if not ch and re.compile(r'[+-](?![\w(\[+\-<>=])').match(s, k):
                core = s[i:k]
                if s[k] == '+' and (core in ('H', 'H3O', 'NH4') or core in METAL) or s[k] == '-' and core in ANION:
                    ch = '^{%s}' % s[k]; k += 1
            x += ch; strong = strong or bool(ch); n += 1; last = 'atom'
        elif c in '-=#' and last != 'bond':
            m = re.compile(r'-(\d(?:,\d)*)-(?=[A-Z(\[])').match(s, k); nx = s[k + 1:k + 2]
            if m and n:
                x += '\\bond{-}%s\\bond{-}' % m.group(1); k = m.end(); strong = True; last = 'bond'; continue
            if (nx and nx in '([' or ATOM.match(s, k + 1)) and (n or shut):
                x += '\\bond{%s}' % c; k += 1; strong = strong or n > 0; last = 'bond'; continue
            if n > 1 and c != '#' and re.compile(r"[-=](?=$|[\s),;:.'\"\]/])").match(s, k):
                x += '\\bond{%s}' % c; k += 1; last = 'atom'
            else:
                break
        elif c == ' ' and shut and last == 'atom' and (s[k + 1:k + 2].isupper() or s[k + 1:k + 2] == '('):
            x += ' '; k += 1; continue
        elif c == ' ' and last == 'atom' and re.compile(r' [-=] [A-Z(]').match(s, k):
            left, right, b = s[i:k], s[k + 3:], s[k + 1]
            ok = re.search(r'(?:C|CH|CH2|CH3|C6H5|C6H4|C2H5|CO|NH|R|Ar|\)\d?C)$', left) and re.match(r'(?:C(?![a-z])|\(C|O(?![a-z])|N(?![a-z]))' if b == '=' else r'(?:C(?![a-z])|\(C|Cl|Br|I|F|X|O|N)(?![a-z])', right)
            if ok and (b == '-' or left != 'C' and len(left) > 1 or re.match(r'C(?![A-Za-z\d])', right)):
                x += '\\bond{%s}' % b; k += 3; strong = True; last = 'bond'; continue
            break
        elif c in ' .' and strong and n > 1 and last == 'atom' and not shut and re.compile(r'(?: \. ?|\.)\d+(?:H2O|NH3|KCl|NaCl|CO2)(?![A-Za-z\d])').match(s, k):
            m = re.compile(r' ?\. ?(\d+)').match(s, k); x += '.' + m.group(1); k = m.end(); last = 'bond'; continue
        else:
            break
        if not shut and last == 'atom' and _fits(s, k, n, strong):
            best = (k, x, n, strong)
    return None if shut else best


def species(s, i, first=True):
    """(end, TeX, kind, strong) of the chemical formula at s[i], with its locants, coefficient and state; kind 'conc' is a bare [X]"""
    k, pre, lead = i, '', ''
    m = re.compile(r'\^([+-])(?=[A-Z])').match(s, k)
    if m:
        pre = '{}^{%s}' % m.group(1); k = m.end()
    m = PRE.match(s, k)
    if m:
        pre += '\\text{%s}' % m.group(); k = m.end()
    elif s[k] in '-=>' and s[k + 1:k + 2] and (ATOM.match(s, k + 1) or s[k + 1] in '([' and s[k] == '-') and not (s[k] == '>' and s[k + 1] not in 'CN'):
        lead = s[k]; pre += '{%s}' % lead; k += 1
    m2 = re.compile(r'[1-9]\d*(?=[A-Z(\[])').match(s, k); co = m2.group() if m2 and not lead == '>' else ''; k += len(co)
    r = body(s, k)
    if not r:
        return None
    end, x, n, strong = r; core = s[k:end]; st = STATE.match(s, end)
    if n < 2 and not strong and not (st and core not in ('I',)) and not (lead in ('=', '>') and core in ('O', 'N', 'C', 'S')):
        return None
    if core in STOP or m and not strong and n < 2 or lead == '-' and co and not strong and n < 2:
        return None
    kind = 'conc' if core[0] == '[' and close(core, 0) == len(core) - 1 and not (co or pre) else 'spe'
    if kind == 'conc' and n < 2 and not re.search(r'[\d^]', core):
        return None
    x = pre + '\\ce{%s}' % (co + x)
    if st:
        x += ('\\,' if s[end] == ' ' else '') + '\\mathrm{(%s)}' % st.group(1); end = st.end()
    m = re.compile(r'<(?=[\s);,]|$)').match(s, end)
    if m and core[-1:] in 'C+' and ('>' in s[i:end] or '^+' in core[-3:]):
        x += '{<}'; end += 1
    return end, x, kind, strong


# -------------------------------------------------------------------------------------------- symbols, units, numbers
def up(v):
    return '\\mathrm{%s}' % v


def _index(s, k, base):
    """(end, TeX) of the index that starts at s[k]"""
    c = s[k:k + 1]
    if not c or c.isspace():
        return None
    if c == '(':
        j = close(s, k)
        if j < 0:
            m = re.compile(r'[^\s;,=]+').match(s, k); return m.end(), mixed(m.group())
        t = mixed(s[k + 1:j]); return j + 1, '(%s)' % t if base in ('E', 'lambda', 'Lambda', 'P', 'p') else t
    if base in ('E', 'lambda', 'Lambda'):
        r = body(s, k)
        if r and re.search(r'[\d^+]|[A-Z].*[A-Z]', s[k:r[0]]):
            end, x = r[0], '\\ce{%s}' % r[1]; m = re.compile(r'[/|]').match(s, end); q = m and base == 'E' and re.compile(r'[A-Z][A-Za-z\d]*(?:\^\d*[+-])?').match(s, end + 1)
            if q:
                w = body(s, end + 1); x += m.group() + ('\\ce{%s}' % w[1] if w else mixed(q.group())); end = w[0] if w else q.end()
            return end, x
        m = re.compile(r'([a-z]{1,2})\^(\d[+-])/([A-Z][a-z]?)').match(s, k)
        if m:
            return m.end(), up('%s^{%s}/%s' % m.groups())
    if base in ('t', 'T'):
        m = re.compile(r'\d+/\d+(?![\d(])|\d+(?:\.\d+)?%?').match(s, k)
        if m:
            return m.end(), m.group().replace('%', '\\%')
    if c in '+-':
        return k + 1, c
    m = re.compile(r'sp([23])(?![a-z\d])').match(s, k)
    if m:
        return m.end(), up('sp^{%s}' % m.group(1))
    r = body(s, k) if c.isupper() else None
    if r and r[2] > 1 and re.search(r'\d', s[k:r[0]]) and base not in ('Delta',):
        return r[0], '\\ce{%s}' % r[1]
    m = re.compile(r'[A-Z]?[a-z]+|[A-Z]|\d' if base == 'Delta' else r'[A-Za-z0-9]+').match(s, k)
    return (m.end(), m.group() if m.group().isdigit() else up(m.group())) if m else None


def _power(s, k):
    c = s[k:k + 1]
    if c == '(':
        j = close(s, k)
        return (j + 1, mixed(s[k + 1:j])) if j > 0 else None
    m = re.compile(r'[+-]?\d+/\d+(?![\d(])|[+-]?\d+(?:\.\d+)?(?:e-?\d+)?|theta(?![a-z])|[a-z](?![a-z])').match(s, k)
    if not m:
        return None
    v = m.group(); return m.end(), GTEX.get(v, up(v) if v in 'oc' else v)


def symbol(s, i):
    """(end, TeX, kind) of the physical or orbital symbol at s[i]; kind 'greek' is a bare Greek letter"""
    m = re.compile(r'd_(?:\((x\^2-y\^2|z\^2)\)|(x\^2-y\^2|z\^2|xy|yz|xz|zx))(?![a-z])').match(s, i)
    if m:
        return m.end(), '\\mathrm{d}_{%s}' % (m.group(1) or m.group(2)).replace('^2', '^{2}'), 'sym'
    m = re.compile(r't\^(\d+)_2g|t_?2g(?:\^(\d+))?(?![a-z\d])|e_g(?:\^(\d+|o))?(?![a-z\d])|eg\^(\d+)').match(s, i)
    if m:
        a, b, c, d = m.groups(); v = m.group()
        return m.end(), up('t^{%s}_{2g}' % a if a else ('t_{2g}' if v[0] == 't' else 'e_{g}') + ('^{%s}' % (b or c or d) if b or c or d else '')), 'sym'
    m = ORB.match(s, i)
    if m and '^' in m.group() and not re.compile(r'[_^\d]').match(s, m.end()):
        v = re.sub(r'\^(?:\((.*?)\)|(\d+(?:-\d+(?![\da-z]))?))', lambda q: '^{%s}' % (q.group(1) or q.group(2)), m.group())
        return m.end(), ('n' + up(v[1:]) if v[0] == 'n' else up(v)), 'sym'
    m = re.compile(r'(sp)([23])(?![\w^])|(3d)(\d{1,2})(?![\w^])').match(s, i)
    if m:
        return m.end(), up('%s^{%s}' % ((m.group(1), m.group(2)) if m.group(1) else (m.group(3), m.group(4)))), 'sym'
    for rx, f in ((r'S_?N([12])(?!\d)', lambda q: up('S_{N}%s' % q.group(1))), (r'(\d*)e(?:\^-(?!\d)|(?<=\de)-(?!\w))', lambda q: q.group(1) + up('e^{-}')), (r'G\*(?=[\s)/=;,.]|$)', lambda q: 'G^{*}'),
                  (r'pK_?([ab])(?![a-z])', lambda q: '\\mathrm{p}K_{\\mathrm{%s}}' % q.group(1)), (r'([Rr]ate)_(\d)(?!\d)', lambda q: '\\text{%s}_{%s}' % q.groups())):
        m = re.compile(rx).match(s, i)
        if m:
            return m.end(), f(m), 'sym'
    m = KNOWN.match(s, i)
    if m and m.group() in KSET:
        return m.end(), '%s_{%s}' % (m.group(1), up(m.group(2)) if m.group(2).isalpha() else m.group(2)), 'sym'
    m = re.compile(r'(%s)(?![a-z])|([A-Za-z])' % GN).match(s, i)
    if not m:
        return None
    b = m.group(); k = m.end(); x = GTEX.get(b, b); kind = 'greek' if m.group(1) else ''; nought = False
    if b in ('E', 'G', 'H', 'S', 'T', 'p', 'P', 'Lambda', 'lambda') and re.compile(r'0(?!\d|\.\d)|°').match(s, k):
        x += '^{\\circ}'; k += 1; kind = 'sym'; nought = True; m = re.compile(r'(cell|anode|cathode)(?![a-z])', re.I).match(s, k)
        if m:
            x += '_{%s}' % up(m.group(1)); k = m.end()
    elif not kind and s[k:k + 1].isalnum():
        return None
    seen = ''
    while s[k:k + 1] in ('_', '^') and s[k] not in seen:
        c = s[k]; r = _index(s, k + 1, b) if c == '_' else _power(s, k + 1)
        if not r or c == '_' and s[k + 1:k + 2] == '_':
            break
        x += ('{}' if c == '^' and nought else '') + '%s{%s}' % (c, r[1]); k = r[0]; kind = 'sym'; seen += c
    if b == 'Delta':
        m = re.compile(r' ?(?=[A-Zt](?![A-Za-z])|[A-Z][0_]|T[bf](?![a-z])|kappa|x(?![a-z ]))').match(s, k)
        if m and not (kind == 'sym' and re.search(r'Delta_[0oOt]$', s[i:k])) and s[k:k + 2] != ' A':
            r = symbol(s, m.end()); q = m.end()
            if r and r[2] != 'greek' or s[q:q + 1].isalpha():
                x += ' ' + (r[1] if r else s[q]); k = r[0] if r else q + 1; kind = 'sym'
    return (k, x, kind) if kind else None


def units(s, i, after):
    """(end, TeX, strong) of a run of units: with a power anywhere, or, after a number, without one"""
    m = USEQ.match(s, i); v = m.group() if m else ''
    while v and re.search(r' [A-Za-z]$', v):
        v = v[:-2]
    if '^' not in v:
        m = UBARE.match(s, i) if after else None
        if not m:
            return None
        v = m.group()
    x = re.sub(r'\^(?:\((.*?)\)|(-?\d+))', lambda q: '^{%s}' % (q.group(1) or q.group(2)), v); return i + len(v), up(re.sub(r' ?/ ?', '/', x).replace(' ', '\\,')), '^' in v


def number(v):
    pc = v.endswith('%'); v = v.rstrip('%'); m = re.fullmatch(r'(.+?)e\+?(.+)', v)
    if m:
        p = '10^{%s}' % m.group(2).strip('()'); v = p if m.group(1) == '1' else m.group(1) + '\\times ' + p
    return v.replace(',', '{,}').replace('·', '{\\cdot}') + ('\\%' if pc else '')


# -------------------------------------------------------------------------------------------- arrows
A_B = [re.compile(r'^(.*?)\s*\(above(?: the arrow)?\)(?:\s*[;,]\s*(.*?)\s*\(below(?: it| the arrow)?\))?$'), re.compile(r'^(.*?) over(?: the arrow)?\s*[;,]\s*(.*?) under(?: it| the arrow)?$'), re.compile(r'^(.*?)\s*\(beside the downward arrow\)()$')]


def stand(c):
    """(above, below) of a condition: a part the vault marks "(below it)" or "under it" stands under the arrow"""
    for rx in A_B:
        m = rx.match(c.strip())
        if m:
            return m.group(1), m.group(2) or ''
    return c.strip(), ''


def arrow(s, i):
    """(end, TeX) of the arrow at s[i], its condition above or below it"""
    for a, z, t in (('-[', ']->', 'right'), ('-[', ']<=>', 'eq'), ('<=>[', ']', 'eq'), ('<=[', ']=>', 'eq'), ('<-[', ']-', 'left'), ('-(', ')->', 'right')):
        if s.startswith(a, i):
            j = close(s, i + len(a) - 1)
            if j > 0 and s.startswith(z, j):
                o, u = stand(s[i + len(a):j]); o = '(%s)' % o if a == '-(' else o
                return j + len(z), '\\x%s%s{\\;%s\\;}' % ({'right': 'rightarrow', 'left': 'leftarrow', 'eq': 'rightleftharpoons'}[t], '[\\;%s\\;]' % mixed(u) if u else '', mixed(o))
    for a, x in (('<=>', '\\ce{<=>}'), ('<->', '\\longleftrightarrow '), ('->', '\\longrightarrow '), ('<-', '\\longleftarrow ')):
        if s.startswith(a, i) and not (a == '<-' and s[i + 2:i + 3].isdigit()):
            return i + len(a), x


def mixed(s):
    """words and formulae as one piece of TeX: for a condition, an index, an exponent"""
    out = ''
    for k, v in Conv(s, True).pieces():
        out += v if k == 'x' else '\\text{%s}' % intext(v)
    return out


def intext(v):
    v = re.sub(r'([%#&_${}])', r'\\\1', v.replace('\\', '\\textbackslash '))
    v = re.sub('[%s×≤≥≠±⇒]' % ''.join(GREEK.values()), lambda m: '}%s\\text{' % {'×': '\\times ', '≤': '\\le ', '≥': '\\ge ', '≠': '\\ne ', '±': '\\pm ', '⇒': '\\Rightarrow '}.get(m.group(), GSIGN.get(m.group())), v)
    return v.replace('^', '\\textasciicircum ').replace('~', '\\textasciitilde ')


# -------------------------------------------------------------------------------------------- the text as tokens
class T:
    __slots__ = ('k', 'v', 'sp', 'x', 's', 'm')

    def __init__(t, k, v, sp='', x='', s=False):
        t.k, t.v, t.sp, t.x, t.s, t.m = k, v, sp, x, s, -1


def lex(s):
    out, i, after, glue = [], 0, False, False
    while True:
        j = i
        while j < len(s) and s[j].isspace():
            j += 1
        sp = s[i:j]
        if j >= len(s):
            if sp:
                out.append(T('end', '', sp))
            break
        p = s[j - 1] if j else ' '; c = s[j]; t = None; free = glue or not (p.isalnum() or p in '_^'); word = p == '-' and s[j - 2:j - 1].islower() and j > 1 and s[j - 3:j - 2].isalpha(); glue = False
        r = arrow(s, j) if c in '-<' else None
        if r:
            t = T('arr', s[j:r[0]], sp, r[1], True)
        elif c == '_' and re.compile(r'_{2,}').match(s, j):
            t = T('pun', re.compile(r'_+').match(s, j).group(), sp)
        elif free:
            u = units(s, j, after and not word) if c.isalpha() and not word else None
            r = None if u else symbol(s, j) if re.compile(r'S_?N[12]|\d?[spdf]\^|\d+e\^?-(?!\d)|3d\d|d_|[EGHSTpP]0|K_|P_|C_|V_|W_|B_|H_|S_|I_|[KTWMkxywQE](?:a|b|c|f|cell)(?![A-Za-z0-9])').match(s, j) and not word else None
            q = None if u or r else species(s, j) if re.compile(r"[A-Z(\[\-=>^\d]|(?:[ompn]|cis|trans|tert|sec|iso)-[A-Z(\[]").match(s, j) else None
            if q and word and not (q[3] or len(q[1]) > 7):
                q = None
            if u:
                t = T('unit', s[j:u[0]], sp, u[1], u[2])
            elif q:
                t = T(q[2], s[j:q[0]], sp, q[1], True)
            elif c.isalpha() or r:
                r = r or (symbol(s, j) if not word or re.compile(r'(?:%s)(?![a-z])' % GN).match(s, j) else None)
                g = GLUE.match(s, j); m = PROD.match(s, j); f = re.compile(r'(?:[Aa]ntilog|log|ln)(?![a-z])').match(s, j)
                if f:
                    t = T('fn', f.group(), sp, {'log': '\\log ', 'ln': '\\ln '}.get(f.group(), '\\operatorname{%s}' % f.group()), True)
                    glue = True
                elif r:
                    t = T(r[2], s[j:r[0]], sp, r[1], r[2] == 'sym'); glue = True
                elif m:
                    t = T('prod', m.group(), sp, m.group())
                elif g:
                    t = T('prod', g.group(), sp, g.group()); glue = True
                elif re.compile(r'd(?:t|x)(?![a-z])').match(s, j) and p == '/':
                    t = T('let', s[j:j + 2], sp, '\\mathrm{d}' + s[j + 1])
                elif s.startswith('sqrt(', j) and close(s, j + 4) > 0:
                    e = close(s, j + 4); t = T('sym', s[j:e + 1], sp, '\\sqrt{%s}' % mixed(s[j + 5:e]), True)
                else:
                    m = re.compile(r'(?:%s)(?![A-Za-z\d])' % ATOM.pattern).match(s, j)
                    t = T('el', m.group(), sp, '\\ce{%s}' % m.group()) if m and not word and (len(m.group()) > 1 and m.group() not in WORDY) else None
        if t is None and (c.isdigit() or c == '.' and s[j + 1:j + 2].isdigit() and not p.isalnum()):
            m = NUM.match(s, j); t = T('num', m.group(), sp, number(m.group()), 'e' in m.group()); glue = True
            r = re.compile(r' ?deg(?: ?C)?(?![a-z])').match(s, m.end())
            if r:
                t.v, t.x = s[j:r.end()], t.x + ('\\,^{\\circ}\\mathrm{C}' if r.group().endswith('C') else '^{\\circ}')
        if t is None and re.compile(r'deg ?C(?![A-Za-z])').match(s, j) and free:
            t = T('unit', re.compile(r'deg ?C').match(s, j).group(), sp, '{}^{\\circ}\\mathrm{C}')
        if t is None and c.isalpha():
            m = re.compile(r"[A-Za-z]+").match(s, j); v = m.group(); one = len(v) == 1 and (free or p.isdigit() or p in '^_') and not word
            t = T('let' if one else 'word', v, sp, v)
        if t is None:
            m = re.compile(r'<=|>=|!=|=>|\+-|\|\|').match(s, j); v = m.group() if m else c; t = T('op' if v in OPS else 'pun', v, sp, OPS.get(v, v))
        after = t.k == 'num' and not t.v.endswith('%') and 'deg' not in t.v; out.append(t); i = j + len(t.v)
    st = []
    for i, t in enumerate(out):
        if t.k == 'pun' and t.v in '([':
            st.append(i)
        elif t.k == 'pun' and t.v in ')]' and st and out[st[-1]].v == {')': '(', ']': '['}[t.v]:
            j = st.pop(); out[j].m, t.m = i, j
    return out


# -------------------------------------------------------------------------------------------- maths runs
class N:
    """a piece of a maths run: x TeX, j the next token, k kind, s worth typesetting, g inside of its round bracket, f one stacked fraction, nf a fraction of plain numbers"""
    __slots__ = ('x', 'j', 'k', 's', 'g', 'f', 'nf', 'sp', 'rel', 'let', 'chem')

    def __init__(n, x, j, k, s=False, g=None, f=False, nf=False, sp='', rel=0, let=False, chem=False):
        n.x, n.j, n.k, n.s, n.g, n.f, n.nf, n.sp, n.rel, n.let, n.chem = x, j, k, s, g, f, nf, sp, rel, let, chem


END = T('end', '', ' ')


class Conv:
    def __init__(self, s, flat=False, runs=True):
        self.t, self.flat, self.runs, self.chem = lex(s), flat, runs, False

    def tok(self, i):
        return self.t[i] if 0 <= i < len(self.t) else END

    def label(self, i):
        """(a) (ii) (A) (1): the label of a part, a compound or an equation, not a factor"""
        t, j = self.tok(i), self.tok(i).m; v = self.tok(i + 1).v; p = self.tok(i - 1)
        if t.v != '(' or j != i + 2 or not re.fullmatch(r'[A-Za-z]|\d|[ivx]+|[IVX]+', v):
            return False
        return not (t.sp == '' and p.k in ('let', 'sym', 'num', 'prod', 'fn') or t.sp == '' and p.v in (')', ']') and i or p.k == 'op' or self.tok(j + 1).v == '^' and self.tok(j + 1).sp == '' or self.is_x(i - 1))

    def is_x(self, i):
        t = self.tok(i); a, b = self.tok(i - 1), self.tok(i + 1)
        if t.k != 'let' or t.v not in 'xX':
            return False
        if not t.sp and not b.sp:
            return t.v == 'x' and a.k == 'num' and b.k == 'num'
        if t.v == 'x' and not b.sp and b.k == 'num' and (a.k == 'num' or a.v in '½¼'):
            return True
        left = a.k in ('num', 'sym', 'unit', 'let', 'greek', 'prod', 'conc') or a.v in (')', ']', '½') or a.k == 'word' and b.k in ('num', 'word') and a.v[0].isupper()
        right = b.k in ('num', 'sym', 'greek', 'prod', 'conc') or b.k == 'let' and b.v != 'x' or b.v in ('(', '[') and (b.m > 0 and not any(q.k == 'word' for q in self.t[i + 2:b.m])) or b.k == 'word' and a.k == 'word' and b.v[0].isupper()
        return bool(t.sp and b.sp and left and right and not (t.v == 'X' and not (a.k in ('num',) or a.v == ')')))

    def factor(self, i, hi):
        t = self.tok(i); n = None
        if i >= hi or t.k in ('end', 'word', 'arr', 'op') or self.is_x(i):
            return None
        if t.k == 'pun':
            if t.v in ('(', '[') and 0 <= t.m < hi and not self.label(i):
                chem = self.chem; self.chem = chem or t.v == '[' and t.m <= i + 3 or t.v == '(' and self.tok(i - 1).k == 'sym' and self.tok(i - 1).v[0] == 'E'; r = self.expr(i + 1, t.m); self.chem = chem
                if r is None or r.j != t.m:
                    return None
                big = 'dfrac' in r.x; a, b = ('\\left' + t.v, '\\right' + self.tok(t.m).v) if big else (t.v, self.tok(t.m).v)
                n = N(a + r.x + b, t.m + 1, 'grp', r.s or r.f and not r.nf, r.x if t.v == '(' else None, r.f, r.nf, t.sp)
            elif t.v == '|' and not self.tok(i + 1).sp:
                chem = self.chem; self.chem = True; r = self.factor(i + 1, hi); self.chem = chem; e = self.tok(r.j) if r else END
                if not r or e.v != '|' or e.sp:
                    return None
                n = N('|%s|' % r.x, r.j + 1, 'grp', r.s, sp=t.sp)
            else:
                return None
        elif t.k == 'fn':
            a = self.factor(i + 1, hi)
            if a is None or a.k in ('spe', 'unit') or a.k == 'let' and self.tok(a.j).k == 'word':
                return None
            z = self.tok(a.j); more = z.v in ('*', '/') or self.is_x(a.j) or a.j < hi and self.joins(a, a.j, hi)
            return N(t.x + (a.g if a.f and a.g is not None and not more else a.x), a.j, 'fn', True, sp=t.sp)
        elif t.k in ('num', 'unit', 'spe', 'conc', 'sym', 'greek', 'prod'):
            n = N(t.x, i + 1, t.k, t.s, sp=t.sp, chem=t.k == 'spe', let=t.k in ('greek', 'prod'))
        elif t.k == 'el':
            n = N(t.x, i + 1, 'el', sp=t.sp, chem=False)
        elif t.k == 'let':
            n = N(up(t.v) if self.chem and t.v.isupper() else t.x, i + 1, 'let', sp=t.sp, let=True)
        while n and n.j < hi:                                                       # powers and indices that follow a bracket, a number or a letter
            a, b = self.tok(n.j), self.tok(n.j + 1); r = None
            if a.sp:
                break
            if t.v == '[' and n.j == t.m + 1 and (a.k == 'num' and a.v == '0' or a.k == 'let' and a.v == 'o') or t.k == 'conc' and t.v[-1] == ']' and n.j == i + 1 and a.v in ('0', 'o'):
                n = N(n.x + '_{%s}' % (a.v if a.v == '0' else up('o')), n.j + 1, 'grp', True, sp=n.sp); continue
            if a.v in ('^', '_') and not b.sp and b.k != 'end':
                raw = ''; q = n.j + 1; sign = ''
                if b.v in ('+', '-'):
                    sign = b.v; q += 1; b = self.tok(q)
                if b.v == '(' and b.m > 0:
                    r = b.m + 1; raw = ''.join(z.sp + z.v for z in self.t[q + 1:b.m])
                elif b.k == 'num' and self.tok(q + 1).v == '/' and self.tok(q + 2).k == 'num' and a.v == '^' and not self.tok(q + 1).sp:
                    r = q + 3; raw = b.v + '/' + self.tok(q + 2).v
                elif b.k in ('num', 'let', 'el') or b.k == 'word' and a.v == '_':
                    r = q + 1; raw = b.v
                if r:
                    n = N(n.x + '%s{%s%s}' % (a.v, sign, mixed(raw) if not re.fullmatch(r'[a-zA-Z\d./]+', raw) or raw in GREEK else up('o') if raw == 'o' else raw), r, 'grp' if n.k != 'num' else 'pow', True, sp=n.sp); continue
            break
        return n

    def joins(self, p, j, hi):
        """token j stands beside the factor p as a product (or a number's unit)"""
        t = self.tok(j)
        if t.k in ('end', 'word', 'arr', 'op') or self.is_x(j) or t.k == 'pun' and t.v not in '([|':
            return False
        if not t.sp:
            return p.k not in ('spe',) and t.v != '|' and not (p.k == 'unit' and t.k not in ('pun',))
        if t.k == 'unit':
            return p.k in ('num', 'pow')
        if p.k in ('unit', 'spe', 'el') or t.k == 'num' or t.v == '|':
            return False
        if t.k in ('spe', 'conc'):
            return p.k in ('num', 'let', 'sym') and t.k == 'conc' or p.k == 'num' or p.k == 'grp' and p.nf
        if t.k in ('let', 'prod', 'el', 'greek'):
            n = self.tok(j + 1); return p.k in ('sym', 'conc', 'prod') and t.v in 'xmcnRT' and n.k == 'word' or t.v not in ('a', 'A') and not (n.k == 'word' and n.sp) and t.k != 'el' and not (p.k == 'let' and n.k not in ('op', 'pun', 'let', 'prod', 'end') and not self.is_x(j + 1))
        if t.v in ('(', '['):
            return not self.label(j) and p.k != 'num' or t.v == '(' and p.k == 'num' and (t.m > j + 2 or '.' in self.tok(j + 1).v)
        return True

    def chain(self, j, hi):
        ns = []
        while j < hi and (not ns or self.joins(ns[-1], j, hi)):
            n = self.factor(j, hi)
            if n is None:
                break
            ns.append(n); j = n.j
        return ns

    def join(self, ns):
        x = ''; p = None
        for n in ns:
            v = n.g if n.f and n.g is not None and not (p is not None and p.k in ('num', 'pow') and n.nf) and not self.flat else n.x
            x += ('\\,' if p is not None and (n.sp and p.k != 'fn' and n.k != 'fn' or n.k == 'unit' and n.sp) else '') + (' ' if x[-1:].isalpha() and v[:1].isalpha() else '') + v; p = n
        return x

    def term(self, j, hi):
        """factors joined by times signs and slashes; a fraction is stacked when it can't be misread"""
        cs = self.chain(j, hi)
        if not cs:
            return None
        items = [cs]; ops = []; j = cs[-1].j
        while j < hi:
            t = self.tok(j); op = '×' if self.is_x(j) and t.v == 'x' else 'X' if self.is_x(j) else t.v if t.k == 'op' and t.v in '*/' else None
            c = self.chain(j + 1, hi) if op else None
            if not c or op == '/' and self.tok(j + 1).k == 'op':
                break
            ops.append(op + (' ' if t.sp and self.tok(j + 1).sp else '')); items.append(c); j = c[-1].j
        alln = [n for c in items for n in c]
        out = N('', j, 'term', any(n.s or n.f and not n.nf for n in alln), sp=cs[0].sp, let=any(n.let for n in alln), chem=any(n.chem for n in alln))
        k = 0; x = ''; single = False; nf = False
        while k < len(items):
            L = items[k]; o = ops[k].strip() if k < len(ops) else ''
            if o == '/' and not self.flat and self.stack(items, ops, k):
                R = items[k + 1]; rest = R[1:] if len(R) > 1 and R[0].g is not None else []; D = R[:1] if rest else R
                bare = lambda ns: ns[0].g if len(ns) == 1 and ns[0].g is not None else self.join(ns)
                num = all(n.k == 'num' and not n.s for n in L + D); a, b = bare(L), bare(D); fr = '\\dfrac{%s}{%s}' % (a.replace('\\dfrac', '\\frac'), b.replace('\\dfrac', '\\frac'))
                y = fr + (('\\,' if rest[0].sp else '') + self.join(rest) if rest else ''); nf = num; single = len(items) == 2 and not rest; k += 2
                if not num:
                    out.s = out.s or any(n.k not in ('num', 'grp') or n.s for n in L + D) or True
            else:
                y = self.join(L); k += 1
            x += y; o = ops[k - 1] if k - 1 < len(ops) and k <= len(ops) else ''
            if k < len(items):
                w = o.strip(); nxt = items[k][0].k in ('num', 'pow')
                x += '\\times ' if w == '×' else '\\mathbin{\\mathrm{X}}' if w == 'X' else ('\\;/\\;' if o.endswith(' ') else '/') if w == '/' else ('\\times ' if nxt else '\\,')
        out.x, out.f, out.nf = x, single, nf
        if len(items) == 1 and len(cs) == 1:
            out.k = cs[0].k; out.f = cs[0].f and cs[0].g is not None and not self.flat; out.nf = cs[0].nf
        return out

    def stack(self, items, ops, k):
        L, R = items[k], items[k + 1]; before = ops[k - 1].strip() if k else ''; behind = ops[k + 1].strip() if k + 1 < len(ops) else ''
        if before == '/' or behind == '/' or behind and R[-1].g is None and R[-1].x[-1:] != ']':
            return False
        if all(n.k in ('spe', 'el') for n in L + R) or any(n.k in ('unit', 'spe', 'el') for n in L):
            return False
        if L[-1].k == 'fn' and not L[-1].x.endswith(')') and not L[-1].x.endswith(']'):
            return False
        if len(R) == 1:
            return R[0].k not in ('unit', 'spe', 'el', 'fn')
        if R[0].g is not None and R[1].sp or R[0].k == 'grp' and R[0].x[0] in '[|\\' and R[1].sp and R[1].k == 'fn':
            return R[1].k != 'unit' or True
        if len(R) == 2 and R[0].k == 'num' and R[1].k == 'unit' and not R[1].sp:
            return True
        return all(n.k in ('grp', 'conc') and not n.sp for n in R[1:]) and R[0].k in ('grp', 'conc') and R[0].x[0] == '['

    def expr(self, i, hi, top=False):
        """the maths that starts at token i and runs no further than hi"""
        t = self.tok(i); x = ''; j = i
        if t.k == 'op' and (t.v in '+-' or t.v in '+-' or top and t.v in REL):
            if self.tok(i + 1).sp and top and t.v not in REL:
                return None
            x = t.x; j = i + 1; s = self.tok(j)
            if t.v in REL and s.k == 'op' and s.v in '+-':
                x += s.x; j += 1
        q = self.term(j, hi)
        if q is None:
            return None
        R = N(x + q.x, q.j, q.k, q.s, f=q.f and not x, nf=q.nf, let=q.let, chem=q.chem, rel=int(bool(x) and t.v in REL)); many = 1
        while R.j < hi:
            t = self.tok(R.j)
            if t.k != 'op' or t.v in '*/':
                break
            j = R.j + 1; s = self.tok(j); y = t.x
            if s.k == 'op' and s.v in ('+', '-') and t.v != s.v:
                y += '{%s}' % s.x if t.v not in REL else s.x; j += 1
            q = self.term(j, hi)
            if q is None:
                break
            R.x += y + (' ' if y[-1:].isalpha() else '') + q.x; R.j = q.j; R.s = R.s or q.s; R.let = R.let or q.let; R.chem = R.chem or q.chem; R.rel += t.v in REL; R.nf = R.nf or q.nf; R.f = False; R.k = 'sum'; many += 1
        return R

    def run(self, i):
        """(TeX, next token) of the run that starts at i, or None when the token is a word or stands as text"""
        t = self.tok(i); self.chem = False; r = self.expr(i, len(self.t), True) if self.runs else None
        if r is None and not self.runs and t.x and t.s and t.k not in ('fn', 'arr'):
            r = N(t.x, i + 1, t.k, True)
        prev = self.tok(i - 1).k == 'arr'
        if r is None:
            return ('\\,' + t.x.strip() + '\\,', i + 1) if t.k == 'arr' else None
        z = self.tok(r.j); arr = z.k == 'arr' and self.runs
        if (arr or prev or r.chem) and self.runs:
            self.chem = True; r = self.expr(i, len(self.t), True); self.chem = False
        if arr:
            return r.x + z.x.strip() + '\\,', r.j + 1
        bar = r.k == 'el' and r.j == i + 1 and ('|' in self.tok(i - 1).v or '|' in z.v)
        if r.s and not (r.k == 'greek' and r.j == i + 1) or prev and r.k in ('let', 'el', 'num', 'term') or bar or r.rel and (r.let or r.nf) and r.j > i + 2 and not self.tok(i).k == 'el':
            return r.x, r.j
        return None

    def pieces(self):
        """[('t', words) or ('x', TeX)]"""
        out, i = [], 0
        while i < len(self.t):
            t = self.t[i]; r = self.run(i)
            if r:
                out += [('t', t.sp), ('x', r[0])]; i = r[1]; continue
            v = GREEK[t.v] if t.k == 'greek' else '×' if t.v == 'x' and self.is_x(i) else t.v
            v = re.sub(r' ?deg ?C$', ' °C' if t.k == 'num' else '°C', re.sub(r' ?deg$', '°', v)) if t.k in ('num', 'unit') else {'<=': '≤', '>=': '≥', '!=': '≠', '=>': '⇒', '+-': '±'}.get(v, v) if t.k == 'op' else v
            if v == '-' and (self.tok(i + 1).k == 'num' and not self.tok(i + 1).sp and (t.sp or not i or self.tok(i - 1).v in ('(', '[', '='))):
                v = '−'
            elif v == '-' and t.sp and self.tok(i + 1).sp and i and {self.tok(i - 1).k, self.tok(i + 1).k} != {'num', 'word'}:      # 1 - chloro keeps its hyphen
                v = '–'
            out.append(('t', t.sp + v)); i += 1
        res = []
        for k, v in out:
            if not v:
                continue
            if res and res[-1][0] == k == 't':
                res[-1] = (k, res[-1][1] + v)
            else:
                res.append((k, v))
        return res


def _build(text, way):
    if way == 2:
        return esc(text)
    out = []; P = Conv(text, way == 1, way == 0).pieces()
    for n, (k, v) in enumerate(P):
        if k == 'x':
            if n + 1 < len(P) and re.match(r'[.,;:](?!\d)', P[n + 1][1]):               # a stop stays with its formula at a line's end
                v += '\\text{%s}' % P[n + 1][1][0]; P[n + 1] = ('t', P[n + 1][1][1:])
            out.append('<tex>%s</tex>' % esc(v.strip()))
        else:
            out.append(esc(v))
    return ''.join(out)


@functools.lru_cache(maxsize=None)
def _html(text):
    for way in (0, 1):
        try:
            h = _build(text, way)
            if not differs(text, h):
                return h, way
        except (IndexError, RecursionError, TypeError, AttributeError):
            pass
    return esc(text), 2


def html(text):
    """the vault text of a stem, an option or a scheme line as HTML with <tex> runs"""
    return _html(text or '')[0]


def how(text):
    return ('set', 'flat', 'plain')[_html(text or '')[1]]


# -------------------------------------------------------------------------------------------- nothing lost: a reading of its own, not the converter's
SIGN = {'−': '-', '–': '-', '≡': '#', '′': "'", '·': '.', '×': 'x'}                  # the vault types a times sign as the letter x


def _vault(s):
    """the vault's text as one line: ° for a nought or deg, Greek letters, × for a times sign, → with what stands above and then below it"""
    def cond(m_open, m_close, sign):
        nonlocal s
        i = 0
        while True:
            i = s.find(m_open, i)
            if i < 0:
                return
            j = close(s, i + len(m_open) - 1)
            if j > 0 and s.startswith(m_close, j):
                c = s[i + len(m_open):j]
                c = re.sub(r'\s*\((?:above|below|beside)(?: the| it)?(?: downward)?(?: arrow)?\)', '⟂', c) if re.search(r'\((?:above|below|beside)', c) else re.sub(r' (?:over|under)(?: the arrow| it)?(?=\s*[;,]|$)', '⟂', c) if re.search(r' over\b.* under\b', c) else c
                c = re.sub(r'⟂\s*[;,]?', '', c); s = s[:i] + ' ' + sign + ' ' + c + ' ' + s[j + len(m_close):]
            i += 1
    for a, b, g in (('-[', ']->', '→'), ('-[', ']<=>', '⇌'), ('<=>[', ']', '⇌'), ('<=[', ']=>', '⇌'), ('<-[', ']-', '←')):
        cond(a, b, g)
    s = re.sub(r'-(\([^()]*\))->', r'→\1', s); s = s.replace('<=>', '⇌').replace('<->', '↔').replace('->', '→'); s = re.sub(r'<-(?!\d)', '←', s).replace('=>', '⇒')
    s = re.sub(r'(?<![\d.])1e\+?(-?\d+)', r'10\1', s); s = re.sub(r'(?<![\d.])1e(?=\()', '10', s); s = re.sub(r'(\d)e\+?(-?\d+)', r'\1×10\2', s)
    s = re.sub(r'(?<![A-Za-z])(%s)(?![a-z])' % GN, lambda m: GREEK[m.group(1)], s); s = re.sub(r'\^delta(?=[+-])', '^δ', s); s = re.sub(r'(?<![A-Za-z])sqrt\(', '√(', s)
    s = re.sub(r'(?:(?<![a-z])|(?<=(?<![A-Za-z])n))([EGHSTpP]|Λ|λ)0(?!\d|\.\d)', r'\1°', s); s = re.sub(r'(?<=\d) ?deg\b|\bdeg(?= ?C\b)', '°', s); s = re.sub(r'(?<!\^)\+-', '±', s).replace('!=', '≠').replace('<=', '≤').replace('>=', '≥')
    return re.sub(r'\*(?=\d)', '×', re.sub(r'(?<=[\w)\]])\*(?=[a-zΔ√(\[]|[A-Z][_^*)0]|[A-Z]\w*_)', '', s))


def _untex(s):
    """a <tex> run read back as the same line; brackets that a fraction, an index or a root may have taken are credited"""
    out, i, free = '', 0, 0

    def arg(i, o='{', c='}'):
        while s[i:i + 1] == ' ':
            i += 1
        if s[i:i + 1] != o:
            return s[i:i + 1], i + 1
        d = 0
        for j in range(i, len(s)):
            d += (s[j] == '{') - (s[j] == '}') if o == '{' else (s[j] == '[') - (s[j] == ']') if s[j] in '[]' else 0
            if d == 0:
                return s[i + 1:j], j + 1
        return s[i + 1:], len(s)
    sign = {'times': '×', 'circ': '°', 'pm': '±', 'le': '≤', 'ge': '≥', 'ne': '≠', 'log': 'log', 'ln': 'ln', 'cdot': '.', 'sim': '~', 'longrightarrow': '→', 'longleftarrow': '←', 'longleftrightarrow': '↔', 'Rightarrow': '⇒', 'left': '', 'right': '', 'mathrm': '', 'text': '', 'ce': '',
            'bond': '', 'mathbin': '', 'operatorname': '', 'textasciicircum': '^', 'textasciitilde': '~', 'varepsilon': 'ε'}
    while i < len(s):
        c = s[i]
        if c == '\\':
            m = re.compile(r'\\([A-Za-z]+) ?').match(s, i)
            if not m:
                out += '' if s[i + 1:i + 2] in ',;! ' else s[i + 1:i + 2]; i += 2; continue
            w = m.group(1); i = m.end()
            if w in ('dfrac', 'frac', 'tfrac'):
                a, i = arg(i); b, i = arg(i); p, q = _untex(a), _untex(b); out += p[0] + '/' + q[0]; free += 3 + p[1] + q[1]
            elif w == 'sqrt':
                a, i = arg(i); p = _untex(a); out += '√' + p[0]; free += 1 + p[1]
            elif w in ('xrightarrow', 'xleftarrow', 'xrightleftharpoons'):
                b = ''
                if s[i:i + 1] == '[':
                    b, i = arg(i, '[', ']')
                a, i = arg(i); p, q = _untex(a), _untex(b); out += {'xr': '→', 'xl': '←'}[w[:2]] if 'harp' not in w else '⇌'; out += p[0] + q[0]; free += p[1] + q[1]
            elif w == 'ce' and s.startswith('{<=>}', i):
                out += '⇌'; i += 5
            else:
                out += sign[w] if w in sign else GREEK[w]
        elif c in '^_':
            a, i = arg(i + 1); p = _untex(a); out += p[0]; free += 1 + p[1]
        else:
            out += '' if c in '{} ' else c; i += 1
    return out, free


def _line(x):
    """(canonical line, bracket credit) of vault text or of HTML"""
    if '<tex>' in x or re.search(r'&(?:lt|gt|amp);', x):
        s, free = '', 0
        for n, p in enumerate(re.split(r'<tex(?: d)?>(.*?)</tex>', x, flags=re.S)):
            if n % 2:
                a, f = _untex(_h.unescape(p)); s += a; free += f
            else:
                s += _h.unescape(re.sub(r'<[^<>]*>', '', p))
    else:
        s, free = _vault(x), 0
    for a, b in SIGN.items():
        s = s.replace(a, b)
    s = re.sub(r'(?<!_)_(?!_)|\^|\s', '', s); return s, free


def plain(x):
    return _line(x)[0]


def bag(x):
    return collections.Counter(plain(x))


def differs(text, h):
    """what the HTML h lacks (+) or adds (-) against the vault's text; brackets may go only in pairs that a fraction, an index or a root made needless"""
    a, _ = _line(text); b, free = _line(h) if '<tex>' in h or '&' in h else (_line(_h.escape(h, quote=False) + '&amp;')[0][:-1], 0); D = []
    cut = lambda s: re.sub(r'[()]', '', s); p, q = cut(a), cut(b); A, B = collections.Counter(a), collections.Counter(b)
    if p != q:
        D = [(c, n) for c, n in sorted((A - B).items()) if c not in '()'] + [(c, -n) for c, n in sorted((B - A).items()) if c not in '()']
        if not D:
            k = next(i for i, (u, v) in enumerate(zip(p, q)) if u != v); D = [('order', p[max(0, k - 6):k + 8], q[max(0, k - 6):k + 8])]
    lost = (A['('] - B['('], A[')'] - B[')'])
    if lost[0] != lost[1] or not 0 <= lost[0] <= free:
        D.append(('brackets',) + lost)
    return D


def check(text):
    return differs(text or '', html(text))


if __name__ == '__main__':
    for line in sys.argv[1:]:
        print(html(line)); print('   ', how(line), check(line))
