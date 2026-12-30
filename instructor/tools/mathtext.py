#!/usr/bin/env python3
"""mathtext.py - the vaults' linear notation as typeset HTML, for Maths and Physics (chemtext.py does Chemistry).

    html(text, sub='MAT') -> HTML; formulae are <tex>…</tex> runs for sheet.py (KaTeX), words stay words
    check(text, sub)      -> [] when every letter, digit and sign of the vault's text is in the output, else what differs

Nothing is reworded. A fraction a/b is stacked only when it can't be misread; "sin A/2" or "1/2mv^2" keep their slash, as the
vault has them. Brackets that only group a numerator, a denominator, an exponent, an index or a root go; no other sign does.
Notation read: vec() sqrt() bar() A-bar hat() i^ int_a^b lim_() lim(x->0) sum_() [[a, b], [c, d]] [3 -3 -3] det[[…]] {a, x < 0; b, x >= 0}
]_a^b |_a^b x^2 x^(n+1) (AB)^-1 a_ij f'(x) A'B' dy/dx 3.0e-3 1e7 eps0 mu0 => <= >= != -> +/- in inf U n subset <1, 2, 3> deg ohm microF
Angstrom, 235/92 U (mass number over atomic number), Greek names, units after a value, " x " as a times or cross sign and x as a letter.

How a one-line fraction is read (tex()):  the numerator is the whole product in front of the slash, back to the next sign; a factor that is
a fraction itself stays in front of it, "x 1/R" keeps 1 over R, and a sign stays outside. Behind the slash stands the one next factor (with what is
glued to it); dx, dt … never take a bracket along: d/dt(…). A unit after the value is written in the line (20 m/s) and is never stacked."""
import html as _h, re, sys

GREEK = 'alpha beta gamma Gamma delta Delta epsilon eps zeta eta theta Theta kappa lambda Lambda mu nu xi Xi pi Pi rho sigma Sigma tau phi Phi chi psi Psi omega Omega'.split()
FNUP = 'Sin Cos Tan Sec Cot Cosec Log'.split()
GTEX = {g: '\\' + g for g in GREEK}; GTEX.update(eps='\\varepsilon', epsilon='\\varepsilon')
GR = '|'.join(sorted(GREEK, key=len, reverse=True))
FN = {f: '\\' + f for f in 'sin cos tan sec cot sinh cosh tanh log ln exp max min det'.split()}
FN.update(cosec='\\operatorname{cosec}', cosech='\\operatorname{cosech}', adj='\\operatorname{adj}', Adj='\\operatorname{Adj}', tr='\\operatorname{tr}', Max='\\operatorname{Max}', Min='\\operatorname{Min}', sgn='\\operatorname{sgn}', **{f: '\\operatorname{%s}' % f for f in FNUP})
SMALL = set("""is in of to at by on or if as an be it we so no do up us he me my go am and the are for has its can one two any all not per let now but was may use had out who how why get
put set say odd six ten sum key end via due yes did own few old new big top low see non net gas ray air arc sun man men boy car van bag box cup day job law net oil ore pen row run sea sky tax toy war way web win air
his her she him you our your off too age ago aid ask bad bar bed bit cut dog ear eat egg eye far fat fit fly fun gap guy hat hit hot ice ill ink key kid lab lay led leg let lie lip lot mix mud die inc dec nor nut pay pie pin pit pot raw red rid rod saw sit son tea tie tip try use wet sic ie eg vs etc nth ith""".split())
MATHID = set('dx dy dz dt du dv dw dr dh dl dA dV dS dP dC dR dU dB dI dQ dW dE dq ds dm di db dp dN dn xy yz zx xyz ax ay az bx by bz cx cy cz kx ky px py qx ry mx nx ny mn ab bc ca abc pq qr rs kA kI aI bI hc kq mv nh ne qB qE qV eV0 eB IB nI LC RC LR nl kt mt vt at xe ye ij jk ik ki kj ji'.split()) - {'at', 'by'}
UNITS = set("""m cm mm km nm pm fm um s ms ns us min h g kg mg K J kJ mJ eV keV MeV GeV meV V mV kV MV A mA uA W mW kW MW N C mC nC pC F pF nF uF H mH T mT G Hz kHz MHz GHz Pa atm rad Wb ohm mho S D u L ml lux
sec hr amu dioptre diopter volt watt tesla weber henry farad coulomb newton joule kelvin ampere hertz Angstrom Ang microF microC microA microV microm microT microH microJ microW microS micros degC kohm Mohm units""".split())
MAT_UNITS = set('m cm mm km s kg g h min units unit'.split())
UOUT = {'ohm': 'Ω', 'kohm': 'kΩ', 'Mohm': 'MΩ', 'Angstrom': 'Å', 'Ang': 'Å', 'um': 'μm', 'uA': 'μA', 'uF': 'μF', 'us': 'μs', 'degC': '°C'}
FACTORS = set('area length breadth depth height width base speed velocity time distance force displacement rate cost price mass charge voltage current power resistance density volume pressure perimeter work torque field slope intercept number energy defect momentum path total frequency wavelength period acceleration weight magnification'.split())
COUNTED = set('sec rad rev turn turns mol mole atom atoms nucleon nucleons person day year month minute minutes second seconds hour hours litre l metre meter kelvin newton coulomb unit units deg'.split())   # units only beside a slash: 40 rev/s
PRODUCT = set('A m^2|N m^2|T m^2|kg m^2|N m|J s|eV s|A m|ohm m|ohm cm|C m|T m|V m|V s|A s|A h|kW h|W h|W s|kg m|N s|eV nm|keV nm|MeV fm|J m|Wb m'.split('|'))   # units multiplied without a power below zero
CAPWORDS = set('It If As No In Is On At Of To We So By An Or Up Do He Be My'.split())   # a sentence's first word, never a product of two letters
ELEMENTS = {e: z for z, e in enumerate('n H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca Sc Ti V Cr Mn Fe Co Ni Cu Zn Ga Ge As Se Br Kr Rb Sr Y Zr Nb Mo Tc Ru Rh Pd Ag Cd In Sn Sb Te I Xe Cs Ba La Ce Pr Nd Pm Sm Eu Gd Tb Dy Ho Er Tm Yb Lu Hf Ta W Re Os Ir Pt Au Hg Tl Pb Bi Po At Rn Fr Ra Ac Th Pa U Np Pu Am Cm'.split())}
LEX = re.compile(r"""(?P<sp>\s*)(?:(?P<ve>[+-]ve(?![A-Za-z]))|(?P<num>\d+(?:\.\d+)?(?:e[+-]?\d+)?|\.\d+)|(?P<arrow>=>|<=>|->|=/=|!=|<=|>=|\+/-|\+-|~=|==)|(?P<dots>\.\.\.+|…)|(?P<abbr>(?:[A-Za-z]\.){2,}(?:[A-Za-z](?![A-Za-z]))?|[BKP]\.E(?![A-Za-z]))|(?P<poss>[A-Za-z]{2,}'(?:s|t|re|ll|ve)(?![A-Za-z]))|(?P<id>[A-Za-z]+)|(?P<ch>.))""", re.S)
GLUED = set('Vm Nm Am NC Js JC Tm Wm nWm Cm AmN kWh'.split())       # units a board prints without a space: 5 x 10^4 Nm^2 C^-1
UPRIGHT = set('LHD RHD LHS RHS LHL RHL WQI AQI'.split())           # words of capitals in Maths; ABC stays a triangle
METAL = set('He Li Na Ni Mo Cu Ge Si Fe Cs Pb Au Kr Xe Zr Sr'.split())
REL = {'=': '=', '<': '<', '>': '>', '=>': '\\Rightarrow ', '<=>': '\\Leftrightarrow ', '->': '\\to ', '!=': '\\neq ', '=/=': '\\neq ', '<=': '\\le ', '>=': '\\ge ', '~=': '\\approx ', '==': '\\equiv ', '≡': '\\equiv '}
OPS = {'+': '+', '-': '-', '+/-': '\\pm ', '+-': '\\pm ', '±': '\\pm ', '×': '\\times ', '·': '\\cdot ', '÷': '\\div '}
OPEN, CLOSE = '([{', ')]}'
VAR_AFTER = set('is are and or for if such so then when where with from to be will can has have as in on by at increases decreases'.split())
ROMAN = re.compile(r'^(?:i{1,3}|iv|v|vi{1,3}|ix|x|I{1,3}|IV|V|VI{1,3}|IX|X)$')


