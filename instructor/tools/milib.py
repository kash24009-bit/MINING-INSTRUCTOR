"""milib.py - the instructor's shared reading of the vaults (MI-02, MI-07 §4). Standard library only.

Every table is read through tools/mi.py load_table (the vault's own kit, ERRATA applied).
Definitions used by every count in a Pack, a reserve, a mock or a report:
  family      a question as the board wrote it: the origin row (follow rel_to); shuffles and variants are copies
  regular     a board paper sat by regular candidates: exam MAIN or T2 (main) or COMPT (compartment), not a VI paper
  VI paper    a paper code with /B (55/B, 55/B/5, 56/B/7 ...) or a row with vi_alt = y: counted apart, never served
  part marks  printed part marks, else the sum of its own scheme lines, else the sum of its origin's,
              else the question's printed marks when the question has one part (MI-07 §4)
"""
import collections, csv, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
from mi import load_table, SUBJECTS  # noqa: E402

LEDGERS = os.path.join(ROOT, 'instructor', 'ledgers')
NAMES = {'PHY': 'Physics', 'MAT': 'Maths', 'CHE': 'Chemistry'}
TYPE_WORDS = {'MCQ': 'MCQ', 'AR': 'assertion-reason', 'NUM': 'numerical', 'DRV': 'derivation', 'CON': 'conceptual (explain / give reason)',
              'DEF': 'definition or statement', 'PRD': 'predict the change', 'GRF': 'graph', 'DGM': 'diagram', 'CMP': 'compare / distinguish',
              'DEV': 'device (principle, working)', 'EXP': 'experiment', 'APP': 'application', 'PRF': 'proof / show that',
              'RXN': 'reaction (complete / write)', 'STR': 'structure', 'CNV': 'conversion', 'NRX': 'named reaction', 'ORD': 'arrange in order',
              'DST': 'distinguish by a test', 'MEC': 'mechanism'}


def is_vi(r):
    return r.get('vi_alt') == 'y' or '/B' in r.get('paper_code', '')


def kind(r):
    if r['exam'] == 'SQP':
        return 'SQP'
    if is_vi(r):
        return 'VI'
    if r['exam'] in ('MAIN', 'T2'):
        return 'MAIN'
    if r['exam'] == 'COMPT':
        return 'COMPT'
    return r['exam']


def series(pc):
    return '/'.join(pc.split('/')[:-1]) if pc.count('/') >= 2 else pc


def qkey(r):
    return f"{r['q_no']}{r['side']}" + (f"({r['part']})" if r['part'] else '')


def label(r):
    k = kind(r)
    q = f"Q{r['q_no']}{r['side']}" + (f"({r['part']})" if r['part'] else '')
    if r['exam'] == 'SQP':
        y = int(r['year'])
        return f"SQP {y - 1}-{str(y)[2:]} · {q}"
    if r['exam'] == 'COMPT':
        return f"Compartment {r['year']} · {r['paper_code']} · {q}" + (' (VI paper)' if k == 'VI' else '')
    if r['exam'] == 'T2':
        return f"Board {r['year']} (Term 2) · {r['paper_code']} · {q}"
    return f"Board {r['year']} · {r['paper_code']} · {q}" + (' (VI paper)' if k == 'VI' else '')


