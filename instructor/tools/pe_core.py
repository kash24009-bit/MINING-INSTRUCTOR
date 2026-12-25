"""pe_core.py - PE (048) questions as whole printed questions, for the 2027 bank, prediction papers and mocks (MI-00 D17, D18).
A question is printed as the board's own picture (crops_pe.py); its answer is the scheme's lines from the vault, the mine's own
reading notes taken out. Topics, levels and weights are forecast_pe.py's."""
import collections, csv, html, json, math, os, re, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..', '..')); sys.path.insert(0, HERE)
import vaults_pe_eng, forecast_pe as FP, scheme_text, sheet  # noqa: E402,F401
from milib import Vault  # noqa: E402
from sheet import esc  # noqa: E402
F = FP.F; V = Vault('PHE'); SEC = FP.SEC; CROPS = os.path.join(ROOT, 'work', 'crops', 'PHE'); C = json.load(open(os.path.join(CROPS, 'crops.json')))
MOCKS = {'1': '2026-75', '2': '2026C-757', '3': '2025-75'}          # the three newest whole board papers (she ordered three mocks)
WGT = dict(MAIN=1.0, COMPT=.35, SQP=.1); num = FP.num
P, TT = FP.load(); FC = {t['topic_id']: t for t in csv.DictReader(open(os.path.join(ROOT, 'instructor/predictions/2027/pe-topics.csv'), encoding='utf-8'))}
UNITS = {t['chapter']: t['chapter_name'] for t in FC.values()}; ROMAN = dict(zip(sorted(UNITS), 'I II III IV V VI VII VIII IX X'.split()))
LEVEL = {t: r['level'] for t, r in FC.items()}
# slips in the board's own scheme, checked against the paper by the audit of 15 Dec 2026 (build_pe_pack.py keeps the full list)
_src = open(os.path.join(HERE, 'build_pe_pack.py'), encoding='utf-8').read(); _g = {}
exec(_src[_src.index('AUDIT = {'):_src.index('\n}\n', _src.index('AUDIT = {')) + 2], _g); AUDIT = _g['AUDIT']
clean = scheme_text.strip
# notes of the second look (26 Dec 2026) on scheme answers that are wrong, debatable or thin; the secret ones belong to papers and mocks
NOTES = {}
for _f in ('notes-PE.csv', 'SECRET-notes-PE.csv'):
    _f = os.path.join(ROOT, 'instructor/packs/checks-pe-english', _f)
    if os.path.exists(_f):
        for _r in csv.DictReader(open(_f, encoding='utf-8')):
            if _r.get('verdict', 'confirmed') == 'confirmed' and _r['note'].strip(): NOTES[_r['instance'].strip()] = _r['note'].strip()
def wrong_letter(r):
    """the scheme's letter and its words disagree: its letter is printed alone, the note below says which answer to learn"""
    return bool(re.search(r'scheme (slip|prints)|instead of|in the paper', (NOTES.get(r['instance_id'], '') + ' ' + AUDIT.get(r['instance_id'], '')), re.I))
def note_of(rows):
    """what is printed under an answer when its scheme has a slip: the second look's words, else the audit's"""
    out = [(r, NOTES.get(r['instance_id']) or (slip_text(AUDIT[r['instance_id']]) if r['instance_id'] in AUDIT else '')) for r in rows]; out = [(r, t) for r, t in out if t]
    return ' '.join((f"({r['part']}) " if len(rows) > 1 and r['part'] and not r['part'].startswith('d') and not t.startswith('(') else '') + t for r, t in out)

