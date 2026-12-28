"""eng_core.py - English Core (301) for the 2027 list, bank and prediction papers (MI-00 D17 2e, 3a, 4d). A unit is what a candidate
answers as one piece: Q1 and Q2 whole, one side of Q3 to Q9, Q12 and Q13, one part of Q10 and Q11. Its question is the board's own
print (crops_eng.py), its answer the scheme's lines. Chapters are never ranked. Units that read nearly the same (sets 2 and 3
reprint set 1) are one question: `twins`."""
import collections, json, math, os, re, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..', '..')); sys.path.insert(0, HERE)
import vaults_pe_eng, mi, scheme_text, sheet  # noqa: E402,F401
from milib import Vault  # noqa: E402
from sheet import esc  # noqa: E402
V = Vault('ENG'); V.I = [r for r in V.I if r['year'] != '2022']   # 2022 (Term 2) had another paper, and only 53 of its 268 questions have a scheme so far: out until it is complete
CROPS = os.path.join(ROOT, 'work', 'crops', 'ENG'); C = json.load(open(os.path.join(CROPS, 'crops.json')))
REG = {r['code']: r for r in mi.load_table('ENG', 'j/REGISTRY.csv')}; CL = {c['instance_id']: c['code'] for c in mi.load_table('ENG', 'j/CLASSIFY.csv')}
MARKS = {1: 12, 2: 10, 3: 4, 4: 4, 5: 5, 6: 5, 7: 6, 8: 4, 9: 6, 10: 2, 11: 2, 12: 5, 13: 5}
CH = {r['chapter']: r['chapter_name'] for r in V.syl.values() if r['status'] == 'IN'}; PROSE = [f'{i:02d}' for i in range(7, 15)]; POEM = [f'{i:02d}' for i in range(15, 20)]; VISTAS = [f'{i:02d}' for i in range(20, 26)]
def code(r): return REG.get(CL.get(r['instance_id']) or CL.get(r['rel_to']) or '', {})
def skill(r): return (re.search(r'skill=([\w -]+)', code(r).get('note', '')) or [0, '?'])[1].strip()
half = lambda x: {.25: '¼', .5: '½', 1.5: '1½', 2.5: '2½'}.get(x, f'{x:g}')
num = lambda x: float(x) if re.match(r'^[\d.]+$', x or '') else 0.
SK = {'character': 'a character: traits, feelings, change', 'theme': 'the theme or message', 'incident': 'an incident: what happens and why', 'device': 'an image, symbol, irony or other device', 'comparison': 'a comparison', 'application': 'apply it to a new situation', 'evaluation': 'judge or evaluate'}

class U:
    def __init__(s, pid, q, side, part, rows):
        s.pid, s.q, s.side, s.part, s.rows = pid, q, side, part, rows; r = rows[0]; s.uid = f'{pid}-Q{q:02d}{side}' + (f'-{part}' if part else ''); s.year = r['year']; s.exam = r['exam']; s.marks = MARKS[q]; s.crop = C.get(s.uid)
        ch = [r['chapter']]; [ch.append(c) for x in rows for c in re.findall(r'\d\d', (re.search(r'also_chapter=([^;]*)', x['extra'] or '') or [0, ''])[1]) if c not in ch]; s.ch = ch
        s.context = V.cases.get(r['case_id'], {}).get('context', ''); s.text = s.context + ' ' + ' '.join(re.sub(r'(Attempt|Answer) any (one )?of the (two|following)[^.:]*[.:]', '', x['stem'], flags=re.I) + ' ' + x['options'] for x in rows)
        s.kind = s._kind(); s.src = 'Sample paper 2026-27' if s.exam == 'SQP' else f"{'Compartment' if s.exam == 'COMPT' else 'Board'} {s.year} · {r['paper_code']}"; s.src += f' · Q{q}' + (f'({side})' if side else '') + (f'({part})' if part else '')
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
        if s.q == 12: n = sum(c in POEM for c in s.ch); return 'two poems' if n >= 2 else 'a poem and a prose text' if n else 'two prose texts'
        return skill(r)

def units():
    g = collections.OrderedDict()
    for r in V.I: g.setdefault((r['paper_id'], int(r['q_no']), r['side'], r['part'].lower() if int(r['q_no']) in (10, 11) else ''), []).append(r)
    return [U(*k, rs) for k, rs in g.items()]
US = units(); BY = {u.uid: u for u in US}

def grams(t):
    t = ' ' + re.sub(r'\d+', '#', re.sub(r'\s+', ' ', re.sub(r'[^a-z0-9 ]+', ' ', t.lower()))).strip() + ' '; return collections.Counter(t[i:i + n] for n in (3, 4, 5) for i in range(len(t) - n + 1))
SAME = .72
_FEW = set('the a an of and or to in is are was were be been being for its it as by on with that this from at he she his her they their them him who which what how why not no into but any two three one given following words answer question questions context poem story chapter lesson explain describe discuss comment does did do has have had will would can could'.split())
def _content(u):
    t = re.sub(r'(Attempt|Answer) any (one )?of the (two|following)[^.:]*[.:]|\([^()]*\)', ' ', ' '.join(r['stem'] for r in u.rows), flags=re.I)
    return {re.sub(r'(ing|ed|es|s)$', '', w) if len(w) > 5 else w for w in re.findall(r'[a-z]{2,}', t.lower().replace("’", "'").replace("'s", ''))} - _FEW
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
