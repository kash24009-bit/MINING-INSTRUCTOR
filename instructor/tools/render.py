"""Paper renderer: Markdown -> PDF through pandoc and xelatex (Setup 8, 11 Dec 2026).

Method (written into STATUS):
  pandoc <md> -s -o <tex>  (A4, 2 cm margins, TeX Gyre Termes, mhchem for chemistry)
  xelatex <tex>            (the log is read: any "Missing character" fails the gate)
  pdftotext <pdf>          (gate check 10 and 11 read this text)

`latex_of(text, sub)` turns the vaults' linear notation into Markdown with $...$ maths,
symbol by symbol and never rewording: vec(E) -> E with an arrow, sqrt(2) -> a root,
i^ -> i with a hat, 3e7 -> 3 x 10^7, x^2, x_1, Greek names, 30 deg -> 30 degrees, ohm,
<= and >=, and for Chemistry -> and -[cond]-> arrows and formulae such as H2SO4 (mhchem).
`skeleton(text)` maps both the vault's text and the PDF's text to the same letters and
digits, so check 11 can prove the paper says what the vault says.
"""
import os, re, subprocess, unicodedata, pathlib, shutil, tempfile, sys

REPO = pathlib.Path(__file__).resolve().parents[2]

GREEK = ['alpha', 'beta', 'gamma', 'Gamma', 'delta', 'Delta', 'epsilon', 'eta', 'theta',
         'Theta', 'kappa', 'lambda', 'Lambda', 'mu', 'nu', 'xi', 'pi', 'rho', 'sigma',
         'Sigma', 'tau', 'phi', 'Phi', 'chi', 'psi', 'Psi', 'omega', 'Omega']
GRE = r'(?<![\\A-Za-z])(' + '|'.join(GREEK) + r')(?![A-Za-z])'
CHE_NAUGHT = r'\b([EGHS]|Lambda)0(?=[_( ]|$)'
M1, M2 = '\x01', '\x02'           # open / close a maths run inside the working string


def _bal(s, i):
    """index just after the ')' that closes the '(' at s[i]"""
    d = 0
    for j in range(i, len(s)):
        d += {'(': 1, ')': -1}.get(s[j], 0)
        if d == 0:
            return j + 1
    return -1


def _inner(s):
    """linear text inside vec(...) or sqrt(...) -> pure maths"""
    s = re.sub(r'\b(eps0|epsilon0)\b', r'\\varepsilon_0', s)
    s = re.sub(r'\bmu0\b', r'\\mu_0', s)
    s = re.sub(GRE, lambda m: '\\' + ('varepsilon' if m.group(1) == 'epsilon' else m.group(1)) + ' ', s)
    s = re.sub(r'\b(\d+(?:\.\d+)?)e([+-]?\d+)\b', r'\1\\times 10^{\2}', s)
    s = re.sub(r'\b([ijk])\^', r'\\hat{\1}', s)
    s = re.sub(r'\^(\([^()]*\)|[+-]?\d+(?:\.\d+)?[+-]?|[+-]|[A-Za-z]+)', lambda m: '^{' + m.group(1).strip('()') + '}', s)
    s = re.sub(r'_(\([^()]*\)|[A-Za-z0-9]+)', lambda m: '_{' + m.group(1).strip('()') + '}', s)
    s = re.sub(r'(?<=\d)\*(?=\d)', r'\\times ', s)
    s = s.replace('*', ' ')
    return s


_STASH = []


def _cond(c):
    """a condition printed over an arrow: formulae through mhchem, anything else as plain text"""
    if re.fullmatch(r'[A-Za-z0-9 ().,+/-]+', c):
        return r'\ce{%s}' % c
    return r'\text{%s}' % _esc(c)


def _math(s):
    """stash a maths run behind one private-use character, so later steps never touch it"""
    _STASH.append(s)
    return M1 + chr(0xE000 + len(_STASH) - 1) + M2


def _unstash(s):
    while re.search('[\ue000-\uf8ff]', s):
        s = re.sub('[\ue000-\uf8ff]', lambda m: _STASH[ord(m.group(0)) - 0xE000], s)
    return s