# what the vault writes in words where the board prints a sign; read the same way by html() and by check()
_M = r"(?=\(|\[|\d|d?(?:vec|bar)\(|(?!(?:an?|in|is|of|at|to|on|it|or|as|by|we|be) )(?:d|del|delta |Delta )?[A-Za-z]{1,2}(?:_\w+|\^\d|\')?(?:[] *.(=;,]|$)|[A-Za-z]_)"          # something that can be integrated comes next
_S = r"(?:(?<=^)|(?<=[(\[,:;=] )|(?<=[(\[])|(?<= and )|(?<= of )|(?<= is )|(?<= to )|(?<= or )|(?<= are )|(?<= by )|(?<= from )|(?<=charge )|(?<=charges )|(?<= C\) )|(?<= B\) )|(?<= D\) )|(?<=^A\) )|(?<=\) = ))"
NORM = [(sub, re.compile(a, re.M), b) for sub, a, b in (
    ('MAT', r"(?<=[)\]|]) x (?=adj\b)|(?<=\)) x (?=\d)|(?<=\))(?<!\([a-zA-Z]\))(?<!\([ivx]{2}\))(?<!\([ivx]{3}\)) x (?=d ?(?:theta|phi|alpha|[turha])/d|d[vwxyzV]/dt)", ' × '),        # (1/|A|) x adj A, (…) x 1/2, (…) x d theta/dx: the sign, not the letter
    ('MAT', r"(?<=\()((?:sqrt\(\w+\)|\d+) × \d+)/(\d+)(?=\))", r"(\1)/\2"),                        # (sqrt(3) x 10/2): the product stands over the 2
    ('MAT', r"(?<=\))(?<!\([a-zA-Z]\))(?<!\([ivx]{2}\))(?<!\([ivx]{3}\)) x (?=(?:sin|cos|tan|sec|cosec|cot)(?:\^\S+)?(?: \([^()]*\)| \w+) (?:x|×) \d)", ' × '),
    ('MAT', r"(?<![A-Za-z])d(\^\d)?([a-z]?)/d (theta|phi|alpha|beta)\b", r"d\1\2/d\3"), ('MAT', r"(?<![A-Za-z])d (theta|phi|alpha|beta)/d(?=[a-z]\b)", r"d\1/d"),
    ('MAT', r"(?<![A-Za-z])xi\^(?= ?[+\-,;)]| ?$)", 'x i^'),                                   # "xi^ + yj^ + zk^": x along i, never a Greek xi
    ('MAT', r"(?<![\w.)])(P\([^()]*\)\.P\([^()]*\))(?=/\()", r"(\1)"),                          # P(A).P(E|A)/(…): the whole product stands on the line
    ('', r"\s*(?:-{2,}|_{3,})\s*(?=\((?:\d{1,2}|[ivx]{1,4}|[a-dA-D])\)(?:\W|$))", ' …'),                  # the dashes that lead to an equation's number
    ('', r"(?<=[A-Za-z]) ?-{3,} ?(?=[A-Za-z])", ' - '),
    ('', _S + r"- (?=\d)", '-'),                                                               # charges of 8 uC and - 4 uC
    ('PHY', _S + r"- (?=(?:\d*[qQVeE]|sigma|lambda|2q|2Q)\b)", '-'),
    ('PHY', r"(?<=[\w)\]^]) ~ (?=[\w(\[-])(?!1e|10\^)", ' ~= '),                                # "~" between two values is the board's "approximately equal";
    ('PHY', r"(?<=\()~ ?(?=\d)(?!1e|10\^)", '~= '),                                             # "~ 10^-7" stays: of the order of
    ('PHY', r" proportional to (?=\d|\(|[A-Z]\b|[a-z]_|[A-Z]_|sqrt|eps|[a-z]\^)(?<=(?:[^A-Za-z][A-Z]| [a-z]|_[a-zA-Z0-9]) proportional to )", ' propto '),    # C proportional to 1/d: the board's sign
    ('', r"\(([A-Za-z])-([A-Za-z])\)(?= (?:curve|graph|plot|characteristics?|diagram)\b)", r"(\1–\2)"),       # the (I-t) curve: a dash, not a difference
    ('PHY', r"(?<=\d)(T|N|A|V|m)(?= ?[ijk]\^)", r" \1"),                               # 4e-2T j^
    ('PHY', r"(?<=\bP = )([-+]?\d+(?:\.\d+)?)D(?=\s*(?:[;,.)]|$))", r"\1 D"),        # P = -5D: dioptre
    ('PHY', r"^(?=.*=)(.*[\w)\]])(?<! x)(?<!\band)(?<!\bor)(?<!\bin)(?<!\bby)(?<!\bof)(?<!\beq)(?<!\bto)(?<!\bwith)(?<!\bfrom)(?<!\bpart)(?<!\bcase)(?<!\bfor)(?<!\bas)(?<!\bat)(?<!\bon)(?<!\busing) \((i{1,3}|iv|v|vi|[1-9])\)$", r"\1 …(\2)"),              # the number of an equation at the end of a line
    ('MAT', r"^(?=.*=)(.*[\w)\]])(?<! x)(?<!\band)(?<!\bor)(?<!\bin)(?<!\bby)(?<!\bof)(?<!\beq)(?<!\bto)(?<!\bwith)(?<!\bfrom)(?<!\bpart)(?<!\bcase)(?<!\bfor)(?<!\bas)(?<!\bat)(?<!\bon)(?<!\busing) \((i{1,3}|iv|v|vi)\)$", r"\1 …(\2)"),
    ('MAT', r"(?:(?<=\))|(?<=[ (][a-z])|(?<=\d)) not in (?=[A-Z](?![a-z]))", ' notin '),
    ('', r"(?<=\d) x ?(?=-?\d)(?! ?\d+ ?\))|(?<=\d) x(?=\d)", r" × "),                   # (2 x -2 - 5x3), (3 x3 - 2 x 4)
    ('PHY', r"\bd\((vec\([A-Za-z]+\))\)", r"d \1"),                                             # d(vec(l)): the bracket is the notation's
    ('', r"\b([A-Z])-bar\b", r"bar(\1)"),
    ('', r"(?:(?<=[/(\[_^*+\-])|(?<=[=<>/,+\-*] )|(?<=<= )|(?<=-> ))infinity\b", 'inf'),
    ('', r"(?<![A-Za-z])(sin|cos|tan|cot|sec|cosec|log|adj)([xyABC])(?![A-Za-z])", r"\1 \2"),
    ('MAT', r"\bsubset(?=[A-Z]\b)", 'subset '),
    ('MAT', r"(?<![A-Za-z])([A-Z]) ?u ?([A-Z])(?![A-Za-z])", r"\1 U \2"),
    ('MAT', r"(?<=[A-Z')}]) intersection (?=[A-Z({'])", ' n '),
    ('MAT', r"(?<=[A-Z')}]) union (?=[A-Z({'])", ' U '),
    ('PHY', r"\(proportionality sign\) ?", 'propto '),
    ('PHY', r"\b[Cc]losed(?:[- ](?:loop|surface|path))?[- ]integral(?: of)? " + _M, 'oint '),
    ('PHY', r"(?<![a-z] )(?<![A-Za-z])integral_([A-Za-z0-9]+)", r"int_(\1)"),
    ('PHY', r"(?<!line )(?<!surface )(?<![A-Za-z])integral from (\S+) to (\S+) of " + _M, r"int_(\1)^(\2) "),
    ('PHY', r"(?<!line )(?<!surface )(?<!Line )(?<!Surface )(?<![A-Za-z])integral over (\d) of " + _M, r"int_(\1) "),
    ('PHY', r"(?<!line )(?<!surface )(?<!Line )(?<!Surface )(?<![A-Za-z])integral of " + _M, 'int '),
    ('PHY', r"(?:(?<=[=+\-(\[*;:] )|(?<=[=+\-(\[*]))integral " + _M, 'int '),
)]


_R = r" x (?=(?:sqrt|pi|sin|cos|tan|sec|cosec|cot|log)\b|[\d(\[]|d[a-zA-Z]/d)"
TIMES = re.compile(r"(?:(?<=[\d)\]|}])(?<!\([a-zA-Z]\))(?<!\([ivx]{2}\))(?<!\([ivx]{3}\))|(?<=\d[a-wyz]))" + _R); CROSS = re.compile(r"(?<=[)^\w]) x (?=vec\()")
AREA = re.compile(r"(?<![\w)\]] )(?<![\w)\]])([lb]) x ([bh])\b(?: x (h)\b)?")             # b x h, l x b x h
CHAIN = re.compile(r"(?<=[)\]]) x (?=d\((?:[^()]|\([^()]*\))*\)/d)")                       # (…) x d(x^2)/dx
INT_T = re.compile(r"\bint\b(?:(?!\bint\b|=).)*? d[tuvyz]\b"); _X = re.compile(r"(?<=[\d)\]}]) x (?!d[tuvyz]\b)(?=[\w(])")


def times(l):
    """the letter x where it is the board's times sign: b x h, (…) x d(…)/dx, an x alone between two values in an integral in t, and a line whose every x stands alone between two values"""
    l = CHAIN.sub(' × ', AREA.sub(lambda m: ' × '.join(g for g in m.groups() if g), l))
    l = INT_T.sub(lambda m: _X.sub(' × ', m[0]) if not re.search(r'(?<![A-Za-z])x(?![A-Za-z])', _X.sub(' ', m[0])) else m[0], l)
    return TIMES.sub(' × ', l) if TIMES.search(l) and not re.search(r'(?<![A-Za-z])d?x(?![A-Za-z])', CROSS.sub(' ', TIMES.sub(' ', l))) else l


def norm(s, sub):
    if sub == 'MAT':
        s = '\n'.join(times(l) for l in s.split('\n'))
    for u, a, b in NORM:
        if not u or u == sub:
            s = a.sub(b, s)
    return s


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


# ---------------------------------------------------------------- pieces of TeX
def close(x, i):
    """the brace that closes the one at i"""
    d = 0
    for j in range(i, len(x)):
        d += (x[j] == '{') - (x[j] == '}')
        if d == 0:
            return j
    return len(x)


def onefrac(x):
    """one fraction and nothing else"""
    m = re.match(r'-?\\dfrac\{', x)
    return bool(m) and x[(e := close(x, m.end() - 1)) + 1:e + 2] == '{' and close(x, e + 1) == len(x) - 1


def numeric(x):
    """a value written with numbers only, roots and pi among them"""
    y = re.sub(r'\\(?:dfrac|tfrac|frac|sqrt|times|cdot|left|right|pi|[,; ])', ' ', x)
    return bool(re.search(r'\d|\\pi', x)) and re.fullmatch(r'[\d\s.+\-(){}\[\]^e]*', y) is not None


def arrow(x):
    return '\\vec' in x or '\\hat' in x or '\\overrightarrow' in x


def size(x):
    """height and depth of a formula in em, near enough to keep the storeys of a fraction apart"""
    h, d, i = .72, .22 if re.search(r'[gjpqy()|,;/]|\\(?:rho|mu|phi|beta|eta|gamma|psi|xi|zeta|chi)', x) else .05, 0
    for m in re.finditer(r'\\(dfrac|frac|sqrt|begin|lim|left|big+|Big)|[\^_](?=\{)', x):
        if m.start() < i:
            continue
        k = m.group(1) or m.group(0)
        if k == 'dfrac':
            a = close(x, m.end()); b = close(x, a + 1); i = b + 1; (p, q), (r, t) = size(x[m.end() + 1:a]), size(x[a + 2:b])
            h, d = max(h, max(.677, .4 + q) + p), max(d, max(.686, r - .1) + t)
        elif k in '^_' or k == 'frac':
            i = close(x, m.end()) + 1; h, d = max(h, 1.05 if k != '_' else 0), max(d, .45 if k != '^' else 0)
        elif k == 'sqrt':
            a = x.index('{', m.end()); i = close(x, a) + 1; p, q = size(x[a + 1:i - 1]); h, d = max(h, p + .22), max(d, q + .08)
        elif k == 'begin':
            e = x.index('\\end', m.end()); n = x.count('\\\\', m.end(), e) + 1; i = e; t = n * (1.62 if '\\frac' in x[i - e + m.end():e] or '\\tfrac' in x[m.end():e] or 'cases' in x[m.end():m.end() + 7] else 1.24) / 2; h, d = max(h, t + .25), max(d, t - .25)
        elif k == 'lim':
            d = max(d, .8)
        elif k in ('left', 'Big', 'bigg'):
            h, d = max(h, 1.15), max(d, .65)
    if re.search(r'\\right[^ ]{1,2}\^', x):
        h += .25
    return h, d


