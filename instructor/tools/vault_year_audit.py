"""vault_year_audit.py - structural audit of one mined year against the other mined years (instructor audit, 22 Dec 2026).
Usage: python3 instructor/tools/vault_year_audit.py <MAT|CHE|PHY> <year>
Checks, on whole questions (a shuffled part takes its origin's scheme lines, so a question mixing new and shuffled parts is
not a false alarm): scheme marks against printed marks, scheme coverage, codes, figures, chapters present, depth per paper."""
import collections, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from milib import Vault, kind, fmt  # noqa: E402
sub, year = sys.argv[1], sys.argv[2]
v = Vault(sub)
num = lambda x: float(x) if x and x.replace('.', '', 1).isdigit() else 0.0
Y = [r for r in v.I if r['year'] == year and r['exam'] != 'SQP']
print(f"{sub} {year}: {len(Y)} rows, {len({r['paper_id'] for r in Y})} papers; origin {sum(r['rel'] == 'origin' for r in Y)}, "
      f"copies {sum(r['rel'] in ('shuffle', 'variant') for r in Y)}")
print('kinds:', dict(collections.Counter(kind(v.by[u]) for u in {r['paper_id']: r['instance_id'] for r in Y}.values())))
print('rows with no scheme line (own or origin):', [r['instance_id'] for r in Y if not v.scheme(r)[0]])
print('rows with no VERIFIED pattern code:', [r['instance_id'] for r in Y if not v.code_of(r)])
print('rows whose copy text differs from its origin:', sum(1 for r in Y if r['rel'] == 'shuffle' and r['stem'] != v.by[v.family(r)]['stem']))
print('rows needing a figure with no FIGURES row (own or origin):', [r['instance_id'] for r in Y if r['has_figure'] == 'y'
      and not v.figs.get(r['instance_id']) and not v.figs.get(v.family(r))])
print('empty stems:', [r['instance_id'] for r in Y if not r['stem'].strip()], '· MCQ without options:',
      [r['instance_id'] for r in Y if r['q_type'] == 'MCQ' and not r['options'].strip()])
Q = collections.defaultdict(list)
for r in Y:
    if r.get('vi_alt') != 'y':
        Q[(r['paper_id'], r['q_no'])].append(r)
bad, anyk = [], 0
for (p, q), rs in Q.items():
    pm = max(num(r['q_marks_printed']) for r in rs)
    for side in ('A', 'B'):
        use = [r for r in rs if r['side'] in ('', side)]
        if not use or (side == 'B' and not any(r['side'] == 'B' for r in rs)):
            continue
        t = sum(num(s['marks']) for r in use for s in v.scheme(r)[0])
        if abs(t - pm) > 1e-6:
            if t > pm and v.any_k(use):
                anyk += 1
            else:
                bad.append(f"{p} Q{q}{side if any(r['side'] for r in rs) else ''}: printed {fmt(pm)}, scheme lines {fmt(t)}")
print(f"questions checked: {len(Q)}; 'any k of n' questions (every part has its own line): {anyk}; other marks differences: {len(bad)}")
for b in bad:
    print('   ', b)
print('depth per main paper, by year (rows · scheme lines on set 1 · figures rows):')
for y in v.board_years():
    m = [r for r in v.I if r['year'] == y and kind(r) == 'MAIN']
    s1 = [r for r in m if r['paper_code'].endswith('/1')]
    n, n1 = len({r['paper_id'] for r in m}), len({r['paper_id'] for r in s1})
    print(f"    {y}: {n} papers · {len(m) / n:.1f} rows · {sum(len(v.steps[r['instance_id']]) for r in s1) / n1:.1f} scheme lines · "
          f"{sum(r['has_figure'] == 'y' for r in m) / n:.1f} figure rows")
ch = collections.defaultdict(lambda: collections.defaultdict(float))
for r in v.I:
    if kind(r) == 'MAIN' and r['side'] != 'B':
        ch[r['chapter']][r['year']] += v.marks(r)
np = {y: len({r['paper_id'] for r in v.I if r['year'] == y and kind(r) == 'MAIN'}) for y in v.board_years()}
print('average marks per main paper by chapter (OR side B left out): ' + ' '.join(v.board_years()))
for c in sorted(ch):
    print(f"    Ch {c}: " + ' · '.join(f"{ch[c][y] / np[y]:.1f}" for y in v.board_years()))
