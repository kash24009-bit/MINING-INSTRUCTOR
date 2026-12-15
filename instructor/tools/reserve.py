"""reserve.py - the mock reserve (INSTRUCTOR.md §2 rule 8, §4 step 6; MI-00 D11; MI-03 §6).
Whole board series (an origin set and its sibling sets), newest year first, main papers only, until TARGET mocks are held.
VI papers and compartment papers are not reserved. A series with any uid already quoted by a Pack (pack_used.csv) or served
(served.csv) is skipped: it is no longer unseen.
Maths and Chemistry (settled 11 Dec 2026, LESSONS L-18): the newest board year is their Packs' only source with scheme lines, so
their reserve takes the newest OTHER board year (Maths: 2025); Chemistry, with one board year, reserves nothing yet.
Usage: python3 instructor/tools/reserve.py PHY MAT CHE   (rewrites those subjects' rows; prints the mocks each can make)"""
import collections, datetime, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from milib import Vault, kind, series, LEDGERS, read_csv, write_csv, fmt  # noqa: E402

TARGET = 10
BP_TOTAL = {'PHY': 70, 'MAT': 80, 'CHE': 70}
COLS = ['subject', 'uid', 'year', 'exam', 'paper_code', 'series', 'section', 'marks', 'chapter', 'q_no', 'side', 'part', 'rel', 'mock_no', 'reserved_on']
OUT = os.path.join(LEDGERS, 'reserve.csv')


def series_list(v):
    cand = collections.defaultdict(list)
    for r in v.I:
        if kind(r) != 'MAIN' or r['exam'] != 'MAIN':
            continue
        cand[(r['year'], series(r['paper_code']))].append(r)
    years = sorted({k[0] for k in cand}, reverse=True)
    return cand, years


def ready(v, rows):
    """A series is mock-ready when its set-1 paper has scheme lines on every row and totals the blueprint marks."""
    s1 = [r for r in rows if r['paper_code'].endswith('/1')]
    if not s1:
        return False, 'no set 1'
    nos = sum(1 for r in s1 if not v.scheme(r)[0])
    tot = v.paper_marks(s1)   # OR once, 'any k of n' at its printed marks (LESSONS L-32)
    if nos:
        return False, f'{nos} rows of set 1 without scheme lines'
    if tot != BP_TOTAL[v.sub]:
        return False, f'set 1 totals {fmt(tot)} marks'
    return True, 'ready'


def build(sub, today=None):
    today = today or datetime.date.today().isoformat()
    v = Vault(sub)
    used = {r['uid'] for r in read_csv(os.path.join(LEDGERS, 'pack_used.csv'))}
    used |= {r['uid'] for r in read_csv(os.path.join(LEDGERS, 'served.csv'))}
    usedfam = {v.family(v.by[u]) for u in used if u in v.by}
    cand, years = series_list(v)
    skip_years = set()
    if sub in ('MAT', 'CHE') and years:
        skip_years = {years[0]}  # the newest year feeds the Packs (MI-00 D11, L-18)
    order = sorted((k for k in cand if k[0] not in skip_years),
                   key=lambda k: (-int(k[0]), [int(x) if x.isdigit() else 99 for x in k[1].split('/')]))
    chosen, rows, notes = [], [], []
    for k in order:
        if len(chosen) >= TARGET:
            break
        if any(v.family(r) in usedfam for r in cand[k]):
            notes.append(f"{k[0]} {k[1]} skipped: a Pack or a paper already used it")
            continue
        chosen.append(k)
        for r in cand[k]:
            rows.append({'subject': sub, 'uid': r['instance_id'], 'year': r['year'], 'exam': r['exam'], 'paper_code': r['paper_code'],
                         'series': k[1], 'section': r['section'], 'marks': fmt(v.marks(r)), 'chapter': r['chapter'], 'q_no': r['q_no'],
                         'side': r['side'], 'part': r['part'], 'rel': r['rel'], 'mock_no': len(chosen), 'reserved_on': today})
    keep = [r for r in read_csv(OUT) if r['subject'] != sub]
    write_csv(OUT, COLS, keep + rows)
    nready = 0
    lines = []
    for i, k in enumerate(chosen, 1):
        ok, why = ready(v, cand[k])
        nready += ok
        lines.append(f"  mock {i}: {k[0]} series {k[1]} ({len({r['paper_code'] for r in cand[k]})} sets, {len(cand[k])} rows): {why}")
    free = [k for k in order if k not in chosen]
    print(f"{sub}: {len(chosen)} series reserved, {nready} ready for a mock now; {len(rows)} rows; "
          f"{len(free)} other main series left free ({', '.join(y + ' ' + s for y, s in free) or 'none'}); "
          f"held back for the Packs: {', '.join(sorted(skip_years)) or 'nothing'}")
    print('\n'.join(lines + notes))
    return chosen, nready


if __name__ == '__main__':
    for s in sys.argv[1:]:
        build(s)