def latex_of(text, sub='PHY'):
    _STASH.clear()
    s = text
    if sub == 'CHE':   # E0, G0, H0, S0, Lambda0: the standard-state degree sign (Physics E0 is an amplitude)
        s = re.sub(CHE_NAUGHT, lambda m: _math('%s^\\circ' % ('\\Lambda' if m.group(1) == 'Lambda' else m.group(1))), s)
    # 1. vec(...) and sqrt(...), innermost content converted as maths
    for name, cmd in (('vec', r'\vec{%s}'), ('sqrt', r'\sqrt{%s}')):
        while True:
            m = re.search(r'\b%s\(' % name, s)
            if not m:
                break
            j = _bal(s, m.end() - 1)
            if j < 0:
                break
            inner = s[m.end():j - 1]
            body = _inner(inner)
            if name == 'vec' and len(re.sub(r'[\\{}_^ ]|[a-z]+(?=\{)', '', body)) > 2:
                cmd = r'\overrightarrow{%s}'
            elif name == 'vec':
                cmd = r'\vec{%s}'
            s = s[:m.start()] + _math(cmd % body) + s[j:]
    # 2. chemistry: arrows with conditions, plain arrows, formulae
    if sub == 'CHE':
        s = re.sub(r'-\[([^\]]*)\]->', lambda m: _math(r'\xrightarrow{%s}' % _cond(m.group(1))), s)
        s = re.sub(r'<=>', lambda m: _math(r'\rightleftharpoons'), s)
        s = re.sub(r'(?<![<\-])->', lambda m: _math(r'\rightarrow'), s)
        s = re.sub(r'(?<![\w\x01\\])(\d*(?:\(?[A-Z][a-z]?\d*\)?\d*){1,24})(?!\w)',
                   lambda m: _math(r'\ce{%s}' % m.group(1)) if re.search(r'[A-Za-z)]\d', m.group(1).lstrip('0123456789')) else m.group(1), s)
    else:
        s = re.sub(r'(?<![<\-])->', lambda m: _math(r'\rightarrow'), s)
    # 3. constants and units with a symbol of their own
    s = re.sub(r'\b(eps0|epsilon0)\b', lambda m: _math(r'\varepsilon_0'), s)
    s = re.sub(r'\bmu0\b', lambda m: _math(r'\mu_0'), s)
    s = re.sub(r'\bmicro(?=[A-Za-z])', lambda m: _math(r'\mu'), s)
    s = re.sub(r'(?<=[\d)\s])\s*deg\b', lambda m: _math(r'^\circ'), s)
    s = re.sub(r'\bohm\b', lambda m: _math(r'\Omega'), s)
    s = re.sub(r'!=', lambda m: _math(r'\ne'), s)
    s = re.sub(r'<=', lambda m: _math(r'\le'), s)
    s = re.sub(r'>=', lambda m: _math(r'\ge'), s)
    # 4. powers of ten, hats, Greek names
    s = re.sub(r'\b(\d+(?:\.\d+)?)e([+-]?\d+)\b', lambda m: m.group(1) + _math(r'\times 10^{%s}' % m.group(2)), s)
    s = re.sub(r'\b([ijk])\^(?![\w(+-])', lambda m: _math(r'\hat{%s}' % m.group(1)), s)
    s = re.sub(GRE, lambda m: _math('\\' + ('varepsilon' if m.group(1) == 'epsilon' else m.group(1))), s)
    # 5. superscripts and subscripts (the base stays upright text)
    s = re.sub(r'(?<=[\w)\]' + M2 + r'])\^(\([^()]*\)|[+-]?\d+(?:\.\d+)?[+-]?|[+-]|[A-Za-z]+)',
               lambda m: _math('^{%s}' % _inner(m.group(1).strip('()'))), s)
    # "A_1B_1" (the points A1 and B1) is A sub 1, B sub 1: a digit subscript stops before a capital
    # that carries its own subscript
    s = re.sub(r'(?<=[\w)' + M2 + r'])_(\([^()]*\)|\d+/\d+|\d+(?=[A-Z][A-Za-z]*_)|[A-Za-z0-9]+)',
               lambda m: _math('_{%s}' % _inner(m.group(1).strip('()'))), s)
    # 6. multiplication signs: digit*digit is a times sign, otherwise juxtaposition
    s = re.sub(r'(?<=\d)\*(?=\d)', lambda m: _math(r'\times'), s)
    s = re.sub(r'(?<=\d)\*', '', s)
    s = re.sub(r'\*', ' ', s)
    # 7. join neighbouring maths runs, escape the plain text between them
    s = re.sub(M2 + r'(\s?)' + M1, lambda m: '\\ ' if m.group(1) else '', s)
    s = _unstash(s)
    s = s.replace(M1 + M1, M1).replace(M2 + M2, M2)
    out, pos = [], 0
    for m in re.finditer(M1 + '(.*?)' + M2, s, re.S):
        if m.start() < pos:
            continue
        out.append(_esc(s[pos:m.start()]))
        # pandoc reads no maths when a closing $ is followed by a digit ("3$\times$0.4"):
        # the number right after a maths run goes inside it
        tail = re.match(r'[0-9][0-9.]*', s[m.end():])
        t = tail.group(0) if tail else ''
        out.append('$' + _unstash(m.group(1)).strip() + t + '$')
        pos = m.end() + len(t)
    out.append(_esc(s[pos:]))
    r = ''.join(out)
    r = re.sub(r'(\S)\$\^', r'\1$^', r)
    return r


def _esc(t):
    t = t.replace('\\', r'\textbackslash{}')
    for ch in '#$%&_^{}~*`':
        t = t.replace(ch, '\\' + ch)
    t = t.replace('<', r'\<').replace('>', r'\>').replace('[', r'\[').replace(']', r'\]')
    return t


def opt_label(lbl):
    """'(A)' at a line start would become a list in pandoc: escape it"""
    return '\\(' + lbl + ')'