class Q:
    """one printed question: every part and side of it, without the part for visually impaired candidates"""
    def __init__(s, pid, no, rows):
        s.pid, s.no, s.rows = pid, no, rows; s.sec = rows[0]['section']; s.marks = SEC[s.sec][0]; s.uid = f'{pid}-Q{int(no):02d}'; s.year = int(rows[0]['year'])
        s.kind = 'SQP' if rows[0]['exam'] == 'SQP' else rows[0]['exam']; s.parts = P[pid]['q'][no]['parts']; s.type = rows[0]['q_type']
        s.xi = any(r['chapter'] == 'X11' for r in rows); s.fig = any(r['has_figure'] == 'y' for r in rows); s.crop = C.get(s.uid)
        e = collections.Counter()
        for q, v in FP.one_question('pe', dict(year=s.year, q={'1': P[pid]['q'][no]}), 1).items(): e[q] += v
        s.top = e; s.topic = max(sorted(e), key=lambda t: e[t]) if e else None; s.unit = TT[s.topic][0] if s.topic else None
        s.share = SEC[s.sec][2] / SEC[s.sec][1]             # any 5 of 6, any 3 of 4
        s.slip = next((AUDIT[r['instance_id']] for r in rows if r['instance_id'] in AUDIT), None)
        s.text = ' '.join(r['stem'] + ' ' + r['options'] for r in rows)
        code = {'2026C-757': '75/7', '2025C-75S': '75/S', '2024C-75S': '75/S'}.get(pid, '75'); s.src = f'Sample paper 2026-27 · Q{no}' if s.kind == 'SQP' else f"{'Compartment' if s.kind == 'COMPT' else 'Board'} {s.year} · {code} · Q{no}"
        s.instance = rows[0]['instance_id']
    def unitmarks(s):
        u = collections.Counter()
        for t, v in s.top.items(): u[TT[t][0]] += v * s.share
        return u
    def levelmarks(s):
        u = collections.Counter()
        for t, v in s.top.items(): u[LEVEL[t]] += v * s.share
        return u
    def sides(s):
        return [x for x in ('', 'A', 'B') if any(r['side'] == x for r in s.rows)]
    def total(s):
        """the scheme's marks, the better-paid reading of a choice once"""
        f = lambda x: sum(num(st['marks']) or 0 for r in s.rows if r['side'] == x for st in V.steps[r['instance_id']])
        return f('') + max(f('A'), f('B'))

def questions():
    g = collections.OrderedDict()
    for r in V.I:
        if r['year'] != '2022' and r['vi_alt'] != 'y': g.setdefault((r['paper_id'], r['q_no']), []).append(r)
    return [Q(p, n, rs) for (p, n), rs in g.items()]
QS = questions(); BY = {q.uid: q for q in QS}

def grams(t):
    t = re.sub(r'\d+', '#', re.sub(r'\s+', ' ', re.sub(r'[^a-z0-9 ]+', ' ', re.sub(r'\[[^\]]*\]|\(sic[^)]*\)', ' ', t.lower())))).strip(); t = f' {t} '
    return collections.Counter(t[i:i + n] for n in (3, 4, 5) for i in range(len(t) - n + 1))
def _sims(texts):                                          # numbers blanked, letter groups of 3 to 5 compared, rare groups weigh more
    G = [grams(t) for t in texts]; df = collections.Counter(k for g in G for k in g); ix = {k: i for i, k in enumerate(df)}; M = np.zeros((len(G), len(ix)), np.float32)
    for i, g in enumerate(G):
        for k, c in g.items(): M[i, ix[k]] = (1 + math.log(c)) * (math.log((1 + len(G)) / (1 + df[k])) + 1)
    M /= np.linalg.norm(M, axis=1, keepdims=True); return M @ M.T
