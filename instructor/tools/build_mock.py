"""Builds one full mock from the reserve (INSTRUCTOR.md §5.6, MI-03 §5; her decision of 11 Dec 2026:
built ahead, recorded as built, served on the day she sits it).

A mock is one whole board paper from the reserve: the set-1 paper of a reserved series. A real board
paper already fits the 2026-27 blueprint section by section (MI-00), and every question keeps the
board's own internal choice. Each question prints as the board's own print, cropped whole by
crop_paper.py (nothing retyped, so nothing can be reworded); the KEY is the vault's scheme lines,
word for word, for every row of the paper, OR sides included.

    python3 instructor/tools/build_mock.py PHY 6
Writes papers/mocks/Mock <Subject> <n>.md/.pdf, its KEY and plan, runs the gate with --blueprint,
and records the mock in instructor/ledgers/mocks.csv as built (not served).
"""
import os, sys, datetime, collections
from milib import Vault, read_csv, write_csv, fmt, NAMES, LEDGERS, ROOT
import paper, blueprint, mi_gate

OUT = 'papers/mocks'
MOCK_COLS = ['subject', 'mock_no', 'paper', 'series', 'built_on', 'status', 'served_on']
RATE = 180 / 70     # minutes a mark in a 3-hour, 70-mark paper


def build(sub, n):
    v = Vault(sub)
    res = [r for r in read_csv(os.path.join(LEDGERS, 'reserve.csv')) if r['subject'] == sub and r['mock_no'] == str(n)]
    if not res:
        raise SystemExit(f'no reserve rows for {sub} mock {n}')
    series = res[0]['series']
    set1 = sorted({r['paper_code'] for r in res})[0]
    pid = next(r['uid'] for r in res if r['paper_code'] == set1).rsplit('-Q', 1)[0]
    rows = [r for r in v.I if r['paper_id'] == pid]
    reserved = {r['uid'] for r in res}
    stray = [r['instance_id'] for r in rows if r['instance_id'] not in reserved]
    if stray:
        raise SystemExit(f'{pid}: rows not in the reserve: {stray[:6]}')
    secs, _ = blueprint.parse(v.bp[blueprint.SQP[sub]])
    sec_of = {q: (name, a, b, m) for name, a, b, m in secs for q in range(a, b + 1)}
    byq = collections.defaultdict(list)
    for r in rows:
        byq[int(r['q_no'])].append(r)
    missing = [q for q in sec_of if q not in byq]
    if missing or set(byq) - set(sec_of):
        raise SystemExit(f'{pid} does not fit the blueprint: missing {missing}, extra {sorted(set(byq) - set(sec_of))}')
    slots, sections = [], {}
    for q in sorted(byq):
        rs = sorted(byq[q], key=lambda r: (r['side'] or '', r['part'] or '', r['instance_id']))
        name = f'QP-{pid}-Q{q:02d}'
        slots.append((q, rs, {r['instance_id']: 'whole:' + name for r in rs}))
        s, a, b, m = sec_of[q]
        tot = (b - a + 1) * m
        sections[q] = (s, f'Section {s} · Q{a} to Q{b} · {fmt(m)} mark{"s" if m != 1 else ""} each · '
                          f'{fmt(tot)} marks · about {round(tot * RATE)} minutes')
    gi = f'GI-{pid}'
    front = ('Write a confidence mark (1, 2 or 3) beside each answer: your teacher marks your most '
             'confident errors first.\n\n' + paper.img(sub, gi, '16cm'))
    title = f'Mock {NAMES[sub]} {n}'
    out = paper.build(title, v, slots, OUT, 'mock', 180, 70,
                      why=f'reserve mock {n}: board paper {res[0]["year"]} {set1}, whole',
                      extra_front=front, sections=sections)
    base = os.path.join(OUT, title)
    fails = mi_gate.gate(base, sub, 'mock', 70, 180, use_bp=True, v=v)
    if fails:
        raise SystemExit(f'GATE FAIL {fails}: {title} not recorded')
    led = os.path.join(LEDGERS, 'mocks.csv')
    have = [r for r in read_csv(led) if not (r['subject'] == sub and r['mock_no'] == str(n))]
    have.append({'subject': sub, 'mock_no': str(n), 'paper': pid, 'series': series,
                 'built_on': datetime.date.today().isoformat(), 'status': 'built', 'served_on': ''})
    have.sort(key=lambda r: (r['subject'], int(r['mock_no'])))
    write_csv(led, MOCK_COLS, have)
    print(f'BUILT {title}: {pid} ({res[0]["year"]} {set1}), {len(byq)} questions, {len(rows)} KEY items; '
          f'pdf {os.path.getsize(os.path.join(ROOT, str(out["pdf"])))//1024} KB')
    return out


if __name__ == '__main__':
    build(sys.argv[1], int(sys.argv[2]))
