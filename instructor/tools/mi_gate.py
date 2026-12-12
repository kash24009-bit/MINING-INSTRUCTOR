"""The gate (MI-03 §9; INSTRUCTOR.md §5.7). Every paper passes it before it goes out.

  python3 instructor/tools/mi_gate.py "<dir>/<paper name>" --sub PHY --kind mock --total 70 --minutes 180
        [--blueprint] [--retest] [--rate 2.25]

Reads <name>.plan.csv, <name>.pdf and <name> KEY.md, the vault and the ledgers; prints PASS or
FAIL for each of the eleven checks, and exits 1 on any FAIL.
kind: test | sheet | practice | weekly | chapter | mock | prediction
"""
import sys, os, re, argparse, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from milib import Vault, label, fmt, read_csv, LEDGERS, ROOT, reserved_families
from render import pdf_text, skeleton
import blueprint

BAD_IN_PDF = ['\\', '$', '^{', '_{', '�', '??']
ANSWER_WORDS = re.compile(r'\b(Answer\s*:|Ans\s*[.:]|Marking scheme|Scheme lines?|Key\s*:)')


def taught_chapters(sub):
    return {r['chapter'] for r in read_csv(os.path.join(LEDGERS, 'taught.csv')) if r['subject'] == sub}


def gate(base, sub, kind, total, minutes, use_bp=False, retest=False, rate=None, v=None, quiet=False):
    v = v or Vault(sub)
    base = os.path.join(ROOT, base) if not os.path.isabs(base) else base
    plan = read_csv(base + '.plan.csv')
    res = collections.OrderedDict()

    def put(n, ok, msg=''):
        res[n] = (ok, msg)

    rows = [(p, v.by.get(p['uid'])) for p in plan]
    # 1 marks and sections
    counted = [(p, r) for p, r in rows if r and r['side'] != 'B']   # an OR question counts once
    tot = sum(float(p['marks']) for p, r in counted)
    msg = f'marks {fmt(tot)} of {fmt(total)}'
    ok = abs(tot - total) < 1e-9
    if use_bp and ok:
        secs, _ = blueprint.parse(v.bp[blueprint.SQP[sub]])
        got = collections.defaultdict(lambda: [set(), 0.0])
        for p, r in counted:
            got[p['section']][0].add(p['slot'])
            got[p['section']][1] += float(p['marks'])
        for name, a, b, m in secs:
            want_n, want_m = b - a + 1, (b - a + 1) * m
            g = got.get(name, [set(), 0])
            if len(g[0]) != want_n or abs(g[1] - want_m) > 1e-9:
                ok = False
                msg += f'; section {name}: {len(g[0])} questions, {fmt(g[1])} marks (blueprint {want_n}, {fmt(want_m)})'
    put(1, ok, msg)
    # 2 real uids, right labels
    bad = [p['uid'] for p, r in rows if not r or p['label'] != label(r)]
    put(2, not bad, 'unknown uid or wrong label: ' + ', '.join(bad[:6]) if bad else f'{len(rows)} items')
    # 3 not served before (families)
    served = read_csv(os.path.join(LEDGERS, 'served.csv'))
    sfam = {v.family(v.by[s['uid']]) for s in served if s['uid'] in v.by}
    bad = [p['uid'] for p, r in rows if r and v.family(r) in sfam]
    put(3, retest or not bad, ('served before: ' + ', '.join(bad[:6])) if bad else 'none served before')
    # 4 reserve, VI, deleted
    rfam = reserved_families(v)
    msgs = []
    if kind not in ('mock', 'prediction'):
        b = [p['uid'] for p, r in rows if r and v.family(r) in rfam]
        if b:
            msgs.append('reserved for mocks: ' + ', '.join(b[:6]))
    b = [p['uid'] for p, r in rows if r and r.get('vi_alt') == 'y']
    if b:
        msgs.append('visually-impaired alternative: ' + ', '.join(b[:6]))
    b = [p['uid'] for p, r in rows if r and v.deleted(r)]
    if b:
        msgs.append('deleted or unverified syllabus: ' + ', '.join(b[:6]))
    put(4, not msgs, '; '.join(msgs) or 'reserve, VI and syllabus clean')
    # 5 taught
    if kind in ('mock', 'prediction'):
        put(5, True, 'a mock covers the whole syllabus (sat after the first pass)')
    else:
        tc = taught_chapters(sub)
        b = [p['uid'] for p, r in rows if r and r['chapter'] not in tc]
        put(5, not b, ('not taught: ' + ', '.join(b[:6])) if b else 'all taught')
    # 6 figures and images
    miss = []
    for p, r in rows:
        if not r:
            continue
        if p['print'] == 'whole':
            if not p['printed'] or not os.path.exists(os.path.join(ROOT, 'figures', sub, p['printed'] + '.png')):
                miss.append(p['uid'] + ' (whole-question crop)')
            continue
        if p['print'] == 'image':
            if not os.path.exists(os.path.join(ROOT, 'figures', sub, f"Q-{r['instance_id']}.png")):
                miss.append(p['uid'] + ' (question image)')
            continue
        if r['case_id'] and not os.path.exists(os.path.join(ROOT, 'figures', sub, f"CASE-{r['case_id']}.png")):
            miss.append(p['uid'] + ' (case passage)')
        for f in v.figs.get(r['instance_id'], []):
            if f.get('printed_or_demanded', 'printed') != 'demanded' and not os.path.exists(os.path.join(ROOT, 'figures', sub, f['figure_id'] + '.png')):
                miss.append(f['figure_id'])
    put(6, not miss, ('crop missing: ' + ', '.join(sorted(set(miss))[:8])) if miss else 'every figure has its crop')
    # 7 KEY
    key = open(base + ' KEY.md', encoding='utf-8').read() if os.path.exists(base + ' KEY.md') else ''
    b = []
    if not key.startswith('---') or "Don't open it before" not in key:
        b.append('KEY top line missing')
    for p, r in rows:
        if r and p['label'] not in key:
            b.append('no KEY entry: ' + p['uid'])
        elif r and v.scheme(r)[1] == 'none' and kind != 'practice':
            seg = key.split(p['label'], 1)[1][:400]
            if not re.search(r'INFERRED|TRANSFERRED|key by the instructor', seg):
                b.append('no scheme lines and no label: ' + p['uid'])
    # an alternative method or note prints once per item, not after every step
    for blk in re.split(r'\n(?=\*\*[^*]+\*\* · )', key):
        alts = re.findall(r'\(also accepted: (.*?)\)\n', blk)
        if len(alts) != len(set(alts)):
            b.append('alternative repeated in: ' + blk.split('\n', 1)[0][:60])
    if os.path.exists(base + ' KEY.pdf'):
        kb = [x for x in BAD_IN_PDF if x in pdf_text(base + ' KEY.pdf')]
        if kb:
            b.append('KEY PDF broken: ' + ', '.join(map(repr, kb)))
    put(7, not b, '; '.join(b[:6]) or 'a KEY entry for every item')
    # 8 OR pairs whole
    cp = collections.defaultdict(set)
    for p, r in rows:
        if r and r['choice_pair_id']:
            cp[r['choice_pair_id']].add(r['instance_id'])
    b = []
    for c, have in cp.items():
        pid = next(iter(have)).rsplit('-Q', 1)[0]
        need = {r['instance_id'] for r in v.I if r['choice_pair_id'] == c and r['paper_id'] == pid}
        if need - have:
            b.append(c)
    put(8, not b, ('OR pair broken: ' + ', '.join(b)) if b else f'{len(cp)} OR pairs whole')
    # 9 time
    rate = rate or (180 / 70 if kind == 'mock' else 2.25)
    need = tot * rate
    put(9, minutes + 1e-9 >= need - 0.5, f'{minutes} minutes for {fmt(tot)} marks (needs about {need:.0f})')
    # 10 PDF renders
    pdf = base + '.pdf'
    if not os.path.exists(pdf):
        put(10, False, 'no PDF')
        txt = ''
    else:
        txt = pdf_text(pdf)
        b = [x for x in BAD_IN_PDF if x in txt]
        if ANSWER_WORDS.search(txt):
            b.append('answer words: ' + ANSWER_WORDS.search(txt).group(0))
        put(10, not b, ('broken: ' + ', '.join(map(repr, b))) if b else 'clean text, no answers')
    # 11 the words are the vault's
    S = skeleton(txt)
    b = []
    fled = os.path.join(LEDGERS, 'figures.csv')
    cropped = {f['figure_id'] for f in read_csv(fled)} if os.path.exists(fled) else set()
    for p, r in rows:
        if r and p['print'] == 'whole':
            # the board's own print of this very question, cropped and logged
            # QP-: cropped whole with the board's number (mocks); QN-: without it (renumbered papers, crop_question.py)
            if p['printed'] not in (f"{x}-{r['paper_id']}-Q{int(r['q_no']):02d}" for x in ('QP', 'QN')) or p['printed'] not in cropped:
                b.append(p['uid'] + ' (whole crop is not this question)')
            continue
        if not r or p['print'] != 'text':
            continue
        if ' '.join(p['printed'].split()) not in ' '.join(r['stem'].split()):
            b.append(p['uid'] + ' (plan text is not the vault text)')
            continue
        if skeleton(p['printed'], vault=True, sub=sub) not in S:
            b.append(p['uid'])
        for o in [x for x in r['options'].split(' | ') if x.strip()]:
            if skeleton(re.sub(r'^\s*[A-D]\)', '', o), vault=True, sub=sub) not in S:
                b.append(p['uid'] + ' (an option)')
                break
    put(11, not b, ('text differs: ' + ', '.join(b[:6])) if b else 'every item word for word')
    fails = [n for n, (ok, _) in res.items() if not ok]
    if not quiet:
        for n, (ok, m) in res.items():
            print(f"{n:>2} {'PASS' if ok else 'FAIL'}  {m}")
        print('GATE', 'PASS' if not fails else 'FAIL ' + ','.join(map(str, fails)))
    return fails


if __name__ == '__main__':
    a = argparse.ArgumentParser()
    a.add_argument('base')
    a.add_argument('--sub', required=True)
    a.add_argument('--kind', default='test')
    a.add_argument('--total', type=float, required=True)
    a.add_argument('--minutes', type=float, required=True)
    a.add_argument('--blueprint', action='store_true')
    a.add_argument('--retest', action='store_true')
    a.add_argument('--rate', type=float)
    x = a.parse_args()
    sys.exit(1 if gate(x.base, x.sub, x.kind, x.total, x.minutes, x.blueprint, x.retest, x.rate) else 0)