class Vault:
    def __init__(self, sub):
        self.sub = sub
        self.I = load_table(sub, 'l1/INSTANCES.csv')
        self.by = {r['instance_id']: r for r in self.I}
        self.steps = collections.defaultdict(list)
        for s in load_table(sub, 'l1/STEP-AWARDS.csv'):
            self.steps[s['instance_id']].append(s)
        for v in self.steps.values():
            v.sort(key=lambda s: float(s['step_no']) if re.match(r'^[\d.]+$', s['step_no']) else 0)
        self.syl = {r['topic_id']: r for r in load_table(sub, 'j/SYLLABUS.csv')}
        self.cases = {r['case_id']: r for r in load_table(sub, 'l1/CASES.csv')}
        self.figs = collections.defaultdict(list)
        for f in load_table(sub, 'l1/FIGURES.csv'):
            self.figs[f['instance_id']].append(f)
        self.bp = {r['paper_id']: r for r in load_table(sub, 'l1/BLUEPRINTS.csv')}
        reg = load_table(sub, 'j/REGISTRY.csv')
        self.reg = {r['code']: r for r in reg if r.get('status') == 'VERIFIED'}
        self.code = {}
        for c in load_table(sub, 'j/CLASSIFY.csv'):
            if c['code'] in self.reg:
                self.code[c['instance_id']] = c['code']
        self.nparts = collections.Counter((r['paper_id'], r['q_no'], r['side']) for r in self.I)
        self.twin = self._twins()
        self.copies = collections.defaultdict(list)
        for r in self.I:
            self.copies[self.family(r)].append(r)

    @staticmethod
    def _same(t):
        """Printed words with case, spaces and punctuation dropped and every maths sign kept: a < b and a > b stay two questions."""
        return re.sub(r'[^a-z0-9<>+\-*/=^|\u0080-\uffff]+', '', (t or '').lower())

    def _twins(self):
        """Rows the miner kept as origins although another set of the same series prints the same question word for word (L-43).
        Both whole questions (every part of that side, the options and any figure record) must read the same; the later row then
        points to the first one, so the question is counted once."""
        qs = collections.defaultdict(list)
        for r in self.I:
            if not is_vi(r) and r['exam'] != 'SQP':
                qs[(r['paper_id'], r['q_no'], r['side'])].append(r)
        first, twin = {}, {}
        for k in sorted(qs):
            rs = sorted(qs[k], key=lambda r: r['part'])
            sig = tuple((r['part'], self._same(r['stem']), tuple(sorted(self._same(o) for o in re.split(r'\s*\|\s*(?=[A-Da-d]\))', r['options'] or ''))),
                         tuple(sorted(self._same(f.get('description')) for f in self.figs.get(r['instance_id'], [])))) for r in rs)
            if any(r['has_figure'] == 'y' and not self.figs.get(r['instance_id']) for r in rs) or sum(len(s[1]) for s in sig) < 18:
                continue
            key = (rs[0]['year'], rs[0]['exam'], series(rs[0]['paper_code']), sig)
            if key not in first:
                first[key] = rs
                continue
            for r, o in zip(rs, first[key]):
                if r['rel'] not in ('shuffle', 'variant'):
                    twin[r['instance_id']] = o['instance_id']
        return twin

    def family(self, r):
        seen = set()
        while r['instance_id'] not in seen:
            seen.add(r['instance_id'])
            if r.get('rel') in ('shuffle', 'variant') and r.get('rel_to') in self.by:
                r = self.by[r['rel_to']]
            elif r['instance_id'] in self.twin:
                r = self.by[self.twin[r['instance_id']]]
        return r['instance_id']

    def scheme(self, r):
        """Scheme lines for a row: its own, else its origin's (a shuffle prints the same question)."""
        if self.steps.get(r['instance_id']):
            return self.steps[r['instance_id']], 'own'
        f = self.family(r)
        if f != r['instance_id'] and self.steps.get(f):
            return self.steps[f], 'origin'
        return [], 'none'

    def marks(self, r):
        if r['marks_part']:
            return float(r['marks_part'])
        st, _ = self.scheme(r)
        if st:
            try:
                return sum(float(s['marks'] or 0) for s in st)
            except ValueError:
                pass
        if self.nparts[(r['paper_id'], r['q_no'], r['side'])] == 1 and re.match(r'^[\d.]+$', r['q_marks_printed']):
            return float(r['q_marks_printed'])
        return 0.0

    ANY_K = re.compile(r'\bany\s+(one|two|three|four|five|six|seven|\d)\b', re.I)

    def any_k(self, rows):
        """True when the rows are the parts of one 'answer any k of n' question (2024 Chemistry Q27 and Q32 style):
        the board printed the rule in the stem and the miner wrote it in the note (vault audit 15 Dec 2026, LESSONS L-32)."""
        return any(self.ANY_K.search((r.get('stem') or '') + ' ' + (r.get('note') or '')) for r in rows)

    def paper_marks(self, rows):
        """Marks of a paper's rows with each internal choice once (side B left out) and each 'any k of n' question at its
        printed marks, not the sum of its n parts (LESSONS L-32)."""
        g = collections.defaultdict(list)
        for r in rows:
            if r['side'] != 'B':
                g[r['q_no']].append(r)
        tot = 0.0
        for q, rs in g.items():
            part = sum(self.marks(r) for r in rs)
            printed = [float(r['q_marks_printed']) for r in rs if re.match(r'^[\d.]+$', r['q_marks_printed'] or '')]
            pm = max(printed) if printed else None
            if pm is not None and part > pm + 1e-9 and self.any_k(rs):
                part = pm
            tot += part
        return tot

    def code_of(self, r):
        return self.code.get(r['instance_id']) or self.code.get(self.family(r), '')

    def deleted(self, r):
        t = self.syl.get(r['topic_id'], {})
        return r['syllabus_status'] != 'IN' or t.get('status', 'IN') != 'IN'

    def board_years(self):
        return sorted({r['year'] for r in self.I if kind(r) in ('MAIN', 'COMPT')})


def fmt(x):
    return str(int(x)) if float(x) == int(x) else f"{x:g}"


def read_csv(path):
    if not os.path.exists(path):
        return []
    with open(path, newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f))


def write_csv(path, cols, rows):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, cols, extrasaction='ignore')
        w.writeheader()
        w.writerows(rows)


def reserved_uids(sub):
    return {r['uid'] for r in read_csv(os.path.join(LEDGERS, 'reserve.csv')) if r['subject'] == sub}


def reserved_families(v):
    res = reserved_uids(v.sub)
    return {v.family(v.by[u]) for u in res if u in v.by}
