#!/usr/bin/env python3
"""idea_list.py - where a chapter's rules file puts every question, before anything is built (LESSONS L-43: list each idea's questions
by eye after a rules change). Writes nothing.   python3 instructor/tools/idea_list.py MAT 01 02 12 [--full]"""
import collections, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pack import Chapter, sec_key, short  # noqa: E402

args = [a for a in sys.argv[1:] if a != '--full']
for ch in args[1:]:
    C = Chapter(args[0], ch); g = collections.defaultdict(list)
    for f in C.fams:
        (sno, _), idea, _ = C.idea_of(f); g[(sno, idea)].append(f)
    print(f'== {args[0]} Ch {ch} {C.name}: {len(C.fams)} questions, {len(g)} ideas')
    for k in sorted(g, key=lambda k: (sec_key(k[0]) if k[0] != '?' else [99], -len(g[k]))):
        print(f'  {k[0]:7} {len(g[k]):3}  {k[1]}')
        if '--full' in sys.argv:
            for f in g[k]:
                print('            ', f, C.v.code_of(C.v.by[f]), short(C.v.by[f]['stem'], 110))
