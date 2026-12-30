"""eng_core.py - English Core (301) for the 2027 list, bank and prediction papers (MI-00 D17 2e, 3a, 4d). A unit is what a candidate
answers as one piece: Q1 and Q2 whole, one side of Q3 to Q9, Q12 and Q13, one part of Q10 and Q11. Its question is the board's own
print (crops_eng.py), its answer the scheme's lines. Chapters are never ranked. Units that read nearly the same (sets 2 and 3
reprint set 1) are one question: `twins`.
2022 and 2023 (vault B11, MI-00 D20): 2023 had today's 13 questions, with other marks in 1, 3 and 4. 2022 was the Term 2 paper: its six
questions stand here under the number they have today (`now`), with the marks their own paper paid; its label keeps the printed number.
It could ask only five of today's chapters and no notice, article, letter to an editor or extract: `could` says so, and a year counts only
where it could ask (L-58). Questions for the visually impaired and on deleted chapters are left out."""
import collections, json, math, os, re, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..', '..')); sys.path.insert(0, HERE)
import vaults_pe_eng, mi, scheme_text, sheet  # noqa: E402,F401
from milib import Vault  # noqa: E402
from sheet import esc  # noqa: E402
V = Vault('ENG'); V.I = [r for r in V.I if r['vi_alt'] != 'y' and r['syllabus_status'] != 'DELETED']
CROPS = os.path.join(ROOT, 'work', 'crops', 'ENG'); _c = os.path.join(CROPS, 'crops.json'); C = json.load(open(_c)) if os.path.exists(_c) else {}   # the pictures are only needed for the bank and the papers
REG = {r['code']: r for r in mi.load_table('ENG', 'j/REGISTRY.csv')}; CL = {c['instance_id']: c['code'] for c in mi.load_table('ENG', 'j/CLASSIFY.csv')}
MARKS = {1: 12, 2: 10, 3: 4, 4: 4, 5: 5, 6: 5, 7: 6, 8: 4, 9: 6, 10: 2, 11: 2, 12: 5, 13: 5}
PAID = {'2023': {1: 10, 3: 5, 4: 5}, '2022': {1: 8, 2: 6, 4: 3, 12: 4, 13: 4}}      # where an older paper paid something else than today's
CH = {r['chapter']: r['chapter_name'] for r in V.syl.values() if r['status'] == 'IN'}; PROSE = [f'{i:02d}' for i in range(7, 15)]; POEM = [f'{i:02d}' for i in range(15, 20)]; VISTAS = [f'{i:02d}' for i in range(20, 26)]
def now(r):
    """the number a question has in today's paper"""
    q = int(r['q_no'])
    if r['year'] == '2023' and q > 11: return 13 if r['chapter'] in VISTAS else 12      # two sets of 2023 print Flamingo under 13 and Vistas under 12
    if r['year'] != '2022' or q < 3: return q
    return {3: 4, 4: 5 if r['q_type'] == 'JOB' else 6, 5: 11 if r['chapter'] in VISTAS else 10, 6: 13 if r['chapter'] in VISTAS else 12}[q]
def code(r): return REG.get(CL.get(r['instance_id']) or CL.get(r['rel_to']) or '', {})
def skill(r): return (re.search(r'skill=([\w -]+)', code(r).get('note', '')) or [0, '?'])[1].strip()
half = lambda x: {.25: '¼', .5: '½', 1.5: '1½', 2.5: '2½'}.get(x, f'{x:g}')
num = lambda x: float(x) if re.match(r'^[\d.]+$', x or '') else 0.
SK = {'character': 'a character: traits, feelings, change', 'theme': 'the theme or message', 'incident': 'an incident: what happens and why', 'device': 'an image, symbol, irony or other device', 'comparison': 'a comparison', 'application': 'apply it to a new situation', 'evaluation': 'judge or evaluate'}