POS = {q.uid: i for i, q in enumerate(QS)}; SAME = .72
_bare = lambda t: re.sub(r'Given below are.*?(?=Assertion|Column|List)|In the context of.*$|Read both.*?(?=Assertion)|Assertion \(A\)|Reason \(R\)|Which (one )?of the following( statements?)?|based on the above.*?questions ?:?|Match .*?:|Choose the correct option.*$|Identify the asana', ' ', t, flags=re.I)
_R = [(i, _bare(r['stem'])) for i, q in enumerate(QS) for r in q.rows]; _S = _sims([t for _, t in _R]); _of = np.array([i for i, _ in _R]); PART = np.zeros((len(QS), len(QS)), np.float32)
np.maximum.at(PART, (_of[:, None].repeat(len(_R), 1), _of[None, :].repeat(len(_R), 0)), _S)      # the two closest parts of two questions: does one ask what the other asks?
SIM, STEM = _sims([q.text for q in QS]), _sims([' '.join(r['stem'] for r in q.rows) for q in QS])
sim = lambda a, b: float(SIM[POS[a.uid], POS[b.uid]])       # the whole question, options too: is it the same question?
def wording(q):
    """years in which the board (main or compartment) printed almost the same wording"""
    return sorted({x.year for x in QS if x.kind != 'SQP' and STEM[POS[q.uid], POS[x.uid]] >= SAME})

WEIGHT = {s: collections.Counter() for s in SEC}            # section -> topic -> marks it has carried there, weighed as the forecast weighs
for q in QS:
    for t, v in q.top.items(): WEIGHT[q.sec][t] += v * q.share * WGT[q.kind]

