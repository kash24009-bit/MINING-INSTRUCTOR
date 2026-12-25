#!/usr/bin/env python3
"""mathtext.py - the vaults' linear notation as typeset HTML, for Maths and Physics (chemtext.py does Chemistry).

    html(text, sub='MAT') -> HTML; formulae are <tex>…</tex> runs for sheet.py (KaTeX), words stay words
    check(text, sub)      -> [] when every letter, digit and sign of the vault's text is in the output, else what differs

Nothing is reworded. A fraction a/b is stacked only when it can't be misread; "sin A/2" or "1/2mv^2" keep their slash, as the
vault has them. Brackets that only group a numerator, a denominator, an exponent, an index or a root go; no other sign does.
Notation read: vec() sqrt() bar() hat() i^ int_a^b lim_() sum_() [[a, b], [c, d]] det[[…]] {a, x < 0; b, x >= 0} ]_a^b |_a^b
x^2 x^(n+1) a_ij f'(x) dy/dx 3.0e-3 1e7 eps0 mu0 => <= >= != -> +/- in inf U n (after P) <1, 2, 3> deg ohm microF Angstrom,
Greek names, units after a number, " x " as a times or cross sign and x as a letter."""
import html as _h, re, sys

GREEK = 'alpha beta gamma Gamma delta Delta epsilon eps zeta eta theta Theta kappa lambda Lambda mu nu xi Xi pi Pi rho sigma Sigma tau phi Phi chi psi Psi omega Omega'.split()
GTEX = {g: '\\' + g for g in GREEK}; GTEX.update(eps='\\varepsilon', epsilon='\\varepsilon')
GR = '|'.join(sorted(GREEK, key=len, reverse=True))
FN = {f: '\\' + f for f in 'sin cos tan sec cot sinh cosh tanh log ln exp max min det'.split()}
FN.update(cosec='\\operatorname{cosec}', cosech='\\operatorname{cosech}', adj='\\operatorname{adj}', Adj='\\operatorname{Adj}', tr='\\operatorname{tr}', Max='\\operatorname{Max}', Min='\\operatorname{Min}', sgn='\\operatorname{sgn}')
SMALL = set("""is in of to at by on or if as an be it we so no do up us he me my go am and the are for has its can one two any all not per let now but was may use had out who how why get
put set say odd six ten sum key end via due yes did own few old new big top low see non net gas ray air arc sun man men boy car van bag box cup day job law net oil ore pen row run sea sky tax toy war way web win air
his her she him you our your off too age ago aid ask bad bar bed bit cut dog ear eat egg eye far fat fit fly fun gap guy hat hit hot ice ill ink key kid lab lay led leg let lie lip lot mix mud nor nut pay pie pin pit pot raw red rid rod saw sit son tea tie tip try use wet sic ie eg vs etc nth ith""".split())
MATHID = set('dx dy dz dt du dv dw dr dh dl dA dV dS dP dC dR dU dB dI dQ dW dE dq ds dm di db dp dN dn xy yz zx xyz ax ay az bx by bz cx cy cz kx ky px py qx ry mx nx ny mn ab bc ca abc pq qr rs kA kI aI bI hc kq mv nh ne qB qE qV eV0 eB IB nI LC RC LR nl kt mt vt at xe ye ij jk ik ki kj ji'.split()) - {'at', 'by'}
UNITS = set("""m cm mm km nm pm fm um s ms ns us min h g kg mg K J kJ mJ eV keV MeV GeV meV V mV kV MV A mA uA W mW kW MW N C mC nC pC F pF nF uF H mH T mT G Hz kHz MHz GHz Pa atm rad Wb ohm mho S D u L ml lux
sec hr amu dioptre diopter volt watt tesla weber henry farad coulomb newton joule kelvin ampere hertz Angstrom Ang microF microC microA microV microm microT microH microJ microW microS micros degC kohm Mohm units""".split())
MAT_UNITS = set('m cm mm km s kg g h min units'.split())
UOUT = {'ohm': 'Ω', 'kohm': 'kΩ', 'Mohm': 'MΩ', 'Angstrom': 'Å', 'Ang': 'Å', 'um': 'μm', 'uA': 'μA', 'uF': 'μF', 'us': 'μs', 'degC': '°C'}
FACTORS = set('area length breadth depth height width base speed velocity time distance force displacement rate cost price mass charge voltage current power resistance density volume pressure perimeter work torque field'.split())
LEX = re.compile(r"""(?P<sp>\s*)(?:(?P<num>\d+(?:\.\d+)?(?:e[+-]?\d+)?|\.\d+)|(?P<arrow>=>|<=>|->|=/=|!=|<=|>=|\+/-|\+-|~=|==)|(?P<dots>\.\.\.+|…)|(?P<abbr>(?:[A-Za-z]\.){2,}(?:[A-Za-z](?![A-Za-z]))?)|(?P<poss>[A-Za-z]{2,}'(?:s|t|re|ll|ve)(?![A-Za-z]))|(?P<id>[A-Za-z]+)|(?P<ch>.))""", re.S)
REL = {'=': '=', '<': '<', '>': '>', '=>': '\\Rightarrow ', '<=>': '\\Leftrightarrow ', '->': '\\to ', '!=': '\\neq ', '=/=': '\\neq ', '<=': '\\le ', '>=': '\\ge ', '~=': '\\approx ', '==': '\\equiv ', '≡': '\\equiv '}
OPS = {'+': '+', '-': '-', '+/-': '\\pm ', '+-': '\\pm ', '±': '\\pm ', '×': '\\times ', '·': '\\cdot ', '÷': '\\div '}
OPEN, CLOSE = '([{', ')]}'
VAR_AFTER = set('is are and or for if such so then when where with from to be will can has have as in on by at increases decreases'.split())
ROMAN = re.compile(r'^(?:i{1,3}|iv|v|vi{1,3}|ix|x|I{1,3}|IV|V|VI{1,3}|IX|X)$')


class T:
    __slots__ = ('k', 'v', 'sp', 'm', 'pos')

    def __init__(s, k, v, sp, pos):
        s.k, s.v, s.sp, s.m, s.pos = k, v, sp, -1, pos


