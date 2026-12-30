"""Checker's own helper (second pair of eyes). Reads the vault through milib only; everything secret is held here and never printed.
Secret = every reserved or held uid, all its copies, and every unlinked repeat of one (same question printed again without a link in the vault)."""
import sys, os, re, csv, collections, difflib
sys.dont_write_bytecode = True
ROOT = '/home/user/MINING-INSTRUCTOR'
os.chdir(ROOT)
sys.path.insert(0, 'instructor/tools')
from milib import Vault, label, kind
v = Vault('MAT')
_label0 = label
def label(r):   # the miner's split (d1), (d2) reads '(part 1)' in the files now
    return re.sub(r'\(d(\d)\)', r' (part \1)', _label0(r))
CHS = ('03', '04', '13', '06')

def rd(p):
    with open(p, encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f))

def norm(t):
    return re.sub(r'[^a-z0-9<>=+\-|\u0370-\u03ff\u2070-\u22ff]+', '', (t or '').lower().replace('−', '-').replace('–', '-'))

def words(t):
    return re.sub(r'[^a-z0-9]+', '', (t or '').lower())

RES = {r['uid'] for r in rd('instructor/ledgers/reserve.csv') if r['subject'] in ('MAT', 'Maths')}
HELD = {r['uid'] for r in rd('instructor/ledgers/held-2027.csv') if r['subject'] in ('MAT', 'Maths')}
RESF = {v.family(v.by[u]) for u in RES if u in v.by}
HELDF = {v.family(v.by[u]) for u in HELD if u in v.by}
LISTF = RESF | HELDF

def _strip(t):      # "(a)", "Or:", "(iii) (b)" in front of a stem don't make another question
    return re.sub(r'^\s*(or\s*:?\s*)?(\((?:[a-d]|[ivx]+|[IVX]+)\)\s*)+', '', t or '', flags=re.I)

def _repeats():
    """open families that print the same question as a kept one without a link (my own test, not the builder's)"""
    kept = collections.defaultdict(list)
    for f in LISTF:
        for c in v.copies[f]:
            kept[c['chapter']].append((words(_strip(c['stem'])), tuple(sorted(re.findall(r'[a-z0-9]+', _strip(c['stem']).lower()))), {words(o) for o in re.split(r'\s*\|\s*', c['options'] or '') if o}, c))
    out = set()
    for f, cop in v.copies.items():
        if f in LISTF: continue
        for r in cop:
            s = words(_strip(r['stem'])); bag = tuple(sorted(re.findall(r'[a-z0-9]+', _strip(r['stem']).lower()))); o = {words(x) for x in re.split(r'\s*\|\s*', r['options'] or '') if x}
            for ks, kb, ko, c in kept[r['chapter']]:
                if len(s) < 20 or len(ks) < 20: 
                    if s == ks and o == ko and s: out.add(f)
                    continue
                same = s == ks or bag == kb or (min(len(s), len(ks)) > 60 and (s in ks or ks in s))
                if not same and abs(len(s) - len(ks)) < 12 and len(s) > 60:
                    same = difflib.SequenceMatcher(None, s, ks, autojunk=False).ratio() >= .985
                if same and (not o or not ko or len(o & ko) * 2 >= len(o | ko)): out.add(f)
    return out
REPF = _repeats()
SECF = LISTF | REPF
SEC = {r['instance_id'] for r in v.I if v.family(r) in SECF} | RES | HELD
PACK = {n: f'packs/Maths Ch {n} Chapter Pack.md' for n in CHS}
BANK = {n: f'packs/Maths Ch {n} Chapter Bank.md' for n in CHS}

def lines(p):
    return open(p, encoding='utf-8').read().splitlines()

NOTES = [r for r in rd('instructor/packs/MAT-pack-notes.csv')]
LEAD = {r['key']: r['text'] for r in NOTES if r['kind'] == 'lead'}
MODEL = [r for r in NOTES if r['kind'] == 'model']

SECTEXT = None
def _secret_windows(w=30):
    op, se = set(), set()
    for r in v.I:
        tx = [r['stem'], r['options'], r['givens'], r['note']] + [s['step_text'] for s in v.steps.get(r['instance_id'], [])]
        tgt = se if r['instance_id'] in SEC else op
        for t in tx:
            n = words(t)
            for i in range(max(0, len(n) - w + 1)):
                tgt.add(n[i:i + w])
    for ch in CHS:      # idea and section names are concept names, not question text
        for i in rd(f'instructor/packs/MAT-CH{ch}-ideas.csv'):
            for t in (words('idea ' + i['idea'] + ' questions printed in regular'), words(i['section_name'])):
                for j in range(max(0, len(t) - w + 1)):
                    op.add(t[j:j + w])
    return se - op

SECLAB = {label(r) for r in v.I if r['instance_id'] in SEC} - {label(r) for r in v.I if r['instance_id'] not in SEC}
def say(*a):
    """print with a guard: a line that holds a kept uid, its label, or a run of its text is replaced"""
    global SECTEXT
    if SECTEXT is None:
        SECTEXT = _secret_windows()
    s = ' '.join(str(x) for x in a)
    for l in s.split('\n'):
        n = words(l)
        bad = any(n[i:i + 30] in SECTEXT for i in range(max(0, len(n) - 29))) or any(u in SEC for u in re.findall(r'[A-Za-z0-9_./-]{6,}', l)) or any(re.search(re.escape(x) + r'(?![\w(])', l) for x in SECLAB if x.split(' · ')[0] in l)
        print('[line withheld: secret text guard]' if bad else l)