def room(x, up, down):
    """an unseen strut a little higher and deeper than x"""
    h, d = size(x); h, d = (h + .12 if up else 0), (d + .1 if down else 0)
    return '\\rule%s{0pt}{%.2fem}' % ('[-%.2fem]' % d if d else '', h + d)


def fraction(a, b):
    """a over b; what is itself of two storeys gets room above and below the bar"""
    two = lambda x: '\\dfrac' in x or '\\begin{' in x
    return '\\dfrac{%s%s}{%s%s}' % (room(a, False, True) if two(a) else '', a, room(b, True, False) if two(b) else '', b)


class N:
    """a node of a maths run: tex, kind (f factor, u unit after a value, o operator, r relation, s slash, p punctuation, i integral or sum),
    sp (space before), num (a number), grp (what a round bracket holds), dif (dx, dt), frac (a fraction set as one)"""
    __slots__ = ('x', 'k', 'sp', 'fn', 'num', 'grp', 'tall', 'dif', 'frac')

    def __init__(s, x, k='f', sp='', fn=False, num=False, grp=None, tall=False, dif=False, frac=False):
        s.x, s.k, s.sp, s.fn, s.num, s.grp, s.tall, s.dif, s.frac = x, k, sp, fn, num, grp, tall, dif, frac


class Conv:
    def __init__(self, s, sub):
        self.s = s = norm(s, sub); self.sub, self.t = sub, lex(s); self.units = MAT_UNITS if sub == 'MAT' else UNITS
        self.wrap = len(s) > 64; self.pairs(); self.halves(); self.nuclear = sub == 'PHY' and bool(re.search(r'nucle[iuao]|isotop|fission|fusion|binding energy|radioactiv|\bstable\b|proton|neutron', s) or self.sure())

    def pairs(self):
        """'n' in quotation marks: the closing mark is no prime"""
        i = 0
        while i < len(self.t):
            t = self.t[i]
            if t.k == 'ch' and t.v == "'" and (t.sp or i == 0 or self.tok(i - 1).v in ('(', '[', '"')) and not self.tok(i + 1).sp and i + 1 < len(self.t):
                for j in range(i + 2, min(i + 40, len(self.t))):
                    n = self.tok(j + 1)
                    if self.t[j].k == 'ch' and self.t[j].v == "'" and not self.t[j].sp and (n.sp or n.k == 'end' or n.v in ('.', ',', ';', ':', '?', '!', ')', ']', '/', '-', 'th')):
                        t.k = self.t[j].k = 'q'; t.v, self.t[j].v = '‘', '’'; i = j; break
            i += 1

    def halves(self):
        """[1/2] or [1] behind a finished statement of a scheme: its mark, not a factor"""
        for i, t in enumerate(self.t):
            p, j = self.tok(i - 1), t.m
            if t.v != '[' or t.k != 'ch' or j < 0 or not t.sp or i == 0 or p.k in ('arrow', 'dots') or p.v in ('=', '+', '-', '*', '/', ',', '[', '(', '{', '<', '>', 'x', 'class', 'of', 'is', 'at', 'for', 'and', 'or', 'in', 'to', 'determine', 'Determine', 'find', 'Find', 'write', 'Write', 'by', 'are', 'set', 'element', 'elements', ']') and not (p.v == ']' and self.tok(j + 1).v == ';'):
                continue
            v = ''.join(q.sp + q.v for q in self.t[i + 1:j]).strip(); n = self.tok(j + 1)
            if re.fullmatch(r'(?:\d ?)?(?:1/2|½)|[123]|1/2 \+ 1/2|½ \+ ½', v) and (n.k == 'end' or n.v in (';', '.', ',') or n.k == 'id' and n.sp and n.v[0].isupper() and len(n.v) > 2):
                t.k, t.v = 'mk', v.replace('1/2', '½')
                for q in self.t[i + 1:j + 1]:
                    q.k = 'no'

    # ---------------------------------------------------------------- what a token is
    def tok(self, i):
        return self.t[i] if 0 <= i < len(self.t) else T('end', '', ' ', -1)

    def word(self, i):
        """True when token i is an English word or an acronym, not a symbol"""
        t = self.tok(i); v = t.v
        if t.k != 'id':
            return t.k in ('ve', 'mk')
        if v in GTEX or v in FN or v in ('vec', 'sqrt', 'cbrt', 'int', 'oint', 'lim', 'inf', 'eps', 'propto', 'perp', 'notin') or re.fullmatch(r'd?(?:%s)' % GR, v) or re.fullmatch(r'(?:Delta|delta)[A-Za-z]', v):
            return v in ('max', 'min', 'Max', 'Min', 'det', 'exp', 'int', 'lim', 'inf', 'adj', 'tr') and not self.operand_near(i) and v not in ('inf', 'adj', 'int') or False
        if v == 'sum' or v == 'bar' or v == 'hat':
            n = self.tok(i + 1); return not (n.v in ('_',) and not n.sp or (v != 'sum' and n.v == '(' and not n.sp))
        if v in CAPWORDS and self.tok(i + 1).sp and not self.sign(i + 1) and self.tok(i + 1).k != 'end':
            return True
        if len(v) == 1:
            return self.article(i) or i == 0 and self.tok(1).v == ')' and self.tok(1).m < 0 and not self.tok(1).sp
        if v == 'in':
            return not self.member(i)
        n = self.tok(i + 1); p = self.tok(i - 1)
        if i == 0 and n.v == ')' and n.m < 0 and not n.sp and (len(v) == 1 or ROMAN.match(v)):
            return True                                       # b) as the label of a part
        if v == 'at' and (n.v == '^' and not n.sp or p.k == 'num' and not t.sp or p.v in ('=', '(') and (n.v in FN or p.v == '=')) or len(v) == 2 and v not in SMALL and n.v in FN and n.sp and n.v not in ('max', 'min', 'exp', 'det'):
            return False                                      # x = at^2, bt cos t
        if len(v) <= 3 and v not in SMALL and p.v == '-' and not t.sp and (p.sp and self.tok(i - 2).v in ('=', ',') or self.tok(i - 2).v == '('):
            return False                                      # u = -nf
        if p.v == '(' and n.v == ')' and not n.sp and v not in SMALL and (len(v) <= 3 or len(v) == 4 and v[1:] != v[1:].lower()) and not re.fullmatch('[A-Z][a-z]{2,}', v):
            a, b = self.tok(i - 2), self.tok(i + 2)
            if not p.sp and (a.v in ('/', ')', '*', '^') or a.k == 'num' or a.k == 'id' and not self.word(i - 2) and a.v != 'x') or not b.sp and b.v in ('/', '^', '('):
                return False                                  # I/(enA), (2e)(Ze)/d
        if v == 'Rs' or n.v == '-' and not n.sp and self.tok(i + 2).k == 'id' and not self.tok(i + 2).sp and len(self.tok(i + 2).v) > 4:
            return True                                       # Rs 40, co-domain
        f = self.tok(i - 3) if p.k == 'num' and self.tok(i - 2).v == '^' else p
        if f.v in FN and f.v not in ('max', 'min', 'exp', 'det') and len(v) <= 3 and v not in SMALL:
            return False                                      # sin^2 pt
        if n.v in ('_', '^') and not n.sp and v not in SMALL and len(v) <= 5 or self.prime(i + 1) and (len(v) <= 2 and v not in SMALL or len(v) == 3 and v.isupper()):
            return False
        if v == 'by' and self.sub == 'MAT' and p.v in ('+', '-') and p.k == 'ch' and self.tok(i - 2).k != 'end':
            return False                                      # Z = ax + by
        if self.setsign(i):
            return False
        if len(v) == 2 and v.isupper() and v not in ('AC', 'DC', 'OR', 'IR', 'UV', 'PE', 'KE') and n.v == ')' and p.v == '(' and self.tok(i + 2).v in ('^', "'", '_') and not self.tok(i + 2).sp:
            return False                                      # (AB)^-1
        if re.fullmatch('[A-Z][a-z]{2,}', v):
            return True                                       # The, Mass, Area: never a product of letters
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

    def prime(self, k):
        """token k is a prime: A', f'(x), A'B' (not the 's of a word, not a quotation mark)"""
        t, n = self.tok(k), self.tok(k + 1)
        if t.k != 'ch' or t.v != "'" or t.sp:
            return False
        return not (n.k == 'id' and not n.sp and (n.v in ('s', 't', 're', 'll', 've', 'th', 'S') and not (self.tok(k + 2).v in ('^', '_', "'", '(') and not self.tok(k + 2).sp) or len(n.v) > 3))

    def setsign(self, i):
        """"subset" between two sets"""
        t, p, n = self.tok(i), self.tok(i - 1), self.tok(i + 1)
        return self.sub == 'MAT' and t.v in ('subset', 'superset') and p.k == 'id' and len(p.v) == 1 and (n.k == 'id' and len(n.v) == 1 or n.v in ('{', '('))

    def sign(self, i):
        t = self.tok(i); return t.k == 'arrow' or t.v in ('=', '+', '*', '/', '<', '>') or t.v == '-' and (t.sp != '' ) == (self.tok(i + 1).sp != '') and t.sp != ''

    def operand_near(self, i):
        n = self.tok(i + 1); return n.v in ('(', '[', '_', '^', '{', '|') or n.k == 'num' or n.k == 'id' and len(n.v) == 1

    def member(self, i):
        """"in" as the sign of membership: x in R, (a, b) in R, a in [7, inf)"""
        p, n = self.tok(i - 1), self.tok(i + 1)
        left = p.k == 'id' and (len(p.v) == 1 or p.v in GTEX) and not self.article(i - 1) or p.v in (')', '}') and p.m >= 0 or p.k == 'num'
        right = n.k == 'id' and n.v in 'R N Z Q W A B S I X Y C D L P T'.split() and not (self.tok(i + 2).k == 'id' and self.tok(i + 2).sp and len(self.tok(i + 2).v) > 3 and self.sub == 'PHY') or n.v in ('[', '{') or n.v == '(' and self.mathgroup(i + 1) and self.sub == 'MAT'
        return bool(self.sub == 'MAT' and left and right)

    def article(self, i):
        t = self.tok(i); n = self.tok(i + 1); p = self.tok(i - 1)
        if t.v == 's' and p.v == "'" and not t.sp and not p.sp and not n.v in ('^', '_', '(', "'"):
            return True                                           # d.r.'s
        if t.v in ('a', 's') and n.v == '/' and not n.sp and self.tok(i + 2).v in ('an', 'he'):
            return True                                           # a/an, s/he
        if t.v not in ('a', 'A', 'I') or t.v == 'a' and p.v in ('the', 'an', 'versus', 'vs') or t.v == 'a' and i == 0 and n.v in ('falls', 'rises', 'increases', 'decreases', 'is', 'varies', 'remains', 'becomes', 'does'):
            return False                                          # the a axis
        if t.v == 'I' and p.k == 'id' and p.v.lower() in ('box', 'bag', 'urn', 'type', 'machine', 'case', 'group', 'plant', 'unit', 'section', 'quadrant', 'part', 'company', 'factory', 'shop', 'method', 'category', 'coin', 'step', 'class', 'player'):
            return True                                           # box I, box II
        if t.v == 'I' or self.setsign(i + 1) or n.v in ('perp', 'notin'):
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
        if self.sub == 'PHY' and self.tok(i).sp and len(v) == 1 and v.isupper() and p.v in QUANTITY and (self.tok(j + 1).k == 'end' or self.tok(j + 1).v in ('and', 'or', 'is', 'in', 'of', 'to', 'for', 'with', ',', '.', ';', '=')):
            return False                                      # angle of prism (A) and angle of minimum deviation (delta_m): a symbol
        if self.tok(i).sp and (p.k == 'poss' or p.v == '/' and p.sp and self.tok(j + 1).sp and self.tok(j + 1).k == 'id' and self.word(j + 1)):
            return True                                       # the paper's (a); (a) flux leakage / (b) resistance
        if i and not self.tok(i).sp:
            return p.k == 'dots' or p.k == 'id' and len(p.v) > 2 and self.word(i - 1) or p.v == ')' and p.m >= 0 and self.label(p.m)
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
        t = self.tok(i); v = t.v; k = i + 1; n = None; tall = False; nu = self.nuclide(i)
        if nu:
            n = N(nu[0], sp=t.sp); return n, self.scripts(n, nu[1], T('id', 'X', '', 0))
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
            if v in ('vec', 'bar', 'hat', 'sqrt', 'cbrt') and (nx.v == '(' or v == 'sqrt' and nx.v == '[' and not nx.sp) and nx.m > 0:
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
            elif v == 'lim' and not nx.sp and (nx.v == '_' or nx.v == '(' and nx.m > 0 and any(self.tok(q).k == 'arrow' for q in range(k, nx.m))):
                x, k = self.script(k + (nx.v == '_'), False)      # lim(h->0), lim_(h->0): the limit stands below the word
                return (N('\\lim\\limits_{%s} ' % re.sub(r'(?<=\w)([+-])$', r'^{\1}', x.strip()), k='i', sp=t.sp), k) if x else None
            elif v in ('int', 'oint') or v == 'lim' or v == 'sum':
                n = N({'int': '\\int ', 'oint': '\\oint ', 'lim': '\\lim ', 'sum': '\\sum '}[v], k='i')
            elif v == 'inf':
                n = N('\\infty ')
            elif v == 'propto':
                n = N('\\propto ')
            elif v in ('perp', 'notin'):
                n = N('\\%s ' % v, k='r')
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
            elif v in ('KE', 'PE', 'TE', 'emf', 'EMF', 'LCF', 'RCF') and self.sub == 'PHY':
                n = N('\\text{%s}' % v)
            elif re.fullmatch(r'[A-Z]x[A-Z]', v):
                n = N(v[0] + '\\times ' + v[2])
            elif v in UPRIGHT and self.sub == 'MAT':
                n = N('\\text{%s}' % v)
            elif v in METAL and self.sub == 'PHY' and nx.v != '_':
                n = N('\\mathrm{%s}' % v)
            else:
                n = N(v)
        elif t.k == 'abbr' and re.fullmatch(r'[BKPT]\.E\.?', v) and (self.tok(k).v in ('=', '/', '*', '+', ')', ']', '_') or i and (self.sign(i - 1) or self.tok(i - 1).v in ('(', '/', '*'))):
            n = N('\\text{%s}' % v)                                # K.E. inside a formula
        elif v in OPEN and t.k == 'ch':
            j = t.m
            if j < 0:
                return None
            if v == '[' and self.tok(i + 1).v == '[':
                return self.matrix(i, 'bmatrix', t.sp)
            if v == '[' and self.sub == 'MAT':
                r = self.row(i, j)
                if r:
                    n = N(r, tall=True, sp=t.sp); return n, self.scripts(n, j + 1, t)
            g = self.units_at(i + 1) if v == '(' and self.sub == 'PHY' else None
            if g and g[1] == j and (len(g[0]) > 1 or g[0][0][1]) and self.plausible(g[0]) and (any(len(a) > 1 for a, _, _ in g[0]) or t.sp and (self.tok(j + 1).k == 'end' or self.tok(j + 1).v == '=')):
                return N('(%s)' % self.utex(g[0]), k='u', sp=t.sp), j + 1        # omega (rad/s)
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
                n = N(('\\left%s %s \\right%s' if big else '%s%s%s') % (a, inner, b), grp=inner if (v, b) in (('(', ')'),) else None, tall=big, frac=v == '(' and onefrac(inner)); k = j + 1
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
        elif v in '^_' and t.k == 'ch' and self.tok(k).k == 'id' and len(self.tok(k).v) == 1 and not self.tok(k).sp and self.tok(k + 1).k == 'id' and self.tok(k + 1).sp and not self.word(k + 1):
            r = self.atom(k + 1)                                  # ^a mu_g: an index in front of its letter
            if r:
                r[0].x = '{}%s{%s}' % (v, self.tok(k).v) + r[0].x; r[0].sp = t.sp
            return r
        else:
            return None
        n.sp = t.sp; k = self.scripts(n, k, t)
        return n, k

    def nuclide(self, i):
        """235/92 U, 1/0 n, 0/-1 e, A/Z X, (A - 4)/(Z - 2) Y: mass number over atomic number, no fraction -> (tex, next token) or None"""
        if self.sub != 'PHY':
            return None
        a, s, z = self.tok(i), None, None; k = i + 1
        if a.v == '(' and a.m > 0 and self.tok(i + 1).v == 'A':
            k = a.m + 1; top = self.maths(i + 1, a.m)
        elif a.k == 'num' and a.v.isdigit() or a.k == 'id' and a.v == 'A':
            top = a.v
        else:
            return None
        if self.tok(k).v != '/' and not (self.tok(k).v == '_' and a.k == 'num' and self.tok(k + 1).k == 'num') or self.tok(k).sp or self.tok(k + 1).sp:
            return None
        z = self.tok(k + 1); neg = ''
        if z.v == '(' and z.m > 0 and self.tok(k + 2).v == 'Z' and not a.v.isdigit():
            low = self.maths(k + 2, z.m); q = z.m + 1
        else:
            if z.v in ('-', '+') and a.v == '0':
                neg, k = z.v, k + 1; z = self.tok(k + 1)
            if not (z.k == 'num' and z.v.isdigit() or z.k == 'id' and z.v == 'Z' and a.v == 'A'):
                return None
            low = neg + z.v; q = k + 2
        s = self.tok(q)
        if s.k != 'id' or s.v not in ELEMENTS and s.v not in ('X', 'Y', 'Z', 'W', 'Q', 'D', 'p', 'e', 'nu', 'beta', 'alpha') or not s.sp and s.v in ('n', 'e', 'p') and a.v != '0' and low != '0':
            return None
        if a.k == 'num' and a.v.isdigit() and z.k == 'num':
            A, Z = int(a.v), int(neg + z.v); nx = self.tok(q + 1)
            sure = ELEMENTS.get(s.v) == Z and A >= Z or s.v == 'p' and (A, Z) == (1, 1) or s.v in ('e', 'beta', 'nu') and A == 0 or s.v in ('alpha', 'He') and (A, Z) == (4, 2)
            if not sure and not (A >= Z > 0 and s.v not in ('n', 'e', 'p', 'nu', 'beta', 'alpha') and (getattr(self, 'nuclear', True) and s.v not in ('V', 'K', 'S', 'F', 'W') or A >= 6 and 1.8 <= A / Z <= 2.7 and s.v in ('N', 'O', 'X', 'Y', 'He'))):
                return None
            if nx.v == '/' and not nx.sp:
                return None
        w = len(top) - len(low) if re.fullmatch(r'[\d+-]+', top + low) else 0
        pad = lambda n: '\\hspace{%.2fem}' % (.55 * n) if n > 0 else ''
        return '{}^{%s%s}_{%s%s}\\mathrm{%s}' % (pad(-w), top, pad(w), low, GTEX.get(s.v, s.v)), q + 1

    def sure(self):
        """the text holds a nuclide that can be nothing else"""
        return any(t.k == 'num' and self.tok(i + 1).v == '/' and self.tok(i + 2).k == 'num' and self.tok(i + 2).v.isdigit() and t.v.isdigit() and self.tok(i + 3).k == 'id'
                   and ELEMENTS.get(self.tok(i + 3).v) == int(self.tok(i + 2).v) and int(t.v) >= int(self.tok(i + 2).v) for i, t in enumerate(self.t))

    def row(self, i, j):
        """[3 -3 -3], [2 + 1 + 0 0 - 3 + 0]: a matrix of one row whose places are kept apart by spaces only"""
        cut, a = [], i + 1
        for q in range(i + 1, j):
            t, p = self.tok(q), self.tok(q - 1); d = self.depth(i, q)
            if t.k in ('arrow', 'dots') or t.v in (',', ';', ':', '=', '|', '/') and t.k == 'ch' or t.k == 'id' and (len(t.v) > 2 or self.word(q)):
                return None
            if d == 0 and q > a and t.sp and (p.k in ('num', 'id') or p.v in (')', "'")):
                if t.k == 'num' or t.v == '-' and not self.tok(q + 1).sp or t.k == 'id' and p.k == 'num':
                    cut.append(q)
        if not cut:
            return None
        c = [self.maths(a, b) for a, b in zip([i + 1] + cut, cut + [j])]
        return None if None in c else '\\begin{bmatrix} %s \\end{bmatrix}' % ' & '.join(c)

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
            if self.prime(k) and (t.k == 'id' and (len(t.v) <= 3 or t.v in GTEX) or t.v in OPEN or t.v == "'"):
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
        if t.v in ('(', '{') and t.m > 0:
            at = self.tok(i + 1).v == 'at' and self.tok(i + 2).sp and self.maths(i + 2, t.m)       # (dy/dx)_(at theta = pi/3)
            x = '\\text{at }' + at if at else self.maths(i + 1, t.m)
            if x is None:
                x = '\\text{%s}' % self.s[t.pos + 1:self.tok(t.m).pos].replace('_', '\\_').replace('^', '\\^{}')
            return slashed(x.replace('\\dfrac', '\\frac')), t.m + 1
        if t.k == 'ch' and t.v in ('+', '-', '*')[:3 if up else 2] and not self.tok(i + 1).sp and self.tok(i + 1).k in ('num', 'id'):
            x, k = self.script(i + 1, up); return (t.v + x if x else None), k
        if t.k == 'ch' and t.v in ('*', '+', '-') and (up or t.v != '*'):
            return t.v, i + 1
        if t.k == 'num':
            if not up and t.v == '1' and self.tok(i + 1).v == '/' and self.tok(i + 2).v == '2' and self.sub != 'MAT':
                return '1/2', i + 3
            m = re.fullmatch(r'(\d*\.?\d+)e([+-]?\d+)', t.v)
            return (('%s \\times 10^{%s}' % (m.group(1), m.group(2))) if m else t.v), i + 1
        if t.k == 'id':
            v = t.v
            if v in ('max', 'min', 'avg'):
                return '\\text{%s}' % v, i + 1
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
        t, n, m = self.tok(i), self.tok(i + 1), self.tok(i + 2)
        if t.v not in ('x', 'X') or t.k != 'id' or prev is None or prev.k not in 'fu' or prev.fn:
            return False
        if not t.sp and not n.sp:                                 # 2x2
            return prev.num and n.k == 'num' and t.v == 'x'
        if not t.sp or not n.sp or n.k == 'end':
            return False
        if prev.k == 'u':                                         # 25 cm x 100 cm
            return n.k == 'num' or n.v in ('(', '[', 'sqrt', 'pi') or n.v == '-' and not m.sp or self.sub == 'PHY' and n.k == 'id' and not self.word(i + 1) or n.v.lower() in FACTORS
        arrow = '\\vec' in prev.x or '\\hat' in prev.x or '\\overrightarrow' in prev.x
        if n.k == 'num':
            return prev.num or self.sub != 'MAT' or prev.grp is not None or prev.frac or arrow or re.fullmatch(r'\\d?frac\{.*\}', prev.x) is not None or re.fullmatch('[mnpq]', prev.x) is not None or prev.x == 'x' and not prev.sp or prev.x.endswith(('}', ')')) and '^{' in prev.x
        if n.k == 'id' and self.word(i + 1):
            return self.sub == 'PHY' and n.v.lower() in FACTORS
        if n.k == 'arrow' or n.v in ('=', '+', '-', '/', '*', ')', ',', '.', ';', ':', ']', '^', '_', '<', '>') and not (n.v == '-' and not m.sp and (self.sub == 'PHY' or prev.num and m.k == 'num')):
            return False
        if self.sub == 'PHY':
            return True
        if prev.num and (n.k == 'id' and len(n.v) == 1 and n.v != 'x' or n.v in GTEX) and not (m.k == 'ch' and m.v == '^' and not m.sp):
            return True                                           # 8 x pi/6, 1 x k: a letter x stands without a space behind its number
        e = self.tok(i + 3); unit = n.k == 'id' and len(n.v) == 1 and m.v == '^' and not m.sp and (e.sp != '' or e.k == 'end' or e.v in (')', ']', '|', '.', ',', ';'))
        nx = n.v in ('vec', '(', '[') or unit or n.v == 'P' and m.v == '('
        if nx and (prev.grp is not None or arrow or prev.tall or prev.num or prev.x.endswith((')', '|')) or prev.x.endswith('}') and '^{' in prev.x and n.v == '('):
            return True
        return bool(re.fullmatch('[mnpqrk]', prev.x) and re.fullmatch('[mnpqrk]', n.v) and not self.sign(i + 2) or re.fullmatch('[A-Z]', prev.x) and re.fullmatch('[A-Z]', n.v))

    def step(self, i, out, inside, hi):
        """one node at i for a maths run, or None: the run ends here"""
        t = self.tok(i); v = t.v; prev = out[-1] if out else None
        if t.k in ('end', 'q', 'mk', 've', 'no') or i >= hi:
            return None
        if self.times(i, prev):
            return N('\\times ', k='o', sp=t.sp), i + 1
        p = self.tok(i - 1); n = self.tok(i + 1)
        if not inside and self.sub == 'MAT' and prev is not None and t.sp and p.v == ')' and p.k == 'ch' and p.m >= 0 and (t.k == 'num' or v == '-' and not n.sp and n.k == 'num') \
                and any(self.tok(q).v == ',' for q in range(p.m + 1, i - 1)):
            return None                                           # (3, 4) -21: a corner point and the value there
        if t.k == 'arrow' or t.k == 'ch' and v in REL:
            if v == '<' and self.angle(i):
                return self.atom(i)
            return N(REL.get(v) or OPS[v], k='r' if v in REL else 'o', sp=t.sp), i + 1
        if t.k == 'id' and v == 'propto':
            return N('\\propto ', k='r', sp=t.sp), i + 1
        if t.k == 'id' and v in ('perp', 'notin') and prev is not None:
            return N('\\%s ' % v, k='r', sp=t.sp), i + 1             # l perp m, (a, b) not in R
        if t.k == 'dots':
            if not inside and self.eqno(i + 1):
                return None                                       # = u/f …(2): the number of an equation
            return N('\\ldots ', k='p', sp=t.sp), i + 1
        if t.k == 'ch' and v in OPS:
            return N(OPS[v], k='o', sp=t.sp), i + 1
        if v == '*' and t.k == 'ch':
            n = self.tok(i + 1); a, b = prev is not None and prev.num, n.k == 'num'
            if n.k == 'id' and self.word(i + 1) or prev is None:
                return None
            b = b or n.v == '-' and (not n.sp or not self.tok(i + 2).sp) and self.tok(i + 2).k == 'num'
            return N('\\times{}' if b else '\\,', k='*', sp=t.sp), i + 1            # m_1*9.8, sqrt(2)*3: a number behind a letter keeps the sign
        if v == '/' and t.k == 'ch':
            if prev is not None and (prev.num or numeric(prev.x)) and self.tok(i + 1).v == 'deg' and self.tok(i + 2).v == 'C' and self.tok(i + 2).sp:
                return N('/\\text{°C}', k='u', sp=t.sp), i + 3   # 5 x 10^-4/deg C
            u = self.units_at(i + 1) if self.sub == 'PHY' and prev is not None and prev.num and t.sp and not self.tok(i + 1).sp else None
            if u and self.ends(u[1]):
                return N('/' + self.utex(u[0]), k='u', sp=t.sp), u[1]            # 5 x 10^22 /m^3
            return N('/', k='s', sp=t.sp), i + 1
        if v == '.' and prev is not None and prev.k == 'f' and not prev.num:
            n = self.tok(i + 1)
            if (bool(t.sp) == bool(n.sp)) and (n.v in ('(', 'vec', '[') or n.k == 'id' and not self.word(i + 1) or n.k == 'num' and t.sp):
                return N('\\cdot ', k='o', sp=t.sp), i + 1
            if not t.sp and n.sp and self.point(i, out, inside, hi):
                return N('\\cdot ', k='o', sp=''), i + 1
            return None
        if v == '.' and prev is not None and prev.num and not t.sp and not self.tok(i + 1).sp and self.tok(i + 1).v == 'vec':
            return N('\\cdot ', k='o', sp=''), i + 1
        if v == '.' and prev is not None and prev.num and t.sp and self.tok(i + 1).sp and (self.tok(i + 1).k in ('num',) or self.tok(i + 1).v in ('(', 'vec') or self.tok(i + 1).k == 'id' and not self.word(i + 1)):
            return N('\\cdot ', k='o', sp=t.sp), i + 1
        if prev is not None and prev.k == 'f' and t.k == 'id' and (v in self.units or v in COUNTED or v in GLUED and self.sub == 'PHY'):
            u = self.value(i, out, inside)
            if u:
                return N(u[0], k='u', sp=t.sp), u[1]
        if prev is not None and prev.k == 'u' and t.sp and not inside and (t.k in ('id', 'num') and not (v in ('U', 'n') and self.sub == 'MAT') or t.k == 'ch' and v in OPEN):
            return None                                           # E = 5 V r = 1 ohm: a new statement behind a unit
        if v == '%' and prev is not None and prev.num:
            return N('\\%', sp=t.sp), i + 1
        if v == '|':
            return self.bar(i, prev, hi)
        if v == '!' and prev is not None and not t.sp:
            return N('!', sp=''), i + 1
        if v == ']' and t.k == 'ch' and t.m < 0 and prev is not None and self.tok(i + 1).v in ('_', '^') and not self.tok(i + 1).sp:
            nd = N('\\%s]' % ('bigg' if any('\\dfrac' in o.x or o.k == 's' for o in out) else 'Big'), sp=t.sp); k = self.scripts(nd, i + 1, T('ch', ']', '', 0))
            return (nd, k) if k > i + 1 else None                 # … x^3/3 ]_0^1: the limits behind an antiderivative
        if inside and t.k == 'ch' and v in ',;:':
            return N(v + ('\\; ' if v != ':' else '\\,'), k='p', sp=t.sp), i + 1
        if self.sub == 'MAT' and v in ('U', 'n') and prev is not None and prev.k == 'f' and t.sp and self.tok(i + 1).sp and self.joined(i, prev, inside):
            return N('\\cup ' if v == 'U' else '\\cap ', k='o', sp=t.sp), i + 1
        if self.setsign(i) and prev is not None and prev.k == 'f':
            return N('\\subset ' if v == 'subset' else '\\supset ', k='r', sp=t.sp), i + 1
        if prev is not None and prev.k == 'f' and prev.x == '0' and t.sp and not inside and t.k == 'id' and len(v) == 1 and self.tok(i + 1).v in (',', '=', '<', '>', 'in'):
            return None                                           # |a - b| > 0 a, b in R: two statements
        if v == '(' and t.sp and t.k == 'ch' and not inside and prev is not None and prev.k == 'f' and not prev.fn and prev.x not in ('P', 'f', 'g', 'F') and self.remark(i):
            return None                                           # ax + b (a, b in N): a condition, no factor
        if v == 'mod' and inside:
            return N('\\bmod ', k='o', sp=t.sp), i + 1
        if t.k == 'id' and self.word(i) and not (inside and v in ('or', 'and', 'if', 'is', 'otherwise', 'for', 'where', 'when')):
            return None
        if v in OPEN and t.k == 'ch' and not inside and self.label(i):
            return None
        return self.atom(i)

    def point(self, i, out, inside, hi):
        """the full stop at i, with a space behind it only, multiplies: x. log y; not where one statement ends and the next begins"""
        n = self.tok(i + 1)
        if not (n.k == 'id' and not self.word(i + 1) or n.v == '(' and n.k == 'ch' and self.mathgroup(i + 1) and not self.label(i + 1)):
            return False
        if inside:
            return True
        rel = lambda t: t.k == 'ch' and t.v in ('=', '<', '>') or t.k == 'arrow' and t.v in ('!=', '<=', '>=', '~=', '==')
        for o in reversed(out):                                   # => (1/u). du/dx: no relation yet
            if o.k == 'r':
                if o.x.strip() in ('\\Rightarrow', '\\Leftrightarrow', '\\to'):
                    return True
                break
        else:
            return any(o.k != 'f' for o in out) or n.v in FN
        for q in range(i + 1, hi):
            t = self.tok(q)
            if rel(t) and self.depth(i, q) == 0:
                return False
            if t.k in ('end', 'q', 'mk') or t.v in ('=>', '<=>', ';', ',', ')', ']') and (t.k == 'arrow' or t.v in ';,' or t.m < i) or t.k == 'id' and t.sp and self.word(q):
                break
        return True

    def joined(self, i, prev, inside):
        """"U" or "n" at i joins two sets: A U B, (0, 1) U (1, inf), P(X n bar(Y)), R n S"""
        n, p = self.tok(i + 1), self.tok(i - 1)
        left = bool(re.fullmatch(r"[A-Z](?:_\{\w+\})?'?|\\overline\{[A-Z]\}", prev.x.strip())) or prev.grp is not None or prev.x.endswith((')', ']', '\\}')) or p.v in (')', ']')
        right = n.k == 'id' and (len(n.v) == 1 and n.v.isupper() or n.v in ('bar', 'Dom')) or n.v in ('(', '[', '{')
        return left and right

    def remark(self, i):
        """the round bracket at i holds a condition (a relation between its two sides)"""
        j = self.tok(i).m
        return j > 0 and any((self.tok(q).k == 'arrow' and self.tok(q).v in ('=>', '!=', '<=', '>=') or self.tok(q).k == 'ch' and self.tok(q).v in '=<>' or self.tok(q).v == 'in' and self.member(q)) and self.depth(i, q) == 0 for q in range(i + 1, j))

    def eqno(self, i):
        """(1), (ii) as the number of an equation at the end of a statement"""
        t, j = self.tok(i), self.tok(i).m; n = self.tok(j + 1)
        return t.v == '(' and j == i + 2 and bool(re.fullmatch(r'\d{1,2}|[ivx]{1,4}|[a-dA-D]', self.tok(i + 1).v)) and (n.k == 'end' or n.sp != '' or n.v in ('.', ',', ';'))

    def bar(self, i, prev, hi):
        t = self.tok(i); n = self.tok(i + 1)
        if n.v in ('_', '^') and not n.sp:                       # ... |_0^4
            nd = N('\\Big|', sp=t.sp); k = self.scripts(nd, i + 1, T('ch', '|', '', 0)); return nd, k
        d = 0; inner = False
        for j in range(i + 1, hi):                               # |...| as an absolute value, a modulus or a determinant
            u = self.tok(j)
            if u.k == 'ch' and u.v in OPEN and u.m > 0:
                d += 1
            elif u.k == 'ch' and u.v in CLOSE and u.m >= 0:
                d -= 1
                if d < 0:
                    break
            elif u.v == '|' and d == 0 and j > i + 1 and (inner or self.tok(j - 1).k == 'ch' and self.tok(j - 1).v in ('/', '*', '+', '-', '=')):
                inner = not inner                                # |a . b/|c||: bars inside the bars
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
            r = self.step(k, out, inside, hi)
            if r is None:
                break
            out.append(r[0]); k = r[1]
        return out, k

    def tex(self, ns, inside=True):
        """nodes to TeX, stacking the fractions that can't be misread"""
        ns = list(ns); p = 0
        while p < len(ns):
            if ns[p].k != 's':
                p += 1; continue
            r = self.over(ns, p)
            if r is None:
                ns[p].k = 'o'; p += 1; continue
            a, e = r; L, R = ns[a:p], ns[p + 1:e]
            ns[a:e] = [N(fraction(*(q[0].grp if len(q) == 1 and q[0].grp is not None else self.join(q) for q in (L, R))), sp=ns[a].sp, tall=True, frac=True)]; p = a + 1
        if self.wrap and not inside:                              # lines of one text that wraps: no fraction touches the line above
            for n in ns:
                if n.k == 'f' and ('\\dfrac' in n.x or '\\begin{' in n.x):
                    r = room(n.x, True, True); n.x = (r if n.x.startswith('\\dfrac') else '\\mathopen{%s}' % r) + n.x
        return self.join(ns)

    def over(self, ns, p):
        """the slash at p: (first node of the numerator, end of the denominator), or None where the slash stays in the line"""
        n = len(ns); R = ns[p + 1] if p + 1 < n else None
        if R is None or R.k != 'f' or p == 0 or ns[p - 1].k not in 'fu' or p + 2 < n and ns[p + 2].k == 's' or p > 1 and ns[p - 2].x == '/':
            return None
        dif = R.dif and R.x.strip() != 'd'; e = p + 2             # dt, dx^2; "D/d" is a distance
        while e < n and ns[e].k == 'f' and not ns[e].sp and not dif and not ns[e].x.startswith(('\\Big', '\\bigg')):
            e += 1
        if R.fn:
            if e == p + 2:
                if e >= n or ns[e].k != 'f':
                    return None
                e += 1
                while e < n and ns[e].k == 'f' and not ns[e].sp and not ns[e].dif:
                    e += 1
        while e < n and ns[e].k == 'u' and ns[e].x[0] == '^':     # sin 90 deg
            e += 1
        a = p - 1; ok = lambda x: x.num or x.k == 'u' or x.grp is not None and numeric(x.x)
        while a > 0:
            y, x, q = ns[a], ns[a - 1], a - 1
            if y.x == '1' and (y.sp or x.k != 'f') and not (x.x == '\\times ' and any('10^' in o.x for o in ns[max(0, a - 4):a])):
                break                                             # 2 x 1/R, k 1/r: 1 over R stands alone
            if x.k == '*' or x.x in ('\\cdot ', '\\times '):
                if dif or a < 2 or ns[a - 2].k not in 'fu':
                    break
                q = a - 2
                if x.k != '*' and not (x.x == '\\times ' and ok(ns[q]) and ok(y) or arrow(ns[q].x) and arrow(y.x) or x.x == '\\cdot ' and not x.sp and ns[q].x.endswith(')') and y.x.endswith(')')):
                    break
                x = ns[q]
            elif x.k not in 'fu' or dif and y.sp:
                break
            if (x.frac or '\\dfrac' in x.x or x.x.startswith(('\\Big', '\\bigg'))) and not (q and ns[q - 1].fn):   # a fraction in front stays in front
                break
            a = q
        L = ns[a:p]
        if e < n and ns[e].k == 'u' and any(x.k == 'u' for x in L):   # 100 V/2 cm
            e += 1
        R = ns[p + 1:e]
        whole = len(R) == 1 and (R[0].grp is not None and re.search(r'[+=]|(?<=[\w})]) ?-|\\(?:sin|cos|tan|log|sqrt)', R[0].grp) or R[0].x.startswith(('|', '\\left|'))) or R[0].fn
        part = lambda q: set(re.findall(r'\\[a-z]+|[A-Za-z]', re.sub(r'\\[,;! ]|\^\{[^{}]*\}', ' ', self.join(q))))
        same = part(R); whole = whole or bool(same) and same <= part([x for x in L if not x.fn])                     # log x/x, sin h/h
        loose = any(x.fn and not (y is not None and y.grp is not None) and not x.x.startswith(('\\operatorname{adj', '\\det')) for x, y in zip(L, L[1:] + [None]))
        if loose and not whole:                                    # sin x/2 has two readings
            return None
        if len(L) == 1 and L[0].num and len(R) > 1 and R[0].num:   # 1/2mv^2
            return (a, p + 2) if self.sub == 'PHY' and L[0].x == '1' and R[0].x == '2' and not R[1].x.startswith('\\pi') else None
        return None if len(R) > 1 and R[0].num and R[1].num else (a, e)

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
            elif i and n.k == 'f' and ns[i - 1].k == 'u':
                out += '\\ '
            elif i and n.k == 'f' and ns[i - 1].k == 'f' and n.sp and (n.num or x.startswith(('\\int', '\\sum')) or (len(n.x) > 1 and len(ns[i - 1].x) > 1)):
                out += '\\;' if n.num and ns[i - 1].num else '\\,'
            elif n.k == 'i' and i and ns[i - 1].k == 'f':
                out += '\\,'
            elif n.k == 'u' and x[0] == '^' and '^{' in ns[i - 1].x:
                out += '\\,{}'                                    # 10^-4 °C
            elif n.k == 'u' and x[0] not in '^/':
                out += '\\ ' if n.sp else '\\,'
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
        def one(k, slash=False):
            t = self.tok(k); n = self.tok(k + 1); name = t.v
            if name == 'deg' and n.v == 'C' and n.sp:
                name, k, n = 'degC', k + 1, self.tok(k + 2)
            elif t.k != 'id' or self.article(k) or not (t.v in self.units or self.sub == 'PHY' and t.v in GLUED and (n.v == '^' and not n.sp or t.v == 'kWh') or slash and t.v == 'c' and n.v == '^' and self.tok(k - 2).v.endswith('eV') or t.v in COUNTED and (slash or n.v == '/' and not n.sp and not self.tok(k + 2).sp and (self.tok(k + 2).v in self.units or self.tok(k + 2).v in COUNTED))):
                return None
            e, q = '', k + 1
            if self.tok(q).v == '^' and not self.tok(q).sp:
                q += 1; sg = ''
                if self.tok(q).v == '-' and not self.tok(q).sp:
                    sg = '-'; q += 1
                if self.tok(q).k != 'num' or self.tok(q).sp:
                    return None
                e = sg + self.tok(q).v; q += 1
            return name, e, q

        def more(k):
            """a further unit after a space: with an exponent, long, or followed by the end or by one more unit"""
            r = one(k)
            if r is None or not self.tok(k).sp:
                return None
            return r if r[1] or len(r[0]) > 1 or self.ends(r[2]) or more(r[2]) or self.tok(r[2]).v == '/' and one(r[2] + 1, True) else None
        out, r, j = [], one(i), ''
        if r is None:
            return None
        while r:
            out.append((r[0], r[1], j)); k = r[2]; n = self.tok(k)
            if n.v == '/' and not n.sp and not self.tok(k + 1).sp and one(k + 1, True):
                j, r = '/', one(k + 1, True); continue
            if n.v == '/' and not n.sp and self.tok(k + 1).v == '(' and not self.tok(k + 1).sp and self.tok(k + 1).m > 0:   # J/(kg K)
                g = self.units_at(k + 2)
                if g and g[1] == self.tok(k + 1).m:
                    return out + [(u, e, '/(' if not q else c) for q, (u, e, c) in enumerate(g[0])] + [('', '', ')')], g[1] + 1
                break
            if n.v == '.' and not n.sp and not self.tok(k + 1).sp and one(k + 1):
                j, r = '.', one(k + 1); continue
            j, r = ' ', (more(k) if self.sub != 'MAT' else None)
        return out, k

    def ends(self, q):
        """token q can't belong to the product in front of it"""
        t, n = self.tok(q), self.tok(q + 1)
        if t.k != 'ch':
            return t.k != 'id' or self.word(q) or t.v in ('x', 'X') and t.sp != '' and n.sp != ''
        if t.v == '.':
            return n.sp != '' or n.k not in ('id', 'num')
        if t.v in '-*/':
            return n.k == 'num' or t.v == '-' and t.sp == n.sp
        return t.v in ',;:)]}=+|?<>"&%' or t.v == '(' and t.sp != '' and (not self.mathgroup(q) or self.remark(q) or self.label(q))

    def symbol(self, v):
        """the letter v stands in this text as a quantity of its own"""
        return any(t.k == 'id' and t.v == v and self.tok(i - 1).k != 'num' and not self.article(i) and self.tok(i - 1).v not in ('/', ' ') for i, t in enumerate(self.t))

    def value(self, i, out, inside):
        """the unit behind a value at token i -> (tex, next token) or None: 20 m/s, 4.25/(…) m/s, 300 k^ N/C, sqrt(2) V"""
        t, p, before = self.tok(i), out[-1], [o for o in out if o.k in 'fu']; number = p.num or numeric(p.x)
        if t.v == 'deg':
            c = self.tok(i + 1); r = self.units_at(i) if c.v == 'C' and c.sp else None
            return ((self.utex(r[0]), r[1]) if r else ('^{\\circ}', i + 1)) if number else None
        if t.v == 'sec' and self.sub == 'MAT' and p.num and t.sp and (self.tok(i + 1).k in ('end', 'arrow') or self.tok(i + 1).v in (',', '.', ';', ')')):
            return '\\text{sec}', i + 1
        r = self.units_at(i)
        if r is None:
            return None
        (u, q), n = r, self.tok(r[1]); one = len(u) == 1 and len(t.v) == 1 and not u[0][1]; end = self.ends(q)
        if one and re.search(r'\(0 ?- ?%s\b' % t.v, self.s):
            return None                                           # a voltmeter of range (0 - V), then (0 - 2 V)
        if n.v in ('_', '^', "'", '(') and not n.sp or len(u) > 1 and u[0][0] == 'eV' and u[1][:3:2] == ('m', '/') and not t.sp:
            return None
        if self.sub == 'MAT':
            if one and t.v != 'm' or len(u) == 1 and t.v in ('s', 'g', 'h') or not number and not (t.sp and (len(t.v) > 1 and t.v not in ('min', 'unit', 'units') or len(u) > 1)) or not end:
                return None
            if not t.sp and t.v == 'm' and len(u) == 1 and (not p.num or not re.search(r'\d\d|\.\d', p.x) or n.v in ('+', '-')):
                return None                                       # 2m + 2, but 35m
        elif p.num:
            if not t.sp and (len(t.v) == 1 and len(u) == 1 and (n.v == '*' and not n.sp or inside and t.v in 'mK' and '.' not in p.x or t.v not in 'VAJNCTWFHKm' or not end or self.symbol(t.v)) or n.v == '/' and self.tok(q + 1).k != 'num'):
                return None
            if not t.sp and n.v == ')' and one and (self.tok(q + 1).k in ('id', 'num') or self.tok(q + 1).v == '(') and not self.tok(q + 1).sp:
                return None                                       # 2(2m)eV: a product
            if one and not end or len(u) > 1 and not end and not self.plausible(u):
                return None
        elif not ((t.sp or number and len(t.v) > 1) and end and (n.v != '/' or self.tok(q + 1).k == 'num') and self.plausible(u)):
            return None
        elif not (number or any(re.search(r'\d', o.x) for o in before) and (p.x.startswith('\\hat') or t.v == 'T' and one and p.x == '\\mu_{0}' or len(t.v) > 1 or len(before) > 1 and before[-2].fn and p.grp is not None)):
            return None
        return self.utex(u), q

    def utex(self, u):
        name = lambda a, first: '' if not a else 'c' if a == 'c' else '^{\\circ}\\text{C}' if a == 'degC' and first else '\\text{%s}' % self.uname(a)
        return ''.join({' ': '\\,', '.': '\\cdot '}.get(j, j) + name(a, not k) + ('^{%s}' % e if e else '') for k, (a, e, j) in enumerate(u))

    @staticmethod
    def plausible(u):
        """a compound of units somebody would write"""
        return len(u) == 1 or any(j[:1] == '/' or e[:1] == '-' for _, e, j in u) or ' '.join(a + ('^' + e if e else '') for a, e, _ in u) in PRODUCT

    def unit(self, i):
        """a unit expression after a number: (html, next token) or None"""
        t = self.tok(i)
        if t.v == 'deg':
            n = self.tok(i + 1)
            if not (n.v == 'C' and n.sp):
                return '°', i + 1
        r = self.units_at(i)
        return r and (''.join(j + self.uname(u) + (f"<sup>{e.replace('-', '−')}</sup>" if e else '') for u, e, j in r[0]), r[1])

    @staticmethod
    def uname(v):
        return UOUT.get(v, 'μ' + v[5:] if v.startswith('micro') else v)

    def run(self):
        out, i, L = [], 0, len(self.t)
        while i < L:
            t = self.tok(i); p = self.tok(i - 1)
            if t.k == 'no':
                i += 1; continue
            if t.k == 'mk':
                out.append(self.gap(t.sp) + '<small>[%s]</small>' % t.v); i = t.m + 1; continue
            if t.k == 'id' and self.alone(i):                      # the unit is J/C; in cm/s
                u = self.unit(i); out.append(self.gap(t.sp) + u[0]); i = u[1]; continue
            if not (t.k == 'id' and self.word(i)) and t.k not in ('q', 've') and not self.hyphen(i) and not self.cross(i) and not (t.v in OPEN and t.k == 'ch' and self.label(i)) and not (t.k == 'ch' and t.v in ',;:.?!%"&') and not (t.k == 'dots') and not (t.k in ('ch',) and t.v in '-/' and not self.starts(i)):
                ns, k = self.nodes(i, L, False)
                while ns and (ns[-1].k in ('o', 's', '*') and ns[-1].x != '\\pm ' or ns[-1].k == 'i'):
                    ns, k = self.back(i, k)
                if ns:
                    one = [n for n in ns if n.x != '\\%']
                    if len(ns) <= 2 and len(one) == 1 and one[0].num and re.fullmatch(r'[\d.]+', one[0].x):
                        out.append(self.gap(t.sp) + ''.join(n.x.replace('\\%', '%') for n in ns)); i = k; continue
                    if len(ns) == 2 and ns[0].num and re.fullmatch(r'[\d.]+', ns[0].x) and ns[1].k == 'u':   # 5 cm: words, never torn apart
                        u = self.unit(i + 1); out.append(self.gap(t.sp) + ns[0].x + ('\u00a0' if self.tok(i + 1).sp and u[0][0] != '°' else '') + u[0]); i = k; continue
                    x = CALL.sub(r'\1\\mathopen{}\\left', TEN.sub(r'{\1\2}', self.tex(ns, False).strip()))
                    out.append(self.gap(t.sp) + '<tex>' + _h.escape(x, quote=False) + '</tex>'); i = k; continue
            if t.v == '(' and t.k == 'ch' and self.label(i):
                out.append(self.gap(t.sp) + '(' + self.tok(i + 1).v + ')'); i += 3; continue
            m = self.hyphen(i)
            if m:
                out.append(self.gap(t.sp) + ''.join(self.tok(q).v for q in range(i, m))); i = m; continue
            out.append(self.gap(t.sp) + self.plain(t, i)); i += 1
        s = ''.join(out)                                          # a full stop or a bracket never slips to another line
        s = re.sub(r'(10\^\{-?\d+\}\}|\d)(?:\\,)?([TNAVm])(?:\\,)?(?=\\hat\{[ijk]\})', r'\1\\ \\text{\2}\\,', s) if self.sub == 'PHY' else s   # 4e-2 T j^
        s = re.sub(r'(=</tex> [a-z][a-z ]{2,40}) - (?=<tex>)', '\\1 − ', s)                                      # L = separation - f_o: a minus
        s = re.sub(r'</tex>([.,;:?!)\]"%’]+)(?=\s|$)', lambda m: '\\text{%s}</tex>' % m.group(1).replace('%', '\\%'), s)
        return re.sub(r'(^|\s)([(\[‘]+)<tex>', lambda m: m.group(1) + '<tex>\\text{%s}' % m.group(2), s)

    def alone(self, i):
        """a compound unit without a value: its unit is J/C, in kg m^2/s"""
        t, p = self.tok(i), self.tok(i - 1); r = self.units_at(i); q = self.tok(i - 2)
        if r is not None and (p.v == 'in' and (q.v == '(' and self.tok(r[1]).v == ')' or q.v in ('is', 'are', 'measured', 'expressed', 'given', 'taken') and self.ends(r[1])) or r[0][0][0] == 'degC' and p.k == 'id' and self.word(i - 1)):
            return True                                           # energy (in J), where x is in m, per deg C
        if r is not None and self.ends(r[1]) and re.search(r"\b[Uu]nits? (?:is|are|being)\s*$", self.s[max(0, t.pos - 24):t.pos]):
            return True                                           # its unit is s
        if r is None or not self.ends(r[1]) or p.k == 'num' or not (p.k == 'end' or p.v == '(' or p.k == 'id' and self.word(i - 1)):
            return False
        u = r[0]
        return self.plausible(u) and (len(u) > 1 or u[0][1] != '') and (len(t.v) > 1 or p.k == 'id' and (u[0][0] in ('m', 'cm', 's') and u[0][1][:1] == '-' or bool(re.search(r'(?<!per )\b[Uu]nits?\b|dimension|\bS\. ?I\.|\bSI\b', self.s[max(0, t.pos - 60):t.pos]))))

    def hyphen(self, i):
        """p-n, n-p-n, I-V, U-tube: letters joined by hyphens are words, not a difference"""
        t, k = self.tok(i), i
        if t.k != 'id' or not t.sp and i or self.sign(i - 1) and i and not self.word(i):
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

    @staticmethod
    def gap(sp):
        return ' ' if sp else ''

    def cross(self, i):
        """x between quantities written as words: mass defect x 931 MeV, h x slope"""
        t, p, n = self.tok(i), self.tok(i - 1), self.tok(i + 1)
        if t.v not in ('x', 'X') or t.k != 'id' or not t.sp or not n.sp:
            return False
        near = lambda q: q.k == 'id' and q.v.lower() in FACTORS
        return near(p) and (near(n) or n.k == 'num' or n.v == '(' or n.k == 'id' and len(n.v) > 4 and n.v not in ('along', 'above', 'below', 'where', 'which', 'between', 'through', 'beyond', 'apart', 'after', 'before')) or near(n) and (p.k in ('id', 'num') or p.v in (')', "'")) and p.v.lower() not in SMALL

    def plain(self, t, i=-1):
        if i > 0 and self.cross(i):
            return '×'
        if t.v == '*' and t.k == 'ch' and (self.tok(i - 1).k in ('id', 'num') or self.tok(i - 1).v in (')', ']', "'")) and (self.tok(i + 1).k in ('id', 'num') or self.tok(i + 1).v in ('(', '[')):
            return ' &times; ' if not t.sp else '&times;'
        if t.v == '^' and t.k == 'ch' and not t.sp and i > 0 and self.tok(i + 1).k == 'num' and not self.tok(i + 1).sp and self.tok(i + 1).v.isdigit():
            self.tok(i + 1).k = 'no'; return '<sup>%s</sup>' % self.tok(i + 1).v      # (amplitude)^2
        if t.v == '-' and t.k == 'ch' and not self.tok(i + 1).sp and (i == 0 or t.sp or self.tok(i - 1).v in ('(', '[', '=', ',')) and (self.tok(i + 1).v == '(' or self.tok(i + 1).k == 'num'):
            return '−'                                            # -(8 nT) k^
        if t.v == '-' and t.k == 'ch' and t.sp and self.tok(i + 1).sp and self.tok(i - 1).v in (')', ']') and (self.tok(i + 1).k == 'num' or self.tok(i + 1).k == 'id' and not self.word(i + 1)):
            return '−'                                            # x_4(bright) - x_2(dark)
        if t.k == 'arrow':
            return {'->': '→', '=>': '⇒', '<=': '≤', '>=': '≥', '!=': '≠', '+/-': '±', '+-': '±', '~=': '≈', '==': '≡', '<=>': '⇔'}.get(t.v, _h.escape(t.v, quote=False))
        if t.v in UOUT and t.v in ('ohm', 'Angstrom', 'kohm', 'Mohm') or t.k == 'id' and re.fullmatch('micro[A-Z]', t.v):
            return self.uname(t.v)
        if t.k == 'id' and t.v == 'deg':
            return '°'
        return _h.escape(t.v, quote=False)