def lex(s):
    out = []
    for m in LEX.finditer(s):
        k = m.lastgroup if m.lastgroup != 'sp' else None
        if k is None:
            continue
        v = m.group(k); sp = m.group('sp')
        if k == 'num' and 'e' in v and s[m.end():m.end() + 1].isalpha() and not re.match(r'(?:%s)\b' % '|'.join(UNITS), s[m.end():]):
            k = 'num'
        out.append(T(k, v, sp, m.start(k)))
    st = []
    for i, t in enumerate(out):
        if t.k == 'ch' and t.v in OPEN:
            st.append(i)
        elif t.k == 'ch' and t.v in CLOSE and st:
            j = st.pop(); out[j].m, t.m = i, j
    return out


class N:
    """a node of a maths run: tex, kind (f factor, o operator, r relation, s slash, p punctuation, i integral or sum), sp (space before)"""
    __slots__ = ('x', 'k', 'sp', 'fn', 'num', 'grp', 'tall', 'dif')

    def __init__(s, x, k='f', sp='', fn=False, num=False, grp=None, tall=False, dif=False):
        s.x, s.k, s.sp, s.fn, s.num, s.grp, s.tall, s.dif = x, k, sp, fn, num, grp, tall, dif


class Conv:
    def __init__(self, s, sub):
        self.s, self.sub, self.t = s, sub, lex(s); self.units = MAT_UNITS if sub == 'MAT' else UNITS

    # ---------------------------------------------------------------- what a token is
    def tok(self, i):
        return self.t[i] if 0 <= i < len(self.t) else T('end', '', ' ', -1)

    def word(self, i):
        """True when token i is an English word or an acronym, not a symbol"""
        t = self.tok(i); v = t.v
        if t.k != 'id':
            return False
        if v in GTEX or v in FN or v in ('vec', 'sqrt', 'cbrt', 'int', 'oint', 'lim', 'inf', 'eps') or re.fullmatch(r'd?(?:%s)' % GR, v) or re.fullmatch(r'(?:Delta|delta)[A-Za-z]', v):
            return v in ('max', 'min', 'Max', 'Min', 'det', 'exp', 'int', 'lim', 'inf', 'adj', 'tr') and not self.operand_near(i) and v not in ('inf', 'adj', 'int') or False
        if v == 'sum' or v == 'bar' or v == 'hat':
            n = self.tok(i + 1); return not (n.v in ('_',) and not n.sp or (v != 'sum' and n.v == '(' and not n.sp))
        if len(v) == 1:
            return self.article(i)
        if v == 'in':
            return not self.member(i)
        n = self.tok(i + 1); p = self.tok(i - 1)
        if n.v in ('_', '^') and not n.sp and v not in SMALL and len(v) <= 5 or n.v == "'" and not n.sp and len(v) <= 2 and v.isupper():
            return False
        if re.fullmatch(r'[A-Z]x[A-Z]', v):
            return False
        if v in SMALL or len(v) > 4:
            return True
        if p.k == 'num' and not t.sp and v.lower() not in ('st', 'nd', 'rd', 'th'):
            return False
        if v in MATHID:
            return False
        if len(v) <= 4 and (self.sign(i - 1) or self.sign(i + 1)) and not (len(v) == 4 and v.islower()):
            return False
        return True

    def sign(self, i):
        t = self.tok(i); return t.k == 'arrow' or t.v in ('=', '+', '*', '/', '<', '>') or t.v == '-' and (t.sp != '' ) == (self.tok(i + 1).sp != '') and t.sp != ''

    def operand_near(self, i):
        n = self.tok(i + 1); return n.v in ('(', '[', '_', '^', '{', '|') or n.k == 'num' or n.k == 'id' and len(n.v) == 1

    def member(self, i):
        """"in" as the sign of membership: x in R, (a, b) in R, a in [7, inf)"""
        p, n = self.tok(i - 1), self.tok(i + 1)
        left = p.k == 'id' and len(p.v) == 1 and not self.article(i - 1) or p.v in (')', '}') and p.m >= 0 or p.k == 'num'
        right = n.k == 'id' and n.v in 'R N Z Q W A B S I X Y C D L P T'.split() and not (self.tok(i + 2).k == 'id' and self.tok(i + 2).sp and len(self.tok(i + 2).v) > 3 and self.sub == 'PHY') or n.v in ('[', '{') or n.v == '(' and self.mathgroup(i + 1) and self.sub == 'MAT'
        return bool(self.sub == 'MAT' and left and right)

    def article(self, i):
        t = self.tok(i); n = self.tok(i + 1); p = self.tok(i - 1)
        if t.v not in ('a', 'A', 'I'):
            return False
        if t.v == 'I':
            return False
        if n.k == 'id' and n.sp and len(n.v) > 1 and n.v not in VAR_AFTER and n.v not in FN and n.v not in GTEX and n.v not in ('vec', 'sqrt', 'dx', 'dy', 'dt', 'int'):
            return not (t.v == 'A' and p.k == 'id' and p.sp is not None and p.v.lower() in ('matrix', 'point', 'event', 'set', 'points', 'station', 'end', 'box', 'machine', 'student', 'if', 'and', 'of', 'to', 'coin', 'die', 'bag', 'plate', 'coil', 'loop', 'wire', 'x', 'person', 'school', 'section', 'item', 'type', 'medium', 'lens', 'food', 'team', 'place', 'town', 'city'))
        if n.k == 'num' and n.sp and t.v in 'aA' and not self.sign(i - 1):
            return True
        if n.k == 'id' and len(n.v) == 1 and n.sp and self.tok(i + 2).v == '-' and not self.tok(i + 2).sp:
            return True
        if n.v in ('+', '-', '(') and n.sp and self.tok(i + 2).k in ('id', 'num') and not self.tok(i + 2).sp and n.v != '(' and not p.k == 'ch':
            return True
        if n.v == "'" and n.sp:
            return True
        return False

    def label(self, i):
        """(a) (ii) (A) (1) as the label of a part or an option, not a factor"""
        j = self.tok(i).m
        if self.tok(i).v != '(' or j != i + 2:
            return False
        v = self.tok(i + 1).v; p = self.tok(i - 1)
        if not (len(v) == 1 and v.isalpha() or ROMAN.match(v) or v.isdigit() and len(v) == 1):
            return False
        if i and not self.tok(i).sp:
            return p.k == 'id' and len(p.v) > 2 and self.word(i - 1) or p.v == ')' and p.m >= 0 and self.label(p.m)
        if p.k in ('arrow',) or p.v in ('=', '+', '-', '*', '/', '.', '^', '_', '<', '>') and i and not (p.v == '.' and self.tok(i).sp and not p.sp):
            return False
        n = self.tok(j + 1)
        if v.isdigit() and self.tok(i).sp and i and (n.k == 'end' or n.v in (';', '(') and n.sp or n.v == ';'):
            return True
        if n.k == 'arrow' or n.v in ('=', '+', '*', '/', '^', '_', ',') and i and p.k in ('id', 'num'):
            return p.k != 'end' and len(p.v) > 1 and self.word(i - 1) and n.v in (',',)
        return i == 0 or p.k == 'end' or p.v in (')', ':', ';', '.', ',', '&', ']', '}') or p.k == 'id' and (self.word(i - 1) or len(p.v) > 1) or p.k == 'dots' or p.k == 'num'

    def mathgroup(self, i):
        """the bracket group opening at i holds maths only"""
        j = self.tok(i).m
        if j < 0 or j == i + 1:
            return False
        for k in range(i + 1, j):
            if self.tok(k).k == 'id' and self.word(k) and self.tok(k).v not in ('or', 'and', 'if', 'is', 'otherwise', 'for', 'where', 'when'):
                return False
            if self.tok(k).v in '"?₹$#@&' and self.tok(k).k == 'ch':
                return False
        return True

    # ---------------------------------------------------------------- one factor with its powers, indices and primes
    def atom(self, i):
        t = self.tok(i); v = t.v; k = i + 1; n = None; tall = False
        if t.k == 'num':
            m = re.fullmatch(r'(\d*\.?\d+)e([+-]?\d+)', v)
            if m:
                n = N(('' if m.group(1) == '1' else m.group(1) + ' \\times ') + '10^{%s}' % m.group(2).lstrip('+'), num=True)
                if m.group(1) == '1':
                    n.x = '10^{%s}' % m.group(2).lstrip('+')
            else:
                n = N(v, num=True)
        elif t.k == 'id':
            nx = self.tok(k)
            if v in ('vec', 'bar', 'hat', 'sqrt', 'cbrt') and nx.v == '(' and nx.m > 0:
                inner = self.tok(k + 1).v if nx.m == k + 2 and self.tok(k + 1).k == 'id' and self.tok(k + 1).v not in GTEX else self.maths(k + 1, nx.m)
                if inner is None:
                    return None
                one = re.fullmatch(r'(\\?[A-Za-z]+ ?)(_\{.*\})?', inner)
                if v in ('sqrt', 'cbrt'):
                    n = N('\\sqrt%s{%s}' % ('[3]' if v == 'cbrt' else '', inner), tall=True)
                elif v == 'hat':
                    n = N('\\hat{%s}' % inner)
                elif v == 'bar':
                    n = N('\\overline{%s}' % inner)
                elif one and (one.group(1).startswith('\\') or len(one.group(1)) == 1):
                    n = N('\\vec{%s}%s' % (one.group(1).strip(), one.group(2) or ''))
                else:
                    n = N('\\overrightarrow{%s}' % inner)
                k = nx.m + 1
            elif v in ('int', 'oint') or v == 'lim' or v == 'sum':
                n = N({'int': '\\int ', 'oint': '\\oint ', 'lim': '\\lim ', 'sum': '\\sum '}[v], k='i')
            elif v == 'inf':
                n = N('\\infty ')
            elif v == 'det' and nx.v == '[' and self.tok(k + 1).v == '[':
                return self.matrix(k, 'vmatrix', t.sp)
            elif v in FN:
                n = N(FN[v] + ' ', fn=True)
            elif v in GTEX:
                n = N(GTEX[v] + ' ')
                if nx.k == 'num' and not nx.sp and nx.v.isdigit() and len(nx.v) == 1 and self.sub == 'PHY':
                    n = N('%s_{%s}' % (GTEX[v], nx.v)); k += 1
            elif re.fullmatch(r'(d|Delta|delta)?(%s)' % GR, v) and re.match(r'd(%s)$' % GR, v):
                n = N('d' + GTEX[v[1:]] + ' ', dif=True)
            elif re.fullmatch(r'(Delta|delta)[A-Za-z]', v):
                n = N(GTEX[v[:-1]] + ' ' + v[-1])
            elif len(v) == 1 or re.fullmatch(r'd[A-Za-z]', v):
                n = N(v, dif=bool(re.fullmatch(r'd[A-Za-z]?', v)))
            elif v in ('or', 'and', 'if', 'is', 'otherwise', 'for', 'where', 'when', 'in'):
                n = N('\\in ' if v == 'in' and self.member(i) else '\\text{ %s }' % v, k='r')
            elif re.fullmatch(r'[A-Z]{3,}|KE|PE|TE|emf|EMF', v) and self.sub == 'PHY' and not self.pts(v):
                n = N('\\text{%s}' % v)
            elif re.fullmatch(r'[A-Z]x[A-Z]', v):
                n = N(v[0] + '\\times ' + v[2])
            else:
                n = N(v)
        elif v in OPEN and t.k == 'ch':
            j = t.m
            if j < 0:
                return None
            if v == '[' and self.tok(i + 1).v == '[':
                return self.matrix(i, 'bmatrix', t.sp)
            if v == '{' and any(self.tok(q).v == ';' and self.depth(i, q) == 0 for q in range(i + 1, j)):
                x = self.cases(i, j)
                if x is None:
                    return None
                n = N(x, tall=True); k = j + 1
            else:
                pr = self.tok(i - 1).v == 'P' and self.sub == 'MAT' and v == '('
                inner = self.maths(i + 1, j, flat=pr)
                if inner is None:
                    return None
                a, b = v, self.tok(j).v; big = bool(re.search(r'\\dfrac|\\frac|\\sqrt|begin\{|\\int|\\sum|\\overline', inner))
                a, b = ('\\' + a if a == '{' else a), ('\\' + b if b == '}' else b)
                n = N(('\\left%s %s \\right%s' if big else '%s%s%s') % (a, inner, b), grp=inner if (v, b) in (('(', ')'),) else None, tall=big); k = j + 1
        elif v == '<' and self.angle(i):
            j = self.angle(i); inner = self.maths(i + 1, j); n = N('\\langle %s \\rangle ' % inner); k = j + 1
        elif v == '|':
            return None
        elif v in '½¼¾' and t.k == 'ch':
            n = N({'½': '\\tfrac{1}{2}', '¼': '\\tfrac{1}{4}', '¾': '\\tfrac{3}{4}'}[v], num=True)
        elif v == '∅':
            n = N('\\varnothing ')
        elif v == '°':
            n = N('^{\\circ}')
        else:
            return None
        n.sp = t.sp; k = self.scripts(n, k, t)
        return n, k

    def pts(self, v):
        return False

    def depth(self, i, q):
        d = 0
        for a in range(i + 1, q):
            if self.tok(a).k == 'ch' and self.tok(a).v in OPEN and self.tok(a).m > 0:
                d += 1
            elif self.tok(a).k == 'ch' and self.tok(a).v in CLOSE and self.tok(a).m >= 0:
                d -= 1
        return d

    def scripts(self, n, k, t):
        """'  _x  ^y  hats, attached without a space"""
        while True:
            a = self.tok(k)
            if a.sp or a.k == 'end':
                return k
            if a.v == "'" and (t.k == 'id' and (len(t.v) <= 3) or t.v in OPEN) and not (self.tok(k + 1).k == 'id' and not self.tok(k + 1).sp):
                n.x = n.x.rstrip() + "'"; k += 1; n.grp = None; continue
            if a.v == '°':
                n.x += '^{\\circ}'; k += 1; n.grp = None; continue
            if a.v == '^':
                b = self.tok(k + 1); c = self.tok(k + 2)
                hat = t.k == 'id' and len(t.v) <= 2 and (b.sp or b.k == 'end' or b.v in (')', ']', '}', ',', '.', ';', ':', '_', '|', '=', '*', '/', '^', '?', '&') or b.v in ('+', '-') and t.v[-1] in 'ijk' and c.k != 'num')
                if hat:
                    n.x = n.x[:-1] + ('\\hat{%s}' % n.x[-1] if t.v in GTEX or len(t.v) else n.x[-1]) if t.v not in GTEX else '\\hat{%s}' % n.x.strip()
                    k += 1; n.grp = None; continue
                x, k2 = self.script(k + 1, True)
                if x is None:
                    return k
                n.x = n.x.rstrip() + '^{%s}' % x if '^{' not in n.x or n.grp is not None or n.tall else '{%s}^{%s}' % (n.x, x); k = k2; n.grp = None; n.num = n.num and x.lstrip('-').isdigit(); continue
            if a.v == '_':
                x, k2 = self.script(k + 1, False)
                if x is None:
                    return k
                n.x = n.x.rstrip() + '_{%s}' % x; k = k2; n.grp = None; n.num = False; continue
            return k

    def script(self, i, up):
        t = self.tok(i)
        if t.sp or t.k == 'end':
            return None, i
        if t.v == '(' and t.m > 0:
            x = self.maths(i + 1, t.m)
            if x is None:
                x = '\\text{%s}' % self.s[t.pos + 1:self.tok(t.m).pos].replace('_', '\\_').replace('^', '\\^{}')
            return x.replace('\\dfrac', '\\frac'), t.m + 1
        if up and t.v in ('+', '-', '*') and not self.tok(i + 1).sp and self.tok(i + 1).k in ('num', 'id'):
            x, k = self.script(i + 1, up); return (t.v + x if x else None), k
        if up and t.v in ('*', '+', '-'):
            return t.v, i + 1
        if t.k == 'num':
            if not up and t.v == '1' and self.tok(i + 1).v == '/' and self.tok(i + 2).v == '2' and self.sub != 'MAT':
                return '1/2', i + 3
            m = re.fullmatch(r'(\d*\.?\d+)e([+-]?\d+)', t.v)
            return (('%s \\times 10^{%s}' % (m.group(1), m.group(2))) if m else t.v), i + 1
        if t.k == 'id':
            v = t.v
            if v in ('sqrt', 'vec') and self.tok(i + 1).v == '(':
                r = self.atom(i); return (r[0].x, r[1]) if r else (None, i)
            if up and v in ('th', 'nd', 'rd', 'st'):
                return '\\text{%s}' % v, i + 1
            if v in GTEX:
                x = GTEX[v] + ' '; k = i + 1; q = self.tok(k)
                if q.v == '_' and not q.sp:
                    y, k = self.script(k + 1, False); x = x.strip() + '_{%s}' % y
                return x, k
            if v == 'inf':
                return '\\infty ', i + 1
            if up and len(v) > 1 and self.sub == 'MAT':       # e^xy never occurs; 2^x sin x does with a space
                return v, i + 1
            if len(v) > 1 and not up:
                w = v if self.sub == 'MAT' or v in ('ij', 'jk', 'ki', 'mn') or v.isupper() and len(v) <= 3 else '\\text{%s}' % v
            else:
                w = v
            k = i + 1; q = self.tok(k)
            if q.k == 'num' and not q.sp:
                w += q.v; k += 1
            return w, k
        return None, i

    def angle(self, i):
        """<1, 2, 3> as direction ratios"""
        c = 0
        for j in range(i + 1, min(i + 26, len(self.t))):
            t = self.tok(j)
            if t.v == '>':
                return j if c and c < 3 and not self.tok(j - 1).k == 'arrow' and self.maths(i + 1, j) is not None else 0
            if t.v == ',':
                c += 1
            elif t.k == 'arrow' or t.v in ('<', '=', ';') or t.k == 'id' and self.word(j):
                return 0
        return 0

    def matrix(self, i, env, sp):
        j = self.tok(i).m; rows, k = [], i + 1
        if j < 0:
            return None
        while k < j:
            t = self.tok(k)
            if t.v == '[' and t.m > 0:
                cells, a = [], k + 1
                for q in range(k + 1, t.m + 1):
                    if q == t.m or self.tok(q).v == ',' and self.depth(k, q) == 0:
                        x = self.maths(a, q)
                        if x is None:
                            return None
                        cells.append(x.replace('\\dfrac', '\\tfrac')); a = q + 1
                rows.append(' & '.join(cells)); k = t.m + 1
            elif t.v == ',':
                k += 1
            else:
                return None
        n = N('\\begin{%s} %s \\end{%s}' % (env, ' \\\\ '.join(rows), env), tall=True, sp=sp); t = self.tok(i)
        return n, self.scripts(n, j + 1, t)

    def cases(self, i, j):
        rows, a = [], i + 1
        for q in range(i + 1, j + 1):
            if q == j or self.tok(q).v == ';' and self.depth(i, q) == 0:
                com = [c for c in range(a, q) if self.tok(c).v == ',' and self.depth(a - 1, c) == 0]
                if not com:
                    x = self.maths(a, q)
                    if x is None:
                        return None
                    rows.append(x)
                else:
                    c = com[-1]; x, y = self.maths(a, c), self.maths(c + 1, q)
                    if x is None or y is None:
                        return None
                    rows.append(x + ', & ' + y)
                a = q + 1
        return '\\begin{cases} %s \\end{cases}' % ' \\\\[2pt] '.join(rows)

    # ---------------------------------------------------------------- operators
    def times(self, i, prev):
        """token i ("x" or "X") is a times or cross sign"""
        t, n = self.tok(i), self.tok(i + 1)
        if t.v not in ('x', 'X') or prev is None or prev.k != 'f' or prev.fn:
            return False
        if not t.sp and not n.sp:                                 # 2x2
            return prev.num and n.k == 'num' and t.v == 'x'
        if not t.sp or not n.sp or n.k == 'end':
            return False
        if n.k == 'num':
            return prev.num or prev.k == 'f' and (self.sub != 'MAT' or prev.grp is not None or 'vec' in prev.x or 'hat' in prev.x or re.fullmatch(r'\\d?frac\{.*\}', prev.x) is not None or re.fullmatch('[mnpq]', prev.x) is not None)
        if n.k == 'id' and self.word(i + 1) or n.k == 'arrow' or n.v in ('=', '+', '-', '/', '*', ')', ',', '.', ';', ':', ']', '^', '_', '<', '>') and not (n.v == '-' and self.sub == 'PHY' and not self.tok(i + 2).sp):
            return False
        if self.sub == 'PHY':
            return True
        nx = n.v in ('vec',) or n.v in ('(', '[') or n.k == 'id' and len(n.v) == 1 and self.tok(i + 2).v == '^' and self.tok(i + 3).sp != '' or n.v == 'P' and self.tok(i + 2).v == '('
        return bool(nx and (prev.grp is not None or 'vec' in prev.x or 'hat' in prev.x or prev.tall or prev.num or prev.x.endswith(')')) or (re.fullmatch('[mnpqrk]', prev.x) and re.fullmatch('[mnpqrk]', n.v) or re.fullmatch('[A-Z]', prev.x) and re.fullmatch('[A-Z]', n.v)) and not self.sign(i + 2))

    def step(self, i, prev, inside, hi):
        """one node at i for a maths run, or None: the run ends here"""
        t = self.tok(i); v = t.v
        if t.k == 'end' or i >= hi:
            return None
        if self.times(i, prev):
            return N('\\times ', k='o', sp=t.sp), i + 1
        if t.k == 'arrow' or t.k == 'ch' and v in REL:
            if v == '<' and self.angle(i):
                return self.atom(i)
            return N(REL.get(v) or OPS[v], k='r' if v in REL else 'o', sp=t.sp), i + 1
        if t.k == 'dots':
            return N('\\ldots ', sp=t.sp), i + 1
        if t.k == 'ch' and v in OPS:
            return N(OPS[v], k='o', sp=t.sp), i + 1
        if v == '*' and t.k == 'ch':
            a, b = prev is not None and prev.num, self.tok(i + 1).k == 'num'
            return N('\\times{}' if a and b else '\\,', k='*', sp=t.sp), i + 1
        if v == '/' and t.k == 'ch':
            return N('/', k='s', sp=t.sp), i + 1
        if v == '.' and prev is not None and prev.k == 'f' and not prev.num:
            n = self.tok(i + 1)
            if (bool(t.sp) == bool(n.sp)) and (n.v in ('(', 'vec', '[') or n.k == 'id' and not self.word(i + 1) or n.k == 'num' and t.sp):
                return N('\\cdot ', k='o', sp=t.sp), i + 1
            return None
        if v == '.' and prev is not None and prev.num and t.sp and self.tok(i + 1).sp and (self.tok(i + 1).k in ('num',) or self.tok(i + 1).v in ('(', 'vec') or self.tok(i + 1).k == 'id' and not self.word(i + 1)):
            return N('\\cdot ', k='o', sp=t.sp), i + 1
        if inside and t.k == 'id' and prev is not None and prev.num and v in self.units and not (len(v) == 1 and not t.sp and v not in 'VAJNCTWFHK'):
            u = self.unittex(i)
            if u:
                return N(('\\,' if t.sp else '') + u[0], sp='', num=True), u[1]
        if v == 'deg' and prev is not None and prev.num and inside:
            return N('^{\\circ}', sp=''), i + 1
        if v == '%' and prev is not None and prev.num:
            return N('\\%', sp=t.sp), i + 1
        if v == '|':
            return self.bar(i, prev, hi)
        if v == '!' and prev is not None and not t.sp:
            return N('!', sp=''), i + 1
        if inside and t.k == 'ch' and v in ',;:':
            return N(v + ('\\; ' if v != ':' else '\\,'), k='p', sp=t.sp), i + 1
        if v in ('U', 'n') and prev is not None and prev.k == 'f' and t.sp and self.tok(i + 1).sp and self.tok(i + 1).k == 'id' and inside and self.sub == 'MAT' and len(self.tok(i + 1).v) == 1 and self.tok(i + 1).v.isupper():
            return N('\\cup ' if v == 'U' else '\\cap ', k='o', sp=t.sp), i + 1
        if v == 'mod' and inside:
            return N('\\bmod ', k='o', sp=t.sp), i + 1
        if t.k == 'id' and self.word(i) and not (inside and v in ('or', 'and', 'if', 'is', 'otherwise', 'for', 'where', 'when')):
            return None
        if v in OPEN and t.k == 'ch' and not inside and self.label(i):
            return None
        return self.atom(i)

    def bar(self, i, prev, hi):
        t = self.tok(i); n = self.tok(i + 1)
        if n.v in ('_', '^') and not n.sp:                       # ... |_0^4
            nd = N('\\Big|', sp=t.sp); k = self.scripts(nd, i + 1, T('ch', '|', '', 0)); return nd, k
        d = 0
        for j in range(i + 1, hi):                               # |...| as an absolute value, a modulus or a determinant
            u = self.tok(j)
            if u.k == 'ch' and u.v in OPEN and u.m > 0:
                d += 1
            elif u.k == 'ch' and u.v in CLOSE and u.m >= 0:
                d -= 1
                if d < 0:
                    break
            elif u.v == '|' and d == 0 and j > i + 1:
                x = self.maths(i + 1, j)
                if x is None or prev is not None and prev.k == 'f' and t.sp and n.sp:
                    break
                big = bool(re.search(r'\\dfrac|\\sqrt|begin\{', x)); nd = N(('\\left| %s \\right|' if big else '|%s|') % x, sp=t.sp, tall=big)
                return nd, self.scripts(nd, j + 1, T('ch', '(', '', 0))
        if prev is not None and prev.k == 'f' and n.k in ('id', 'num'):
            return N('\\mid ', k='r', sp=t.sp), i + 1
        return None

    def nodes(self, i, hi, inside):
        out, k = [], i
        while k < hi:
            r = self.step(k, out[-1] if out else None, inside, hi)
            if r is None:
                break
            out.append(r[0]); k = r[1]
        return out, k

    def tex(self, ns):
        """nodes to TeX, stacking the fractions that can't be misread"""
        ns = list(ns); p = 0
        while p < len(ns):
            if ns[p].k != 's':
                p += 1; continue
            R = [p + 1] if p + 1 < len(ns) and ns[p + 1].k == 'f' else []
            if not R or p == 0 or ns[p - 1].k != 'f' or R and p + 2 < len(ns) and ns[p + 2].k == 's':
                ns[p].k = 'o'; p += 1; continue
            while R[-1] + 1 < len(ns) and ns[R[-1] + 1].k == 'f' and not ns[R[-1] + 1].sp and not ns[R[-1] + 1].x.startswith(('!', '\\Big')):
                R.append(R[-1] + 1)
            if ns[R[0]].fn and len(R) == 1 and R[-1] + 1 < len(ns) and ns[R[-1] + 1].k == 'f':
                R.append(R[-1] + 1)
            dif = ns[R[0]].dif; a = p - 1
            while a > 0 and (ns[a - 1].k == 'f' and not (ns[a].sp and dif) or ns[a - 1].k == '*' and a > 1 and ns[a - 2].k == 'f' and not dif or ns[a - 1].x == '\\times ' and a > 1 and ns[a - 2].k == 'f' and not dif and ns[a].num and ns[a - 2].num):
                if ns[a - 1].k == 'f' and ns[a].x.startswith('\\Big'):
                    break
                a -= 1
            L = ns[a:p]; Rn = [ns[q] for q in R]
            loose = any(x.fn and not (y is not None and y.grp is not None) for x, y in zip(L, L[1:] + [None]))
            bad = loose or (len(L) == 1 and L[0].num and len(Rn) > 1 and Rn[0].num) or (Rn[0].fn and len(Rn) == 1) or (len(Rn) > 1 and Rn[0].num and Rn[1].num)
            if bad:
                ns[p].k = 'o'; p += 1; continue
            f = lambda q: q[0].grp if len(q) == 1 and q[0].grp is not None else self.join(q)
            ns[a:R[-1] + 1] = [N('\\dfrac{%s}{%s}' % (f(L), f(Rn)), sp=ns[a].sp, tall=True)]; p = a + 1
        return self.join(ns)

    @staticmethod
    def join(ns):
        out = ''
        for i, n in enumerate(ns):
            x = n.x
            if i and ns[i - 1].fn and n.k == 'f':
                pass
            elif n.fn and i and ns[i - 1].k == 'f' and not out.endswith((' ', '{', '(')):
                out += '\\,'
            elif n.dif and i and ns[i - 1].k == 'f' and n.sp and not ns[i - 1].dif:
                out += '\\,'
            elif i and n.k == 'f' and ns[i - 1].k == 'f' and n.sp and (n.num or x.startswith(('\\int', '\\sum')) or (len(n.x) > 1 and len(ns[i - 1].x) > 1)):
                out += '\\;' if n.num and ns[i - 1].num else '\\,'
            elif n.k == 'i' and i and ns[i - 1].k == 'f':
                out += '\\,'
            out += (' ' if out and out[-1].isalpha() and x[:1].isalpha() and re.search(r'\\[A-Za-z]+$', out) else '') + x
        return out

    def maths(self, i, j, flat=False):
        """tokens i..j-1 as TeX when they are maths only, else None"""
        if i >= j:
            return ''
        ns, k = self.nodes(i, j, True)
        if flat and k == j and all(n.x.strip()[:1].isupper() or n.k in 'ors' or n.grp is not None or n.x.startswith(('\\overline', '|', '\\left')) for n in ns):
            for n in ns:
                n.k = 'o' if n.k == 's' else n.k
        return self.tex(ns).strip() if k == j else None

    # ---------------------------------------------------------------- words and formulae together
    def units_at(self, i):
        """the unit expression at i: ([(name, exponent, joined by)], next token) or None"""
        def one(k):
            t = self.tok(k)
            if t.k != 'id' or t.v not in self.units or self.article(k):
                return None
            e, q = '', k + 1
            if self.tok(q).v == '^' and not self.tok(q).sp:
                q += 1; sg = ''
                if self.tok(q).v == '-' and not self.tok(q).sp:
                    sg = '-'; q += 1
                if self.tok(q).k != 'num' or self.tok(q).sp:
                    return None
                e = sg + self.tok(q).v; q += 1
            return t.v, e, q

        def ends(q):
            t = self.tok(q); return t.k in ('end', 'arrow', 'dots') or t.k == 'ch' and t.v in '.,;:)]}=+|?/<>' or t.k == 'id' and self.word(q)

        def more(k):
            """a further unit after a space: with an exponent, long, or followed by the end or by one more unit"""
            r = one(k)
            if r is None or not self.tok(k).sp:
                return None
            return r if r[1] or len(r[0]) > 1 or ends(r[2]) or more(r[2]) else None
        out, r, j = [], one(i), ''
        if r is None:
            return None
        while r:
            out.append((r[0], r[1], j)); k = r[2]; n = self.tok(k)
            if n.v == '/' and not n.sp and not self.tok(k + 1).sp and one(k + 1):
                j, r = '/', one(k + 1); continue
            if n.v == '.' and not n.sp and not self.tok(k + 1).sp and one(k + 1):
                j, r = '.', one(k + 1); continue
            j, r = ' ', (more(k) if self.sub != 'MAT' else None)
        return out, k

    def unit(self, i):
        """a unit expression after a number: (html, next token) or None"""
        t = self.tok(i)
        if t.v == 'deg':
            n = self.tok(i + 1); return ('°C', i + 2) if n.v == 'C' and n.sp else ('°', i + 1)
        r = self.units_at(i)
        return r and (''.join(j + self.uname(u) + (f"<sup>{e.replace('-', '−')}</sup>" if e else '') for u, e, j in r[0]), r[1])

    def unittex(self, i):
        r = self.units_at(i)
        if not r or not (self.tok(r[1]).k in ('end', 'arrow') or self.tok(r[1]).k == 'ch' and self.tok(r[1]).v in '.,;:)]}=+-*/|<>' or self.tok(r[1]).k == 'id' and self.word(r[1])):
            return None
        return ''.join({' ': '\\,', '.': '\\cdot '}.get(j, j) + '\\text{%s}' % self.uname(u) + ('^{%s}' % e if e else '') for u, e, j in r[0]), r[1]

    @staticmethod
    def uname(v):
        return UOUT.get(v, 'μ' + v[5:] if v.startswith('micro') else v)

    def run(self):
        out, i, L = [], 0, len(self.t)
        while i < L:
            t = self.tok(i); p = self.tok(i - 1)
            if t.k == 'id' and (p.k == 'num' or out and out[-1].endswith('</tex>') and re.search(r'(\d|\})</tex>$', out[-1]) and self.sub == 'PHY' and p.k in ('num',)) and (t.v in self.units or t.v == 'deg'):
                u = self.unit(i)
                if u and not (self.tok(u[1]).v in ('_', '^', "'") and not self.tok(u[1]).sp):
                    out.append((t.sp and u[0][0] != '°' and ' ' or '') + u[0]); i = u[1]; continue
            if t.k == 'id' and self.tok(i + 1).v == '^' and not self.tok(i + 1).sp and t.v in self.units and len(t.v) > 1 and (p.k != 'ch' or p.v == '('):
                u = self.unit(i)
                if u:
                    out.append(self.gap(t.sp) + u[0]); i = u[1]; continue
            if not (t.k == 'id' and self.word(i)) and not self.hyphen(i) and not self.cross(i) and not (t.v in OPEN and t.k == 'ch' and self.label(i)) and not (t.k == 'ch' and t.v in ',;:.?!%"&') and not (t.k == 'dots') and not (t.k in ('ch',) and t.v in '-/' and not self.starts(i)):
                ns, k = self.nodes(i, L, False)
                if ns and self.sub == 'PHY':                       # a unit behind a number inside the run ends it
                    ns, k = self.cutunit(i, L)
                while ns and (ns[-1].k in ('o', 's', '*') and ns[-1].x != '\\pm ' or ns[-1].k == 'i'):
                    ns, k = self.back(i, k)
                if ns:
                    if all(n.num and re.fullmatch(r'[\d.]+', n.x) or n.x == '\\%' for n in ns) and len(ns) <= 2:
                        out.append(self.gap(t.sp) + ''.join(n.x.replace('\\%', '%') for n in ns)); i = k; continue
                    x = self.tex(ns).strip()
                    out.append(self.gap(t.sp) + '<tex>' + _h.escape(x, quote=False) + '</tex>'); i = k; continue
            if t.v == '(' and t.k == 'ch' and self.label(i):
                out.append(self.gap(t.sp) + '(' + self.tok(i + 1).v + ')'); i += 3; continue
            m = self.hyphen(i)
            if m:
                out.append(self.gap(t.sp) + ''.join(self.tok(q).v for q in range(i, m))); i = m; continue
            out.append(self.gap(t.sp) + self.plain(t, i)); i += 1
        s = ''.join(out)                                          # a full stop or a bracket never slips to another line
        s = re.sub(r'</tex>([.,;:?!)\]"%]+)(?=\s|$)', lambda m: '\\text{%s}</tex>' % m.group(1).replace('%', '\\%'), s)
        return re.sub(r'(^|\s)([(\[]+)<tex>', lambda m: m.group(1) + '<tex>\\text{%s}' % m.group(2), s)

    def hyphen(self, i):
        """p-n, n-p-n, I-V, U-tube: letters joined by hyphens are words, not a difference"""
        t, k = self.tok(i), i
        if t.k != 'id' or not t.sp and i or self.sign(i - 1) and i:
            return 0
        while self.tok(k).k == 'id' and self.tok(k + 1).v == '-' and not self.tok(k + 1).sp and self.tok(k + 2).k == 'id' and not self.tok(k + 2).sp:
            k += 2
        e = self.tok(k + 1)
        if k == i or not e.sp and e.v in ('^', '_', '(', '/', '*', "'") or self.sign(k + 1):
            return 0
        if self.sub == 'MAT' and all(len(self.tok(q).v) == 1 for q in range(i, k + 1, 2)) and not (e.k == 'id' and self.word(k + 1)):
            return 0
        if len(self.tok(k).v) > 1 and len(t.v) == 1 and k == i + 2 and t.v in 'xyzXYZnpqkjm' and self.tok(k).v not in ('type', 'tube'):
            return 0                                              # the x-axis: a symbol, then a word
        return k + 1

    def starts(self, i):
        """a sign that opens a formula: -3x, not a dash or a hyphen"""
        t, n = self.tok(i), self.tok(i + 1)
        return t.v == '-' and not n.sp and (n.k in ('num', 'id') and not self.word(i + 1) or n.v == '(') and (t.sp != '' or i == 0 or self.tok(i - 1).v in ('(', '[', '{', '=', ','))

    def back(self, i, k):
        """the run without its last sign"""
        for q in range(k - 1, i, -1):
            ns, e = self.nodes(i, q, False)
            if e == q and ns and not (ns[-1].k in ('o', 's', '*') or ns[-1].k == 'i'):
                return ns, q
        return [], i

    def cutunit(self, i, L):
        """stop a run in front of a unit that follows a number: E = 5 V, 3e8 m/s"""
        out, k = [], i
        while k < L:
            t = self.tok(k); p = self.tok(k - 1)
            if k > i and t.k == 'id' and p.k == 'num' and (t.v in self.units or t.v == 'deg') and (t.sp or len(t.v) > 1 or t.v in 'VAJNCTWFHKm' and (self.tok(k + 1).v in ('', ',', '.', ';', ')') or self.word(k + 1))):
                u = self.unit(k)
                if u and not (self.tok(u[1]).v in ('_', "'", '(') and not self.tok(u[1]).sp):
                    if out and out[-1].num and k < L:
                        # keep going after the unit only when nothing but a relation follows; simpler: end the run
                        return out, k
            r = self.step(k, out[-1] if out else None, False, L)
            if r is None:
                break
            out.append(r[0]); k = r[1]
        return out, k

    @staticmethod
    def gap(sp):
        return ' ' if sp else ''

    def cross(self, i):
        t = self.tok(i); return t.v in ('x', 'X') and t.sp and self.tok(i + 1).sp and self.tok(i - 1).v.lower() in FACTORS and self.tok(i + 1).k == 'id'

    def plain(self, t, i=-1):
        if i > 0 and self.cross(i):
            return '×'
        if t.k == 'arrow':
            return {'->': '→', '=>': '⇒', '<=': '≤', '>=': '≥', '!=': '≠', '+/-': '±', '+-': '±'}.get(t.v, _h.escape(t.v, quote=False))
        if t.v in UOUT and t.v in ('ohm', 'Angstrom', 'kohm', 'Mohm') or t.k == 'id' and re.fullmatch('micro[A-Z]', t.v):
            return self.uname(t.v)
        if t.k == 'id' and t.v == 'deg':
            return '°'
        return _h.escape(t.v, quote=False)


