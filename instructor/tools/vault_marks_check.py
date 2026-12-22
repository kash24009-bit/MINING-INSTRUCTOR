# Vault marks check (instructor audit, 15 Dec 2026): per question (OR counted once per side), PRINTED scheme-line marks against the printed question marks.
# Usage: python3 instructor/tools/vault_marks_check.py <MAT|CHE>
import sys, os, re, collections
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mi import load_table
def fnum(x):
    try: return float(x)
    except: return None
sub = sys.argv[1]
I = load_table(sub, 'l1/INSTANCES.csv'); S = load_table(sub, 'l1/STEP-AWARDS.csv')
steps = collections.defaultdict(list)
for s in S:
    if s['provenance']=='PRINTED': steps[s['instance_id']].append(s)
Q = collections.defaultdict(list)
for r in I:
    if r['vi_alt']=='y' or r['rel']!='origin': continue
    Q[(r['paper_id'], r['q_no'])].append(r)
bad = collections.defaultdict(list)
for k, rows in Q.items():
    if not any(steps[r['instance_id']] for r in rows): continue
    qm = max((fnum(r['q_marks_printed']) or 0) for r in rows)
    for side in ('A','B'):
        use = [r for r in rows if r['side'] in ('', side)]
        if side=='B' and not any(r['side']=='B' for r in rows): continue
        if not use: continue
        nost = [r['instance_id'] for r in use if not steps[r['instance_id']]]
        tot = sum(fnum(s['marks']) or 0 for r in use for s in steps[r['instance_id']])
        if abs(tot-qm) > 1e-6:
            bad[k[0][:4]].append((k, side, qm, tot, nost[:3]))
for y in sorted(bad):
    print(y, len(bad[y]))
    for x in bad[y][:12]: print('   ', x)