TEN = re.compile(r'(?<![\d.\\A-Za-z])((?:\d[\d.]*\s*)?\\pi\s*|\d[\d.]*\s*)(\\times(?:\{\})?\s*10\^\{[^{}]*\})')                # 3 x 10^8 is never torn over two lines


ONE = re.compile(r'(-? ?)\\frac\{((?:\d*\.?\d*(?:\\,)? ?(?:\\(?:pi|theta|alpha|beta|lambda|phi|omega) ?|[a-zA-Z])?))\}\{(\d+|[a-zA-Z]|\\(?:pi|theta|alpha|beta|lambda|phi|omega) ?)\}')


def slashed(x):
    """a limit or an exponent that is one plain fraction: pi/12, 3/2 in readable letters, not stacked in tiny ones"""
    m = ONE.fullmatch(x.strip())
    return x if not m or not m.group(2) else '%s%s/%s' % (m.group(1).strip(), m.group(2).replace('\\,', '').strip(), m.group(3).strip())


QUANTITY = set('prism radius current voltage resistance area length emf charge mass force field energy capacitance inductance impedance reactance power temperature flux torque moment work momentum'.split())
CALL = re.compile(r"(?<![A-Za-z\\{])([PfgFh](?:\^\{[-\w]+\}|')*)\s*\\left(?=[(\[])")                      # f(pi/3): no gap between a function and its bracket


