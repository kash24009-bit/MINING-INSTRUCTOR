#!/usr/bin/env python3
"""list_questions.py <repo> <ch> [scheme]: every UNRESERVED question of a Physics chapter (text, code, idea, scheme) for reading the idea map.
Reserved questions (mocks) are only counted, never printed."""
import sys, os, collections
repo, ch = sys.argv[1], sys.argv[2]
sys.path.insert(0, os.path.join(repo, 'instructor/tools'))
import pack
from milib import *
C = pack.Chapter('PHY', ch); v = C.v
g = collections.OrderedDict()
for f in C.fams:
    (s, sn), nm, key = C.idea_of(f)
    g.setdefault((tuple(pack.sec_key(s)) if s != "?" else (99,), s, sn, nm), []).append(f)
for k in sorted(g, key=lambda k: (k[0], -len(g[k]))):
    fs = g[k]; un = [f for f in fs if not C.reserved(f) and not v.deleted(v.by[f])]
    print(f"\n#### §{k[1]} {k[2]} | {k[3]} | {len(fs)} questions, {len(un)} unreserved, {sum(C.reserved(f) for f in fs)} reserved, {sum(v.deleted(v.by[f]) for f in fs)} deleted")
    for f in sorted(un, key=lambda f: (v.code_of(v.by[f]), f)):
        r = C.show(f); o = v.by[f]
        st, _ = v.scheme(r)
        if not st: st, _ = v.scheme(o)
        print(f"- {f} | {v.code_of(o)} | {o['topic_id']} | {r['q_type']} {fmt(v.marks(r) or v.marks(o))}m | {label(r)} | {' '.join(r['stem'].split())}" + (f" || {' '.join(r['options'].split())}" if r['options'] else '') )
        if len(sys.argv) > 3 and sys.argv[3] == 'scheme':
            for s in st: print('      >', ' '.join(s['step_text'].split()), f"[{s['marks']}]")