class U:
    def __init__(s, pid, no, side, part, rows):
        r = rows[0]; s.pid, s.no, s.side, s.part, s.rows, s.year, s.term2 = pid, no, side, part, rows, r['year'], r['year'] == '2022'; q = s.q = now(r); s.uid = f'{pid}-Q{no:02d}{side}' + (f'-{part}' if part else '')   # no: the printed number, q: today's
        s.exam = ('COMPT' if pid.startswith('T2-2022C') else 'MAIN') if s.term2 else r['exam']; s.marks = PAID.get(s.year, {}).get(q, MARKS[q]); s.crop = C.get(s.uid)
        ch = [r['chapter']]; [ch.append(c) for x in rows for c in re.findall(r'\d\d', (re.search(r'also_chapter=([^;]*)', x['extra'] or '') or [0, ''])[1]) if c not in ch]; s.ch = ch
        s.context = V.cases.get(r['case_id'], {}).get('context', ''); s.text = s.context + ' ' + ' '.join(re.sub(r'(Attempt|Answer) any (one )?of the (two|following)[^.:]*[.:]', '', x['stem'], flags=re.I) + ' ' + x['options'] for x in rows)
        s.kind = s._kind(); s.src = 'Sample paper 2026-27' if s.exam == 'SQP' else f"{'Compartment' if s.exam == 'COMPT' else 'Board'} {s.year}{' Term 2' if s.term2 else ''} · {r['paper_code']}"; s.src += f' · Q{no}' + (f'({side})' if side else '') + (f'({part})' if part else '')
        s.steps = [V.scheme(x)[0] for x in rows]; s.ok = all(s.steps) and abs(s.total() - s.marks) < 1e-6
    def total(s): return sum(num(t['marks']) for st in s.steps for t in st)
    def _kind(s):
        r = s.rows[0]; fam = code(r).get('family', '')
        if s.q == 1: return 'passage'
        if s.q == 2: return 'case'
        if s.q == 3: return 'notice: an event or meeting' if 'FAM-03-02' in fam else 'notice: a request to readers' if 'FAM-03-03' in fam else 'notice: a change, a service or a rule'
        if s.q == 4: return ('invitation' if r['q_type'] == 'INV' else 'reply: regret' if 'decline' in fam else 'reply: acceptance')
        if s.q == 5: return 'letter to the editor' if r['q_type'] == 'EDT' else 'job application with bio-data'
        if s.q == 6: return 'article' if r['q_type'] == 'ART' else 'report'
        if s.q in (7, 8, 9): return 'extract'
        if s.q == 12:                                        # 2022 and most of 2023 asked about one text, every paper since 2024 joins two
            n = sum(c in POEM for c in s.ch)
            if len(s.ch) == 1: return 'one poem' if n else 'one prose text'
            return 'two poems' if n >= 2 else 'a poem and a prose text' if n else 'two prose texts'
        return skill(r)

def units():
    g = collections.OrderedDict()
    for r in V.I: g.setdefault((r['paper_id'], int(r['q_no']), r['side'], r['part'].lower() if now(r) in (10, 11) or r['year'] == '2022' and int(r['q_no']) == 6 else ''), []).append(r)
    return [U(*k, rs) for k, rs in g.items()]
US = units(); BY = {u.uid: u for u in US}
def slot(u): return u.kind.split(':')[0] if u.q in (3, 4, 5, 6) else 'reading' if u.q < 3 else 'extract' if u.q < 10 else 'answer'      # what a paper has to hold to be able to ask it: 'reply', 'report', 'extract' ...
_SLOT = collections.defaultdict(set); _CHS = collections.defaultdict(set)
for u in US:
    if u.exam != 'SQP': _SLOT[u.year].add(slot(u)); _CHS[u.year].update(u.ch)
def could(y, sl=None, chs=None):
    """could the papers of this year ask it? Only 2022 couldn't ask everything (Term 2)"""
    return y != '2022' or (sl is None or sl in _SLOT[y]) and (not chs or any(c in _CHS[y] for c in chs))

def grams(t):
    t = ' ' + re.sub(r'\d+', '#', re.sub(r'\s+', ' ', re.sub(r'[^a-z0-9 ]+', ' ', t.lower()))).strip() + ' '; return collections.Counter(t[i:i + n] for n in (3, 4, 5) for i in range(len(t) - n + 1))
SAME = .72
_FEW = set('the a an of and or to in is are was were be been being for its it as by on with that this from at he she his her they their them him who which what how why not no into but any two three one given following words answer question questions context poem story chapter lesson explain describe discuss comment does did do has have had will would can could'.split())
def _content(u):
    t = re.sub(r'(Attempt|Answer) any (one )?of the (two|following)[^.:]*[.:]|\([^()]*\)', ' ', ' '.join(r['stem'] for r in u.rows), flags=re.I)
    t = re.sub(r'25 ?%|twenty[- ]five per ?cent', ' quarter ', re.sub(r'\bfarmers\b', 'peasants', t, flags=re.I), flags=re.I)
    for c in u.ch: x = re.escape(CH[c]).replace("'", "['’]"); t = re.sub(rf"(?i)['‘’“”\"]+\b{x}['‘’“”\"]+|\b(poem|story|lesson|chapter|play|in|from) {x}\b", ' ', t)         # the lesson's own name says nothing about the demand
    return {re.sub(r'(ing|ed|es|s)$', '', w) if len(w) > 5 else w for w in re.findall(r'[a-z]{2,}', t.lower().replace("’", "'").replace("'s", ''))} - _FEW
