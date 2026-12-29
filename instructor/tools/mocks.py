#!/usr/bin/env python3
"""mocks.py - the ten mocks of a subject from the reserve, each with its KEY (order 37b, 3): the whole set-1 paper of a reserved series, every
question the board's own print (mockcut.py), in the look of the prediction papers (papers.py).

    python3 -I instructor/tools/mockcut.py MAT            first: the prints
    python3 -I instructor/tools/mocks.py MAT 1 2 3 …      builds "Mock Maths 1.pdf" and "Mock Maths 1 KEY.pdf" with their plan
    python3 -I instructor/tools/mocks.py --ledger MAT     enters them in mocks.csv as built

A question on a topic that has left the syllabus since gives way to another reserved question of the same size and type that no mock,
no prediction paper, no bank and no Pack prints: the same chapter first, drawn by code (seed 2027 + number of the mock). Where the reserve
has none left (a case), a free one no Pack, bank or paper has shown; --ledger writes it and its copies into held-2027.csv.
A question whose print didn't pass its check by code is typeset from the vault's words.
SECRET: Kashvi sits the mocks herself. This tool prints counts and PASS or FAIL, never a question or a chapter."""
import collections, csv, datetime, os, random, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE)); sys.path[:0] = [HERE, os.path.join(ROOT, 'tools')]
import bank, blueprint, crops, mockcut, papers, predict, qrender, sheet      # noqa: E402
from milib import Vault, kind, label, read_csv, reserved_families, reserved_uids, write_csv, LEDGERS     # noqa: E402
OUT = os.path.join('papers', 'mocks'); NAME = {k: x[1] for k, x in papers.SUB.items()}
fid = lambda p, q: f'QN-{p}-Q{int(q):02d}'


class Mocks:
    def __init__(self, sub):
        self.sub = sub; v = self.v = Vault(sub); self.papers = mockcut.papers(sub, v); self.places = predict.places(v); self.log = crops.read_log(); self.pics = bank.pictures(sub)
        self.T = {r['topic_id']: r for r in csv.DictReader(open(os.path.join(papers.PRED, f'{papers.SUB[sub][0]}-topics.csv'), encoding='utf-8'))}
        self.Q = collections.defaultdict(list)
        for r in v.I:
            self.Q[(r['paper_id'], int(r['q_no']))].append(r)
        fam = lambda us: {v.family(v.by[u]) for u in us if u in v.by}; mine = {p for p, c, y in self.papers.values()}
        self.used = {v.family(r) for r in v.I if r['paper_id'] in mine} | fam(r['uid'] for f in ('served.csv', 'pack_used.csv') for r in read_csv(os.path.join(LEDGERS, f)))
        self.used |= fam(r['uid'] for r in read_csv(os.path.join(LEDGERS, 'held-2027.csv')) if r['subject'] == sub and not r['why'].startswith('mock')); self.res = reserved_uids(sub); self.rfam = reserved_families(v); self.free = set(); self.plans = {}
        for n in self.papers:                                      # in order of the numbers, so that a draw never depends on what is built today
            self.plans[n] = self.plan(n)

    def place(self, p, rows, note=''):
        v = self.v; s = collections.OrderedDict(); top = collections.Counter(); ch = collections.Counter(); lv = collections.Counter()
        for r in rows:
            s.setdefault(r['side'], []).append(r['instance_id'])
        for r, m in predict.weigh(v, rows, p['marks']):
            top[r['topic_id']] += m; ch[r['chapter']] += m
            lv[self.T[r['topic_id']]['level'] if r['topic_id'] in self.T else 'LOW'] += m
        both = {'A', 'B'} <= set(s); case = p['type'] == 'CASE'
        return dict(no=p['no'], section=p['section'], marks=p['marks'], type=p['type'], choice=both and not case, inside=both and case, paper_id=rows[0]['paper_id'], q_no=int(rows[0]['q_no']), sides=s,
                    label=label(dict(rows[0], side='', part='')), topics=dict(top.most_common()), chapter=ch.most_common(1)[0][0], chapters=dict(ch), level=lv.most_common(1)[0][0], crop=True, note=note)

    def plan(self, n):
        pid, code, year = self.papers[n]; rng = random.Random(2027 + n); out = []; have = {self.v.code_of(r) for r in self.v.I if r['paper_id'] == pid and not self.v.deleted(r)}
        for p in self.places:
            rows = self.Q[(pid, p['no'])]; note = ''
            if any(self.v.deleted(r) for r in rows):
                rows = self.other(p, rows, rng, have); note = 'in the place of a question whose topic has left the syllabus'
            out.append(self.place(p, rows, note))
        return out

    def other(self, p, old, rng, have):
        v = self.v; both = {'A', 'B'} <= {r['side'] for r in old}; pool = []
        for (pid, q), rows in sorted(self.Q.items()):
            if any(v.deleted(r) or r['vi_alt'] == 'y' for r in rows) or any(v.family(r) in self.used for r in rows):
                continue
            free = not all(r['instance_id'] in self.res for r in rows)
            if free and (kind(rows[0]) not in ('MAIN', 'COMPT') or int(rows[0]['year']) < 2023 or any(v.family(r) in self.rfam for r in rows)):
                continue
            if abs(predict.num(rows[0]['q_marks_printed'] or 0) - p['marks']) > 1e-6 or predict.typ(rows, p['marks']) != p['type'] or not predict.scheme_ok(v, rows, p['marks']):
                continue
            pool.append(((free, {r['chapter'] for r in rows} & {r['chapter'] for r in old} == set(), bool({v.code_of(r) for r in rows} & have), ({'A', 'B'} <= {r['side'] for r in rows}) != both), pid, q, rows))
        if not pool:
            raise SystemExit(f'{self.sub}: no reserved question left for a place of {p["marks"]} marks')
        best = min(x[0] for x in pool); one = rng.choice([x for x in pool if x[0] == best]); self.free |= {r['instance_id'] for r in one[3]} if best[0] else set(); self.used |= {v.family(r) for r in one[3]}; have |= {self.v.code_of(r) for r in one[3]}
        return one[3]

    def draw(self, v, q):
        """the board's print; a print that didn't pass its check gives way to the vault's words where they can be typeset"""
        f = fid(q['paper_id'], q['q_no'])
        if self.log.get(f, {}).get('ok') != 'y':
            h, how = papers.qhtml(v, dict(q, crop=False))
            if how == 'typeset':
                return h, how
            return qrender.crop(self.sub, f), 'print to be looked at'
        return qrender.crop(self.sub, f), 'print'