def html(text, sub='MAT'):
    h = Conv(text or '', sub).run().strip(); own = set(re.findall(r'\b([A-Z]) ?= ?(?:-?[\d/]+ ?|\([\d/]+\) ?)?\[\[', text or ''))
    if len(own) < 2:
        return h
    word = re.compile(rf"\([{''.join(own)}]{{2,3}}\)|\b[{''.join(own)}]{{2,3}}\b")      # "find (QP)" beside P = [[…]], Q = [[…]]: a product of the two matrices, in their letters
    return ''.join(x if x.startswith('<tex') else word.sub(lambda m: f'<tex>{m[0]}</tex>', x) for x in re.split(r'(<tex.*?</tex>)', h, flags=re.S))


# -------------------------------------------------------------------------------------------- nothing lost
_G = {'…': '...', '≈': '~=', '⇔': '<=>', 'Ω': 'ohm', 'Å': 'angstrom', '°': 'deg', 'μ': 'micro', '→': '->', '⇒': '=>', '≤': '<=', '≥': '>=', '≠': '!=', '±': '+/-', '−': '-'}


def bag(s, vault):
    """letters, digits and signs as a sorted list; what the two notations write differently is mapped to one form"""
    if vault:
        s = re.sub(r'(?<![\d.])1e([+-]?\d+)', r'10^\1', s); s = re.sub(r'(\d)e\+?(-?\d+)', r'\1x10^\2', s); s = re.sub(r'(?<![A-Za-z])(vec|sqrt(?=[(\[])|cbrt|bar|hat)(?=[(\[])', lambda m: {'vec': '⃗', 'sqrt': '√', 'cbrt': '3√', 'bar': '¯', 'hat': '^'}[m.group(1)], s)
        s = s.replace('det[[', '⊞').replace('[[', '⊞').replace('microm', 'micrometre'); s = re.sub(r'\bAng\b', 'angstrom', s); s = re.sub(r'(?<=\d)( ?)u([AFms])\b', r'\1micro\2', s)
        s = s.replace('+-', '+/-').replace('½', '12').replace('¼', '14').replace('¾', '34').replace('…', '...').replace('==', '≡').replace('=/=', '!=').replace('micrometre', 'microm')
        s = re.sub(r'\beps(?=\b|\d|_)', 'epsilon', s)
    else:
        s = re.sub(r'<sup>(.*?)</sup>', r'^\1', s).replace('&times;', ' '); s = _h.unescape(re.sub(r'</?(?:tex|small)>', '', s)).replace('×', 'x').replace('½', '12').replace('‘', "'").replace('’', "'")
        s = re.sub(r'\\rule(?:\[[^]]*\])?\{0pt\}\{[^}]*\}|\\hspace\{[^}]*\}|\\(?:limits|mathrm|mathopen)|\\(?:Big|bigg)(?=\])', ' ', s)
        s = re.sub(r'\\begin\{[bv]matrix\}', '⊞', s); s = re.sub(r'\\begin\{cases\}|\\end\{\w+\}|\[2pt\]|\\\\', ' ', s); s = s.replace('\\sqrt[3]', '3√').replace('\\sqrt', '√').replace('\\overrightarrow', '⃗').replace('\\vec', '⃗').replace('\\hat', '^').replace('\\overline', '¯')
        s = s.replace('\\times{}', ' '); s = re.sub(r'\\text\{([^{}]*)\}', r'\1', s)
        for a, b in (('\\notin', 'notin'), ('\\perp', 'perp'), ('\\Leftrightarrow', '<=>'), ('\\Rightarrow', '=>'), ('\\to ', '->'), ('\\neq', '!='), ('\\le ', '<='), ('\\ge ', '>='), ('\\approx', '~='), ('\\equiv', '≡'), ('\\pm', '+/-'), ('\\times', 'x'), ('\\cdot', '.'), ('\\div', '÷'), ('\\ldots', '...'), ('\\infty', 'inf'), ('\\in ', 'in'), ('\\cup', 'U'), ('\\cap', 'n'), ('\\bmod', 'mod'),
                     ('\\langle', '<'), ('\\rangle', '>'), ('\\mid', '|'), ('\\Big|', '|'), ('\\varnothing', '∅'), ('\\circ', '°'), ('\\int', 'int'), ('\\oint', 'oint'), ('\\lim', 'lim'), ('\\sum', 'sum'), ('\\varepsilon', 'epsilon')):
            s = s.replace(a, b)
        s = re.sub(r'\\(?:left|right|dfrac|tfrac|frac|text|operatorname)|\\[,;! ]', ' ', s); s = re.sub(r'\\([A-Za-z]+)', r'\1', s).replace('\\%', '%')
        for a, b in _G.items():
            s = s.replace(a, b)
    s = s.lower().replace('angstrom', 'å').replace('→', '->')
    s = re.sub(r'[\s{}()\[\]\\&,;^_*./°]|deg|ohm', '', s.replace('Ω', '')); return s


def check(text, sub='MAT'):
    import collections
    a = collections.Counter(bag(norm(text, sub).replace('×', 'x'), True).replace('⊞', '')); b = collections.Counter(bag(html(text, sub), False).replace('⊞', ''))
    return [(c, n) for c, n in sorted((a - b).items())] + [(c, -n) for c, n in sorted((b - a).items())]


if __name__ == '__main__':
    for line in sys.argv[2:]:
        print(html(line, sys.argv[1])); print('   ', check(line, sys.argv[1]))