# ---------------------------------------------------------------- PDF
HEADER = r"""
\usepackage[version=4]{mhchem}
\usepackage{graphicx}
\usepackage{fancyhdr}
\pagestyle{fancy}\fancyhf{}\renewcommand{\headrulewidth}{0pt}
\fancyfoot[C]{\small\thepage}
\setlength{\parskip}{4pt}
\setlength{\parindent}{0pt}
\raggedbottom
"""


def render(md_path, keep_tex=False):
    """md -> pdf beside it. Returns (pdf_path, problems) where problems lists missing glyphs."""
    md = pathlib.Path(md_path).resolve()
    pdf = md.with_suffix('.pdf')
    with tempfile.TemporaryDirectory() as td:
        hdr = pathlib.Path(td, 'h.tex')
        hdr.write_text(HEADER)
        tex = pathlib.Path(td, 'p.tex')
        subprocess.run(['pandoc', str(md), '-s', '-o', str(tex), '--resource-path', str(md.parent) + ':' + str(pathlib.Path.cwd()),
                        '-V', 'geometry:a4paper,margin=2cm', '-V', 'mainfont=TeX Gyre Termes',
                        '-V', 'mathfont=TeX Gyre Termes Math', '-V', 'fontsize=11pt',
                        '-H', str(hdr), '--pdf-engine=xelatex'], check=True)
        env = dict(os.environ, TEXINPUTS='%s//:%s//:' % (REPO, md.parent))
        for _ in range(2):
            p = subprocess.run(['xelatex', '-interaction=nonstopmode', '-halt-on-error', 'p.tex'],
                               cwd=td, capture_output=True, text=True, env=env)
        log = pathlib.Path(td, 'p.log').read_text(errors='replace')
        if p.returncode != 0 or not pathlib.Path(td, 'p.pdf').exists():
            raise RuntimeError('xelatex failed on %s:\n%s' % (md, log[-3000:]))
        problems = sorted(set(re.findall(r'Missing character: There is no (.*?) in font', log)))
        shutil.copy(pathlib.Path(td, 'p.pdf'), pdf)
        if keep_tex:
            shutil.copy(tex, md.with_suffix('.tex'))
    return pdf, problems


def pdf_text(pdf):
    t = subprocess.run(['pdftotext', '-enc', 'UTF-8', str(pdf), '-'], capture_output=True, text=True, check=True).stdout
    return '\n'.join(l for l in t.splitlines() if not re.fullmatch(r'\s*\d+\s*', l))


# ---------------------------------------------------------------- comparison (gate check 11)
UGREEK = dict(zip('αβγΓδΔεϵηθΘκλΛμνξπρσΣτφϕΦχψΨωΩ',
                  ['alpha', 'beta', 'gamma', 'gamma', 'delta', 'delta', 'eps', 'eps', 'eta', 'theta', 'theta', 'kappa',
                   'lambda', 'lambda', 'mu', 'nu', 'xi', 'pi', 'rho', 'sigma', 'sigma', 'tau', 'phi', 'phi', 'phi', 'chi',
                   'psi', 'psi', 'omega', 'omega']))
MATH_ALNUM = {}
for base, start in ((ord('A'), 0x1D434), (ord('a'), 0x1D44E)):
    for k in range(26):
        MATH_ALNUM[chr(start + k)] = chr(base + k)
MATH_ALNUM['\u210E'] = 'h'


def skeleton(t, vault=False, sub='PHY'):
    if vault:
        t = re.sub(r'\[(graph|figure|diagram|table|circuit)[^\]]*\]', '', t)
        if sub == 'CHE':
            t = re.sub(CHE_NAUGHT, r'\1', t)
        t = re.sub(r'\b(\d+(?:\.\d+)?)e([+-]?\d+)\b', r'\1 10 \2', t)
        t = re.sub(r'\b(vec|sqrt)\(', '(', t)
        t = re.sub(r'\bdeg\b', '', t)
        t = re.sub(r'\bohm\b', 'omega', t)
        t = re.sub(r'\bmicro', 'mu', t)
        t = re.sub(r'\b(eps0|epsilon0)\b', 'eps0', t)
        t = re.sub(r'\bepsilon\b', 'eps', t)
        t = t.replace('->', '')
        t = re.sub(r'-\[([^\]]*)\]', r'\1', t)
    else:
        t = ''.join(MATH_ALNUM.get(c, c) for c in t)
        t = ''.join(UGREEK.get(c, c) for c in t)
        t = t.replace('ı', 'i').replace('ȷ', 'j').replace('Ω', 'omega')
        t = unicodedata.normalize('NFKD', t)
        t = ''.join(c for c in t if not unicodedata.combining(c))
        t = ''.join(UGREEK.get(c, c) for c in t)
    t = t.lower()
    return re.sub(r'[^a-z0-9]', '', t)


if __name__ == '__main__':
    for a in sys.argv[1:]:
        pdf, probs = render(a)
        print(pdf, 'missing glyphs:' if probs else 'clean', ' '.join(probs))