def base(sub, n):
    return os.path.join(OUT, f'Mock {NAME[sub]} {n}')


def build(sub, ns):
    M = Mocks(sub); v = M.v; docs = []; info = []; total = papers.SUB[sub][3]
    need = [(sub, q['paper_id'], int(q['q_no']), '') for n in ns for q in M.plans[n] if fid(q['paper_id'], q['q_no']) not in M.log]
    if need:
        crops.make(need, crops.READY, 2); M.log = crops.read_log()
    for n in ns:
        P = M.plans[n]; t = f'Mock {NAME[sub]} {n}'; q, stat = papers.body(sub, t, P, v, M.draw); k, faults = papers.keybody(sub, t, P, v, M.T, M.pics)
        docs += [dict(body=papers.CSS + q, out=base(sub, n) + '.pdf', kind='paper', cls='schola', left=t, right='', title=t), dict(body=papers.CSS + k, out=base(sub, n) + ' KEY.pdf', kind='key', cls='schola', left='KEY · ' + t, right='', title='KEY · ' + t)]
        info.append((n, P, stat, faults))
    reps = papers.pdfs(docs)
    for i, (n, P, stat, faults) in enumerate(info):
        res = check(M, n, P, faults, reps[2 * i], reps[2 * i + 1])
        write_csv(os.path.join(ROOT, base(sub, n) + '.plan.csv'), ['slot', 'uid', 'label', 'marks', 'section', 'print', 'printed', 'why chosen', 'checks passed'],
                  [{'slot': p['no'], 'uid': u, 'label': label(v.by[u]), 'marks': f"{v.marks(v.by[u]):g}", 'section': p['section'], 'print': 'whole', 'printed': fid(p['paper_id'], p['q_no']),
                    'why chosen': f'reserve mock {n}: board paper {M.papers[n][2]} {M.papers[n][1]}' + (', ' + p['note'] if p['note'] else ', whole'), 'checks passed': ''} for p in P for us in p['sides'].values() for u in us])
        print(sub, n, dict(stat), 'swapped', sum(bool(p['note']) for p in P), 'pages', bank.count(os.path.join(ROOT, base(sub, n) + '.pdf')), '+ KEY', bank.count(os.path.join(ROOT, base(sub, n) + ' KEY.pdf')), '|',
              'ALL PASS' if all(res.values()) else 'FAIL: ' + '; '.join(k for k, ok in res.items() if not ok), '' if not faults else f'(scheme lines of questions {[f[0] for f in faults]})')