def html(text, sub='MAT'):
    return Conv(text or '', sub).run().strip()


# -------------------------------------------------------------------------------------------- nothing lost
_G = {'Ω': 'ohm', 'Å': 'angstrom', '°': 'deg', 'μ': 'micro', '→': '->', '⇒': '=>', '≤': '<=', '≥': '>=', '≠': '!=', '±': '+/-', '−': '-'}


def bag(s, vault):
    """letters, digits and signs as a sorted list; what the two notations write differently is mapped to one form"""
    if vault:
        s = re.sub(r'(?<![\d.])1e([+-]?\d+)', r'10^\1', s); s = re.sub(r'(\d)e\+?(-?\d+)', r'\1x10^\2', s); s = re.sub(r'(?<![A-Za-z])(vec|sqrt|cbrt|bar|hat)(?=\()', lambda m: {'vec': '⃗', 'sqrt': '√', 'cbrt': '3√', 'bar': '¯', 'hat': '^'}[m.group(1)], s)
        s = s.replace('det[[', '⊞').replace('[[', '⊞').replace('microm', 'micrometre'); s = re.sub(r'\bAng\b', 'angstrom', s); s = re.sub(r'(?<=\d)( ?)u([AFms])\b', r'\1micro\2', s)
        s = s.replace('+-', '+/-').replace('½', '12').replace('¼', '14').replace('¾', '34').replace('…', '...').replace('==', '≡').replace('=/=', '!=').replace('micrometre', 'microm')
        s = re.sub(r'\beps(?=\b|\d|_)', 'epsilon', s)
    else:
        s = re.sub(r'<sup>(.*?)</sup>', r'^\1', s); s = _h.unescape(re.sub(r'</?tex>', '', s)).replace('×', 'x')
        s = re.sub(r'\\begin\{[bv]matrix\}', '⊞', s); s = re.sub(r'\\begin\{cases\}|\\end\{\w+\}|\[2pt\]|\\\\', ' ', s); s = s.replace('\\sqrt[3]', '3√').replace('\\sqrt', '√').replace('\\overrightarrow', '⃗').replace('\\vec', '⃗').replace('\\hat', '^').replace('\\overline', '¯')
        s = s.replace('\\times{}', ' '); s = re.sub(r'\\text\{([^{}]*)\}', r'\1', s)
        for a, b in (('\\Leftrightarrow', '<=>'), ('\\Rightarrow', '=>'), ('\\to ', '->'), ('\\neq', '!='), ('\\le ', '<='), ('\\ge ', '>='), ('\\approx', '~='), ('\\equiv', '≡'), ('\\pm', '+/-'), ('\\times', 'x'), ('\\cdot', '.'), ('\\div', '÷'), ('\\ldots', '...'), ('\\infty', 'inf'), ('\\in ', 'in'), ('\\cup', 'U'), ('\\cap', 'n'), ('\\bmod', 'mod'),
                     ('\\langle', '<'), ('\\rangle', '>'), ('\\mid', '|'), ('\\Big|', '|'), ('\\varnothing', '∅'), ('\\circ', '°'), ('\\int', 'int'), ('\\oint', 'oint'), ('\\lim', 'lim'), ('\\sum', 'sum'), ('\\varepsilon', 'epsilon')):
            s = s.replace(a, b)
        s = re.sub(r'\\(?:left|right|dfrac|tfrac|frac|text|operatorname)|\\[,;! ]', ' ', s); s = re.sub(r'\\([A-Za-z]+)', r'\1', s).replace('\\%', '%')
        for a, b in _G.items():
            s = s.replace(a, b)
    s = s.lower().replace('angstrom', 'å').replace('→', '->')
    s = re.sub(r'[\s{}()\[\]\\&,;^_*./°]|deg|ohm', '', s.replace('Ω', '')); return s


def check(text, sub='MAT'):
    import collections
    a = collections.Counter(bag(text, True).replace('⊞', '')); b = collections.Counter(bag(html(text, sub), False).replace('⊞', ''))
    return [(c, n) for c, n in sorted((a - b).items())] + [(c, -n) for c, n in sorted((b - a).items())]


if __name__ == '__main__':
    for line in sys.argv[2:]:
        print(html(line, sys.argv[1])); print('   ', check(line, sys.argv[1]))
