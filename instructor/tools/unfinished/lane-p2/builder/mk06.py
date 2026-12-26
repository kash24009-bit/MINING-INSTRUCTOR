import csv, io
I = {
 'dydx':  "Rate of change dy/dx of a given formula: dV/dr, velocity dS/dt",
 'rel':   "Related rates: a length, area, volume or slope changing with time",
 'two':   "Two quantities changing together: ladder on a wall, cylinder",
 'ratio': "Find the point or value where rates are in a given ratio",
 'cone':  "Cones filling or emptying: write V in one variable, then differentiate",
 'steps': "First steps of a case on rates: the relation, the formula, its values",
 'const': "Show how one rate varies when another rate is constant",
 'sign':  "Sign of f′(x): show that f is increasing or decreasing",
 'poly':  "Intervals of increase and decrease: polynomials",
 'trig':  "Intervals of increase and decrease: functions with sin, cos, tan",
 'other': "Intervals of increase and decrease: log, eˣ, quotients, roots",
 'param': "Find a constant that makes f increasing or decreasing",
 'crit':  "Critical (stationary) points, and constants found from one",
 'local': "Maxima and minima of a given function: derivative tests and inflexion",
 'maxsl': "Greatest slope of a curve: maximise f′(x)",
 'setup': "Set up the function of a max-min case, differentiate it, put values in",
 'where': "Find where a case's quantity is greatest or least, and its value",
 'word':  "Word problems of maxima and minima, worked from start to end",
 'abs':   "Absolute maximum and minimum on a closed interval",
}
R = [
 ('*', 'uid:2023-6511-Q37-ii', 'cone'),
 ('*', 'code:MA-06-001 cone|conical|slant|funnel|juice', 'cone'),
 ('*', 'code:MA-06-001|MA-06-014|MA-06-035|MA-06-036|MA-06-044', 'rel'),
 ('*', 'code:MA-06-016 with respect to', 'dydx'),
 ('*', 'code:MA-06-016', 'rel'),
 ('*', 'code:MA-06-015|MA-06-018', 'dydx'),
 ('*', 'code:MA-06-012', 'two'),
 ('*', 'code:MA-06-013', 'const'),
 ('*', 'code:MA-06-017|MA-06-034|MA-06-041', 'ratio'),
 ('*', 'code:MA-06-042', 'steps'),
 ('*', r'code:MA-06-002|MA-06-009 (?#givens)\b(sin|cos|tan|cot|sec|cosec)\b', 'trig'),
 ('*', r'code:MA-06-002|MA-06-009 (?#givens)\blog\b|\be ?\^|x ?\^ ?x|/ ?x|/ ?\(|\^\(\d|sqrt', 'other'),
 ('*', 'code:MA-06-002|MA-06-009', 'poly'),
 ('*', 'code:MA-06-003|MA-06-021|MA-06-022|MA-06-037', 'sign'),
 ('*', 'code:MA-06-019|MA-06-020', 'param'),
 ('*', 'code:MA-06-010|MA-06-027|MA-06-040', 'crit'),
 ('*', 'code:MA-06-004|MA-06-005|MA-06-031|MA-06-032|MA-06-038|MA-06-039|MA-06-043', 'local'),
 ('*', 'code:MA-06-028|MA-06-029', 'maxsl'),
 ('*', 'code:MA-06-007|MA-06-008', 'word'),
 ('*', 'code:MA-06-026|MA-06-011', 'where'),
 ('*', 'code:MA-06-033 maximum|minimum|greatest|least', 'where'),
 ('*', 'code:MA-06-006|MA-06-030', 'abs'),
 ('T-06-01', '.', 'steps'),
 ('T-06-02', '.', 'sign'),
 ('T-06-03', '.', 'setup'),
 ('T-06-04', '.', 'setup'),
]
S62, S63, S64, S641 = ('6.2', 'Rate of Change of Quantities'), ('6.3', 'Increasing and Decreasing Functions'), ('6.4', 'Maxima and Minima'), ('6.4.1', 'Maximum and Minimum Values of a Function in a Closed Interval')
T = [('T-06-01', *S62), ('T-06-02', *S63), ('T-06-03', *S64), ('T-06-04', *S64)]
order = [(k, S62) for k in ('dydx', 'rel', 'two', 'ratio', 'cone', 'steps', 'const')] + [(k, S63) for k in ('sign', 'poly', 'trig', 'other', 'param')] \
      + [(k, S64) for k in ('crit', 'local', 'maxsl', 'setup', 'where', 'word')] + [('abs', S641)]
assert {k for k, _ in order} == set(I) == {i for _, _, i in R}
with open('instructor/packs/MAT-CH06-rules.csv', 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f, lineterminator='\n'); w.writerow(['topic_id', 'keywords', 'idea'])
    for t, k, i in R: w.writerow([t, k, I[i]])
p = 'instructor/packs/ncert_sections.csv'
rows = [r for r in csv.reader(io.StringIO(open(p, encoding='utf-8', newline='').read())) if r and not (r[0] == 'MAT' and r[1] == '06')]
rows += [['MAT', '06', t, a, b] for t, a, b in T] + [['MAT', '06', 'idea:' + I[k], *s] for k, s in order]
with open(p, 'w', encoding='utf-8', newline='') as f:
    csv.writer(f, lineterminator='\n').writerows(rows)
print(len(R), 'rules,', len(I), 'ideas; longest name', max(len(x) for x in I.values()))
