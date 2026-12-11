"""The gate's own test (MI-03 §9; PROGRESS Setup 8). A good paper must PASS every check, and each
broken copy must FAIL exactly the check it breaks. Run: python3 instructor/tools/test_gate.py"""
import sys, os, shutil, csv, tempfile, pathlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from milib import Vault, ROOT, LEDGERS, read_csv, write_csv, label
import paper, mi_gate

v = Vault('MAT')
OUT = 'instructor/tools/sample/gate-test'
GOOD = [('1', ['2026-6511-Q07']), ('2', ['2026-6531-Q21']), ('3', ['2026-6521-Q23A', '2026-6521-Q23B'])]


def make(name, slots, total=5, minutes=15):
    sl = [(s, [v.by[u] for u in us], {}) for s, us in slots]
    return paper.build(name, v, sl, OUT, 'practice', minutes, total)


def run(name, kind='practice', total=5, minutes=15):
    return mi_gate.gate(os.path.join(OUT, name), 'MAT', kind, total, minutes, v=v, quiet=True)


def edit_plan(name, fn):
    p = os.path.join(ROOT, OUT, name + '.plan.csv')
    rows = read_csv(p)
    fn(rows)
    write_csv(p, paper.PLAN_COLS, rows)


results = []


def expect(case, fails, want):
    ok = fails == want
    results.append(ok)
    print(f"{'ok ' if ok else 'BAD'} {case}: fails {fails or 'none'} (expected {want or 'none'})")


make('good', GOOD)
expect('good paper', run('good'), [])
expect('wrong total', run('good', total=6), [1])
expect('too few minutes', run('good', minutes=8), [9])
make('served', GOOD + [('4', ['2026-6511-Q21A', '2026-6511-Q21B'])], total=7)
expect('served item', run('served', total=7, minutes=20), [3])
make('reserved', GOOD + [('4', ['2025-6511-Q05'])], total=6)
expect('reserved item outside a mock', run('reserved', total=6), [4])
expect('reserved item in a mock', run('reserved', kind='mock', total=6, minutes=16), [])
make('untaught', GOOD + [('4', ['SQP2627-041-Q04'])], total=6)
expect('untaught chapter', run('untaught', total=6), [5])
make('figure', GOOD + [('4', ['SQP2627-041-Q27'])], total=8)
expect('figure without its crop', run('figure', total=8, minutes=20), [6])
make('orhalf', [('1', ['2026-6511-Q07']), ('2', ['2026-6521-Q23A'])], total=3)
expect('OR pair broken', run('orhalf', total=3, minutes=8), [8])
make('label', GOOD)
edit_plan('label', lambda rows: rows[0].__setitem__('label', 'Board 2026 · 65/1/1 · Q99'))
expect('wrong label', run('label'), [2, 7])
make('nokey', GOOD)
k = os.path.join(ROOT, OUT, 'nokey KEY.md')
open(k, 'w').write(open(k).read().replace(label(v.by['2026-6531-Q21']), 'removed'))
expect('KEY entry missing', run('nokey'), [7])
make('reword', GOOD)
edit_plan('reword', lambda rows: rows[1].__setitem__('printed', 'Find dy/dx at t = 2 when x = t + 1/t.'))
expect('reworded text', run('reword'), [11])
make('rawtex', GOOD)
md = os.path.join(ROOT, OUT, 'rawtex.md')
open(md, 'a').write('\n\\verb|$x^{2}$|\n')
from render import render
render(md)
expect('raw maths in the PDF', run('rawtex'), [10])
print('GATE TEST', 'PASS' if all(results) else 'FAIL', f'({sum(results)} of {len(results)} cases)')
sys.exit(0 if all(results) else 1)