# ---------------------------------------------------------------- printing
_W = collections.defaultdict(int)
for u, c in C.items(): _W[u.rsplit('-Q', 1)[0]] = max(_W[u.rsplit('-Q', 1)[0]], c['w'])
WHOLE = 236                                                # mm: up to this height a question stands whole on one page
def tall(q, full=163.0): return q.crop['h'] * full / _W[q.pid] >= WHOLE
def picture(q, full=163.0):
    """the board's own print; a tall one is cut at its white rows so that it can run over a page end"""
    from PIL import Image
    k = full / _W[q.pid]; im = Image.open(os.path.join(CROPS, q.crop['file'])).convert('L'); H = im.height; mm = lambda px: px * k
    if mm(H) < WHOLE: return f'<div class="crop">{sheet.img(os.path.join(CROPS, q.crop["file"]), f"{im.width * k:.1f}mm")}</div>'
    ik = np.asarray(im) < 170; r = ik.any(axis=1); left = int(np.argmax(ik.any(axis=0))); cuts, y, last = [0], 0, 0
    while y < H:
        if not r[y]:
            z = y
            while z < H and not r[z]: z += 1
            if z - y >= 9 and z < H and int(np.argmax(ik[z:z + 12].any(axis=0))) <= left + 18 and mm((y + z) // 2 - last) >= 22 and mm(H - y) > 14: last = (y + z) // 2; cuts.append(last)
            y = z
        else: y += 1
    cuts.append(H); out = []; d = os.path.join(CROPS, 'cut'); os.makedirs(d, exist_ok=True)
    for i, (a, b) in enumerate(zip(cuts, cuts[1:])):
        f = os.path.join(d, f'{q.uid}-{i}.png'); im.crop((0, a, im.width, b)).quantize(16).save(f, optimize=True); out.append(sheet.img(f, f'{im.width * k:.1f}mm', 'cut'))
    return f'<div class="crop">{"".join(out)}</div>'
PCSS = '<style>.sec{break-inside:avoid}.ans .note{break-before:avoid}.q .crop{margin-bottom:1.4mm}.q>.qn:has(+.crop){top:-.8mm}.q .crop img.cut{margin:0;break-inside:avoid}.q .crop{margin-right:-13mm}.q .crop img{max-width:none}.ans{margin:0 0 3.4mm}.ans .hd{break-after:avoid;font-family:Inter,sans-serif;font-size:9.6pt;margin-bottom:.6mm}.ans .hd .src{display:inline;margin-left:2mm}.part{font-weight:bold}.acc{font-size:9.6pt;color:#333;margin:.4mm 0 .6mm 0}.oneline{break-inside:avoid}.acc,.slip{break-before:avoid;break-inside:avoid}.two{display:grid;gap:0 4mm}.two+.two{border-top:.15mm solid #e3e3e3;margin-top:.5mm;padding-top:.5mm}</style>'

_opt = lambda t: {m[1].upper(): m[2].strip() for o in t.split('|') for m in [re.match(r'\s*\(?([A-Da-d])\)\s*(.*)', o.strip())] if m}
ARSET = {}                                                  # the four options of the assertion-reason questions, printed once a paper; their order differs from paper to paper
for _r in V.I:
    _m = re.search(r'ARSET=([^;]*)', _r['extra'] or '')
    if _r['q_type'] == 'AR' and _m: ARSET.setdefault(_r['paper_id'], _opt(_m[1]))
def options(r):
    """a question's printed options; an assertion-reason question has its paper's set, the sample paper's second one its own order"""
    o = _opt(r['options'])
    if o or r['q_type'] != 'AR': return o
    m = re.search(r"in another order than Q\d+'s ARSET: (.*?); options run", r['note'] or '')
    if m: return {a.upper(): re.sub(r'^A\) is', '(A) is', re.sub(r'\s*\[[^\]]*\]', '', b)).strip() for a, b in re.findall(r'\(([a-d])\) (.*?)(?= \([a-d]\) |$)', m[1])}
    return ARSET.get(r['paper_id'], {})
def half(x): return {.25: '¼', .75: '¾', .5: '½', 1.5: '1½', 2.5: '2½'}.get(x, f'{x:g}')
KIND = dict(point='point', definition='definition', procedure='procedure', reason='reason', formula='formula', result='result', diagram='drawing', fixture='fixture', other='part', key='answer')
def asked(r):
    """the words of one demand of a question the mine split into parts: 'What is speed ?'"""
    t = re.sub(r'\([^()]*\)', ' ', r['stem']); return re.sub(r'\s+', ' ', t).strip()
def slip_text(t):
    """the audit's note on a slip of the scheme, without its marks and its references to the mine"""
    t = re.sub(r"\s*\((?:settles the )?miners' Q-\d+\)|[*⚠◇]|\bofficial |Queued in the vault as Q-\d+\. |Found by this audit[^.]*\(ER-[^)]*\)\. |Found by this audit and now recorded in the vault[^.]*\. ", '', t)
    t = re.sub(r"\s*\(settles the[^)]*\)", '', t); return re.sub(r'\s+', ' ', re.sub(r'^\s*Note:\s*', '', t)).strip()
def joined(st):
    out = []
    for s in st:
        if out and re.search(r'second 0?\.5 of the same line', s['step_text']): out[-1] = dict(out[-1], marks=f"{num(out[-1]['marks']) + num(s['marks']):g}")
        else: out.append(s)
    return out
def grid(t):
    """a line the scheme prints as a table: 'Head | Head: cell | cell', 'A: ... | B: ...', 'Table: a | b; c | d'"""
    if '|' not in t: return esc(t)
    cell = lambda L, b=False: '<div class="two" style="grid-template-columns:repeat(%d,minmax(0,1fr))">' % len(L) + ''.join(f'<div>{"<b>" if b else ""}{esc(x.strip())}{"</b>" if b else ""}</div>' for x in L) + '</div>'
    m = re.match(r'^(.*?):\s*((?:[^|;]+\|[^|;]+)(?:;[^|;]+\|[^|;]+)+)$', t)
    if m:
        h = re.sub(r'^Table\s*:?\s*', '', m[1].strip()); n = re.search(r'\s*\((any [^()]*)\)$', h); h = h[:n.start()] if n else h
        return (f'<div>{esc(n[1])}</div>' if n else '') + (cell(h.split('|'), True) if h.count('|') == m[2].split(';')[0].count('|') else esc(h) + ':' if h else '') + ''.join(cell(x.split('|')) for x in m[2].split(';'))
    m = re.match(r'^((?:[^|:]{2,45}\|)+[^|:]{2,45}): (.+\|.+)$', t)
    if m and m[1].count('|') == m[2].count('|'): return cell(m[1].split('|'), True) + cell(m[2].split('|'))
    return cell(t.split('|'))
def answer(q):
    """(html of every scheme line with its marks, the line on what loses marks)"""
    out, pays, paid = [], [], []; heads = set(); thin = False; words = 0; sides = q.sides(); demand = all(r['part'].startswith('d') for r in q.rows) and len(q.rows) > 1
    for r in q.rows:
        lab = ''
        if demand: lab = '' if asked(r) in heads else f'<span class="part">{esc(asked(r))}</span>'; heads.add(asked(r))
        elif r['part']: lab = f'<span class="part">({esc(r["part"])}){" first choice" if r["side"] == "A" else " second choice" if r["side"] == "B" else ""}</span>'
        elif r['side'] == 'B': lab = '<span class="part">OR</span>'
        om = options(r); st = joined(V.steps[r['instance_id']])
        if lab and (demand or len(st) > 1): out.append(f'<div class="hd2 oneline" style="break-after:avoid;margin-top:.8mm">{lab}</div>'); lab = ''
        for s in st:
            t = clean(s['step_text']); thin |= bool(re.search(r'figures? captioned|pictures? of a|no (procedure|benefits|answer)[^.;]* printed', s['step_text']) or len(s['step_text'].split()) < 12 and re.search(r'^Diagram|Figure\b', s['step_text']))
            t = re.sub(r'^\(?or\)?\s+(?=[(\w])', '', t, flags=re.I) if r['side'] == 'B' or num(s['marks']) and len(st) > 1 else t; t = re.sub(r'\s*\([^()]*image provided above\)', '', t).replace('^2', '²').replace(':>', ':').lstrip('. '); t = re.sub(r';\s*\w+ figures captioned [^;]*', '', t); t = re.sub(r'^Draw any one of the following: thirteen printed stick figures captioned', 'Draw any one of these:', t); t = re.sub(r'^Nine pictures of a person in a pose, each captioned:', 'Any two of these:', t); t = re.sub(r';?\s*(no (procedure|benefits)[^;.]*printed[^;.]*)', '', t); m = re.match(r'^\(?([A-Da-d])\)?(?=[\s.):]|$)', t); mk = num(s['marks']) or 0
            t = re.sub(r'^Figure:', 'Labelled drawing:', t)
            if om and m and not wrong_letter(r) and om.get(m[1].upper()) and om[m[1].upper()].lower()[:10] not in t.lower(): t = f'({m[1].upper()}) {om[m[1].upper()]}' if len(t) < 5 else f'{t} · option ({m[1].upper()}) {om[m[1].upper()]}'
            if r['part'] and re.match(rf'^\(?{re.escape(r["part"])}\)', t): t = re.sub(rf'^\(?{re.escape(r["part"])}\)+[\s.:]*', '', t)
            if r['part'] and not r['part'].startswith('d') and s is st[0] and not om: t = re.sub(r'^(?:Ans(?:wer)?\.?\s*\d*\s*[:.\-]\s*)?\(?(?:[a-e]|[ivx]{1,4}|\d)[).](?:\s*\(?(?:[a-e]|[ivx]{1,4})\))?\s+(?=\S)', '', t)
            if r['part'].startswith('d') and re.match(r'^\(?[a-e]\)\s*\.', t): t = re.sub(r'^\(?([a-e])\)\s*\.\s*', r'(\1) ', t)
            out.append(f'<div class="step"><div class="t">{lab + " " if lab else ""}{grid(t)}</div><div class="mk">{half(mk) if mk else ""}</div></div><!--e-->'); lab = ''; paid += [len(t.split())] * bool(mk)
            if s['alt_accepted'].strip():
                a = re.sub(r'\s*\|\s*', ' / ', scheme_text.also(s['alt_accepted']))
                if a: out.append(f'<div class="acc">{esc(a)}</div>')
            words += len(t.split())
            if mk: pays.append((mk, KIND.get(s['step_kind'], 'part')))
    nt = note_of(q.rows)
    if nt: out.append(f'<div class="slip">{esc(nt)}</div>')
    pic = os.path.join(CROPS, 'scheme', f'{q.uid}.png')
    if os.path.exists(pic):                                  # what the scheme draws, cut from it by scheme_figs_pe.py
        from PIL import Image
        out.append(f'<div class="fig" style="break-inside:avoid;break-before:avoid;margin:1.5mm 0">{sheet.img(pic, f"{min(118, Image.open(pic).width * 25.4 / 200 * .8):.0f}mm")}<div class="acc">The pictures as the scheme prints them.</div></div>')
    if thin and not nt and (not os.path.exists(pic) or any(re.search(r'no (procedure|benefits)', s['step_text']) for r in q.rows for s in V.steps[r['instance_id']])): out.append('<div class="slip">The scheme prints only the name or a picture for a part of this answer, not the words it pays for. Take those from your textbook.</div>')
    elif q.sec in 'BCE' and re.search(r'\b(explain|discuss|describe|elaborate|comment|justify)\b', q.text, re.I) and words < 15 * q.marks: out.append('<div class="slip">The scheme prints only the bare points, but the question asks you to explain: write a line on each.</div>')
    if q.sec == 'A': lose = 'All or nothing: the right letter, one mark.'
    elif q.sec == 'D': lose = 'Four separate parts of 1 mark: a blank part is a lost mark.'
    else:
        c = collections.Counter(pays); parts = ' + '.join((f'{n} × {half(m)} ({k}{"s" if n > 1 else ""})' if n > 1 else f'{half(m)} ({k})') for (m, k), n in c.items())
        lose = f'The scheme pays {parts}. ' + ('Leave one of these out and its marks are gone, however good the rest is.' if len(pays) > 1 else 'One block for the whole answer: write every point of it, not only the first line.')
    return ''.join(out), lose
def key_block(q, no):
    a, l = answer(q); i = a.find('<!--e-->') + 8; return f'<div class="ans"><div class="keep"><div class="hd"><b>{no}</b> · {q.marks} mark{"s" if q.marks > 1 else ""}<span class="src">{esc(q.src)} · {esc(FP_name(q.topic))}</span></div>{a[:i]}</div>{a[i:]}<div class="note small">{esc(l)}</div></div>'
def FP_name(t):
    n = FC[t]['topic']; n = re.sub(r'\s*\((asana list|test items) as the syllabus prints (it|them)\)|\s*\(printed: .*\)$', '', n); return ('Asanas: the name, pose or type of an asana' if n.startswith('other questions') else n[:1].upper() + n[1:])

if __name__ == '__main__':
    bad = [(q.uid, q.marks, q.total()) for q in QS if abs(q.total() - q.marks) > 1e-6]; print(len(QS), 'questions; scheme marks differ from the printed marks:', bad)
    print('slips', sum(bool(q.slip) for q in QS), 'Class XI', sum(q.xi for q in QS), 'no crop', collections.Counter(q.pid for q in QS if not q.crop))
    pool = [q for q in QS if q.pid not in MOCKS.values()]; print('pool', collections.Counter(q.sec for q in pool), collections.Counter((q.pid, q.sec) for q in pool if q.kind == 'SQP'))
    need = {t: min(6, max(1, math.ceil(float(r['marks_expected']) * 1.2))) for t, r in FC.items()}; print('bank asks', sum(need.values()))
    h = collections.Counter(q.topic for q in pool); print({t: (n, h[t]) for t, n in need.items() if h[t] < n + 1}); print('starred', sum(len(wording(q)) >= 3 for q in QS))
    print('sections weights', {s: len(w) for s, w in WEIGHT.items()}, 'answer notes left', sum(bool(re.search(r'printed', answer(q)[0])) for q in QS))
