"""show_ideas.py <CH> [idea number ... | codes]   (run from the root of a copy of the repository)
Every idea of the chapter as pack.py places the questions, with every question under it. A reserved or held question prints as its
idea's count only (no uid, no text, no kind): she can read the output, and she sits those papers herself."""
import sys, os, re, collections, csv
ROOT = os.getcwd(); sys.path.insert(0, os.path.join(ROOT, 'instructor/tools'))
import pack
from milib import *
ch = sys.argv[1]; want = [a for a in sys.argv[2:]]
C = pack.Chapter('CHE', ch); v = C.v
held = set()
hp = os.path.join(ROOT, 'instructor/ledgers/held-2027.csv')
if os.path.exists(hp):
    held = {x for r in csv.DictReader(open(hp, encoding='utf-8')) for x in r.values() if x in v.by}
heldf = {v.family(v.by[u]) for u in held}
g = collections.OrderedDict()
for f in C.fams:
    (sno, sname), name, key = C.idea_of(f)
    g.setdefault((name,), []).append((sno, sname, f))
def sk(s):
    return [int(x) if x.isdigit() else 0 for x in s.split('.')] if s != '?' else [99]
def main(l):
    c = collections.Counter(x[0] for x in l); return sorted(c, key=lambda s: (-c[s], sk(s)))[0]
order = sorted(g, key=lambda k: (sk(main(g[k])), C.order.get(k[0], 10**6), -len(g[k])))
for n, k in enumerate(order, 1):
    l = g[k]; sec = main(l); sn = next(x[1] for x in l if x[0] == sec)
    secs = collections.Counter(x[0] for x in l)
    print(f"\n## {n}. {k[0]}  | §{sec} {sn} | {len(l)} questions" + (f"  !! questions sit in several sections: {dict(secs)}" if len(secs) > 1 else ''))
    if want and str(n) not in want and 'all' not in want:
        continue
    rs = collections.Counter()
    for _, _, f in sorted(l, key=lambda x: (v.code_of(v.by[x[2]]), -int(v.by[x[2]]['year']))):
        r = C.show(f); c = v.code_of(v.by[f])
        if C.reserved(f) or f in heldf or v.deleted(v.by[f]):
            rs['deleted topic' if v.deleted(v.by[f]) else 'reserved or held'] += 1; continue
        t = ' '.join(r['stem'].split()); o = ' '.join((r['options'] or '').split())
        print(f"  {f} {c} {v.by[f]['topic_id']} {r['q_type']} [{fmt(v.marks(r) or v.marks(v.by[f]))}]{' FIG' if r['has_figure'] == 'y' else ''}: {t[:190]}" + (f" || {o[:110]}" if o else ''))
    for w, m in rs.items():
        print(f"  ({w}: {m})")
print('\nquestions in all', len(C.fams), '| ideas', len(order))