def check(M, n, P, faults, rq, rk):
    """the gate for a mock in this form (MI-03 section 9): what code can check"""
    v = M.v; sub = M.sub; rows = [v.by[u] for p in P for us in p['sides'].values() for u in us]; uids = [r['instance_id'] for r in rows]; secs, _ = blueprint.parse(v.bp[blueprint.SQP[sub]]); txt = papers.text(base(sub, n) + '.pdf'); key = papers.text(base(sub, n) + ' KEY.pdf')
    served = {v.family(v.by[r['uid']]) for r in read_csv(os.path.join(LEDGERS, 'served.csv')) if r['uid'] in v.by}; pair = collections.defaultdict(set)
    for r in v.I:
        if r['choice_pair_id'] and r['paper_id'] in {p['paper_id'] for p in P}:
            pair[(r['paper_id'], r['choice_pair_id'])].add(r['instance_id'])
    flat = lambda t: re.sub(r'\s+', ' ', t)
    return {'marks and sections as in the blueprint': [(p['no'], p['section'], p['marks']) for p in P] == [(q, s, m) for s, a, b, m in secs for q in range(a, b + 1)] and sum(p['marks'] for p in P) == papers.SUB[sub][3],
            'every part real and once': len(set(uids)) == len(uids) and all(u in v.by for u in uids),
            'the whole question, both sides': all({r['instance_id'] for r in M.Q[(p['paper_id'], p['q_no'])]} == {u for us in p['sides'].values() for u in us} for p in P),
            'no question served before': not any(v.family(r) in served for r in rows),
            'every part from the reserve, or held for this mock': all(u in M.res or u in M.free for u in uids),
            'nothing deleted, none for the visually impaired': not any(v.deleted(r) or r['vi_alt'] == 'y' for r in rows),
            'pairs of a choice whole': all(not (x & set(uids)) or x <= set(uids) for x in pair.values()),
            'a KEY entry for every question': all(flat(p['label']) in flat(key) for p in P),
            'the lines of every side add up': not faults, 'no broken sign': not any(b in txt + key for b in ('\\frac', '$', '�')),
            'nothing cut off or broken': not sheet.faults(rq) and not sheet.faults(rk), 'her name, time, marks, date': all(x in flat(txt) for x in ('Kashvi', 'Time allowed', 'Maximum marks', 'Date:', 'Marks:')),
            'no "official", no board name': not re.search(r'\bofficial|\bCBSE\b|Central Board', txt + key, re.I)}


def ledger(sub):
    p = os.path.join(LEDGERS, 'mocks.csv'); L = read_csv(p); M = Mocks(sub); have = {(r['subject'], r['mock_no']): r for r in L}
    for n, (pid, code, y) in M.papers.items():
        if not os.path.exists(os.path.join(ROOT, base(sub, n) + ' KEY.pdf')):
            continue
        r = have.setdefault((sub, str(n)), dict(subject=sub, mock_no=str(n), status='built', served_on='')); r.update(paper=pid, series='/'.join(code.split('/')[:2]))
        if not r.get('served_on'):
            r['built_on'] = datetime.date.today().isoformat()
    h = os.path.join(LEDGERS, 'held-2027.csv'); H = read_csv(h); had = {(r['subject'], r['uid']) for r in H}; fams = {M.v.family(M.v.by[u]) for u in M.free}
    new = [dict(subject=sub, uid=r['instance_id'], why='mock') for r in M.v.I if M.v.family(r) in fams and (sub, r['instance_id']) not in had]
    write_csv(h, ['subject', 'uid', 'why'], sorted(H + new, key=lambda r: (r['subject'], r['uid']))); print(sub, len(new), 'lines new in held-2027.csv')
    write_csv(p, ['subject', 'mock_no', 'paper', 'series', 'built_on', 'status', 'served_on'], sorted(have.values(), key=lambda r: (r['subject'], int(r['mock_no'])))); print(sub, sum(k[0] == sub for k in have), 'mocks in mocks.csv')


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[0] == '--ledger':
        for s in a[1:]:
            ledger(s)
    else:
        build(a[0], [int(x) for x in a[1:]] or list(range(1, 11)))
