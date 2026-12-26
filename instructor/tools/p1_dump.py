"""dump.py <root> <chapter> [ideas]  - every question family of a Maths chapter, one line each (reads the vault through milib).
   with 'ideas': grouped under the idea pack.py's rules give it, to read every idea's questions by eye.
   A reserved or held question shows its kind only, never its words (LANES rule 8)."""
import sys, os, collections
root = os.path.abspath(sys.argv[1]); ch = sys.argv[2]; mode = sys.argv[3] if len(sys.argv) > 3 else 'list'
sys.path.insert(0, os.path.join(root, 'instructor/tools'))
from milib import *
import pack
C = pack.Chapter('MAT', ch); v = C.v
def line(f):
    r = v.by[f]
    k = {kind(c) for c in C.copies(f)}
    tag = 'R' if C.reserved(f) else ' '
    opt = (' || ' + ' '.join(r['options'].split())[:230]) if r['options'] else ''
    n = len({c['paper_id'] for c in C.regular(f)})
    said = f"{' '.join(r['stem'].split())[:420]}{opt}"
    if C.reserved(f):   # she sits these herself and can read command output (LANES rule 8): the kind only, never the words
        said = '(kept back) ' + (v.reg.get(v.code_of(r), {}).get('name') or 'no code')
    return f"{tag} {f} | {r['year']} | {v.code_of(r)[-3:]} | {r['topic_id'][-2:]} | {r['q_type']} | {fmt(v.marks(r) or v.marks(C.show(f)))}m | {n}p {'/'.join(sorted(k))}{' FIG' if r['has_figure']=='y' else ''} | {said}"
if mode == 'list':
    for f in sorted(C.fams, key=lambda f: (v.by[f]['topic_id'], v.code_of(v.by[f]), f)):
        print(line(f))
else:
    g = collections.OrderedDict()
    for f in C.fams:
        (sno, sname), iname, ikey = C.idea_of(f)
        g.setdefault(iname, []).append((sno, f))
    def sk(s): return [int(x) if x.isdigit() else 99 for x in s.split('.')]
    order = sorted(g, key=lambda k: (sk(collections.Counter(s for s, _ in g[k]).most_common(1)[0][0]), -len(g[k])))
    for i in order:
        cs = collections.Counter(s for s, _ in g[i]); cc = collections.Counter(v.code_of(v.by[f]) for _, f in g[i])
        print(f"\n### {i}  §{dict(cs)}  n={len(g[i])}  codes={dict(cc)}")
        for _, f in sorted(g[i], key=lambda x: (v.code_of(v.by[x[1]]), x[1])):
            print(line(f))