# the same demand in other words: 100 look-alike pairs of literature questions read one by one on 30 Dec 2026, these are the same question
IN_OTHER_WORDS = [x.split('=') for x in '''T2-2022C-161-Q05-iv=2026-112-Q10-v T2-2022-132-Q05-ii=2024C-1S1-Q10-i T2-2022-133-Q05-iii=2023-131-Q10-d 2025-143-Q11-i=2025-113-Q11-i 2024-143-Q11-iii=2024-141-Q11-ii
2024-152-Q11-ii=2024-151-Q11-ii 2023-131-Q11-c=2024-111-Q11-iii 2023C-1C1-Q11-c=2025-112-Q11-ii 2023-123-Q11-a=2026-131-Q11-iii 2023C-1C3-Q11-b=2024C-1S2-Q11-i T2-2022-113-Q06-i=T2-2022-111-Q06-i
2026C-171-Q10-v=2026-131-Q10-ii 2025-151-Q10-i=2026C-171-Q10-iv 2025C-1S2-Q10-i=2026-133-Q10-i 2023-121-Q10-a=2026-132-Q10-i 2023-131-Q10-b=2026C-173-Q10-i 2023-141-Q10-f=2023-111-Q10-e 2023-151-Q10-f=2025-111-Q10-iv
T2-2022-131-Q05-ii=2023-151-Q10-a T2-2022-113-Q05-iv=2024-151-Q10-v T2-2022C-163-Q05-iii=2024C-1S1-Q10-iv 2024-131-Q11-ii=2023-152-Q11-c 2023-111-Q11-c=2025-152-Q11-i 2023-133-Q11-b=2026C-171-Q11-iii
2023C-1C2-Q11-c=2023-133-Q11-c 2025-121-Q12A=2025-111-Q12B 2025-121-Q13A=2026C-171-Q13A 2023-151-Q13B=2025-121-Q13A 2025-122-Q13B=2026-131-Q13B'''.split()]
def _twins():
    """units of one question number that read nearly the same (numbers blanked, letter groups of 3 to 5, similarity 0.72)"""
    tw = {}
    for q in MARKS:
        L = [u for u in US if u.q == q]; G = [grams(u.text) for u in L]; df = collections.Counter(k for g in G for k in g); ix = {k: i for i, k in enumerate(df)}; M = np.zeros((len(L), len(ix)), np.float32)
        for i, g in enumerate(G):
            for k, c in g.items(): M[i, ix[k]] = (1 + math.log(c)) * (math.log((1 + len(L)) / (1 + df[k])) + (q not in (3, 4, 5, 6)))   # a writing task's set phrases ("write a comprehensive report") weigh nothing, its situation does
        M /= np.linalg.norm(M, axis=1, keepdims=True); S = M @ M.T
        for i, u in enumerate(L): tw[u.uid] = {L[j].uid for j in np.nonzero(S[i] >= (SAME if q > 2 else .5))[0]}
        if q >= 10:                                          # short questions: the same demand with a word or two changed ("the aim of the project", "the aim of the programme")
            W = [_content(u) for u in L]
            for i, u in enumerate(L):
                for j in range(i):
                    if len(W[i] & W[j]) >= .6 * max(1, len(W[i] | W[j])): tw[u.uid].add(L[j].uid); tw[L[j].uid].add(u.uid)
    for a, b in IN_OTHER_WORDS: assert BY[a].q == BY[b].q; tw[a].add(b); tw[b].add(a)
    return tw
TW = _twins(); near = lambda u, S: any(x.uid in TW[u.uid] for x in S)
def groups(L):
    """distinct questions: units joined by near-sameness; newest main paper first in each group"""
    left = {u.uid: u for u in L}; out = []
    while left:
        k = next(iter(left)); todo = [k]; g = []
        while todo:
            x = todo.pop()
            if x in left: g.append(left.pop(x)); todo += [y for y in TW[x] if y in left]
        out.append(sorted(g, key=lambda u: (u.exam == 'SQP', -int(u.year), u.exam == 'COMPT', u.pid)))
    return out

_W = collections.defaultdict(int)
for k, c in C.items(): _W[k.split('-Q')[0]] = max(_W[k.split('-Q')[0]], c['w'])
if __name__ == '__main__':
    print(len(US), 'units', sum(u.ok for u in US), 'with a scheme that pays the printed marks; cropped', sum(bool(u.crop) for u in US))
    for q in MARKS:
        L = [u for u in US if u.q == q]; g = groups([u for u in L if u.exam != 'SQP']); use = [x for x in g if any(u.ok and u.crop for u in x)]
        print(q, 'distinct', len(g), 'usable', len(use), 'kinds', dict(collections.Counter(next(u for u in x if u.ok and u.crop).kind for x in use)), 'chapters', dict(sorted(collections.Counter(c for x in use for c in x[0].ch).items())) if q > 6 else '', 'not ok', collections.Counter(round(u.total(), 1) for u in L if not u.ok).most_common(4))
    n = collections.Counter(u['uid'][:8] for u in __import__('csv').DictReader(open(os.path.join(ROOT, 'instructor/ledgers/pack_used.csv'))) if u['uid'][:8] in {x.pid for x in US}); print({p: n[p] for p in sorted({u.pid for u in US}) if p.startswith('2026-') and p.endswith('1')})
