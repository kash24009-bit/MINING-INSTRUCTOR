#!/usr/bin/env python3
"""pack_p2.py - pack.py with three mends (lane P2, 25 Dec 2026), until the shared pack.py has them itself.

  python3 instructor/tools/pack_p2.py MAT 03        (same arguments, same files, same gate as pack.py)

1. "The board's words" (point 2) counted the command words of reserved questions too, so the wording of a question kept for a mock stood
   in the Pack. Now only unreserved questions give their words.
2. "MCQ and assertion-reason patterns" counted the keys of reserved assertion-reason questions, so in a chapter with few of them the
   answers of the mock ones could be worked out. Now the keys come from the unreserved ones only; the count stays complete.
3. The model question of an idea was simply the newest written one, so "solve a system by the matrix method", asked twelve times for 5
   marks, showed the one 3-mark question on two lines. Now the newest written question with the idea's usual marks comes first (the
   marks that have carried most in its written questions).
Nothing of pack.py is copied: its own text is read, changed in memory and run. A change that pack.py already has is skipped; if pack.py
has moved on so far that a place can't be found, this stops and says so."""
import os, sys
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'pack.py')
FIX = [
    ("if v.by[f]['command_verb'] and not v.by[f]['command_verb'].startswith('Select the correct'))",
     "if not C.reserved(f) and v.by[f]['command_verb'] and not v.by[f]['command_verb'].startswith('Select the correct'))"),
    ("""if verbs else 'MCQ only ("select the correct answer")') + '.')""",
     """if verbs else 'all reserved for mocks' if (reg or sqp) and all(C.reserved(f) for f in reg + sqp) else 'MCQ only ("select the correct answer")') + '.')"""),
    ("""    for f in allreg:
        r = C.show(f)
        if r['q_type'] == 'AR':
""", """    for f in allreg:
        r = C.show(f)
        if r['q_type'] == 'AR' and not C.reserved(f):
"""),
    ("""assertion-reason: {sum(ar.values()) or 0} with keys " + (', '.join(f'({k}) {n}' for k, n in sorted(ar.items())) or 'none recorded') + '.')""",
     """assertion-reason: {sum(1 for f in allreg if C.show(f)['q_type'] == 'AR')}, keys of the unreserved ones: " + (', '.join(f'({k}) {n}' for k, n in sorted(ar.items())) or 'none recorded') + '.')"""),
    ("""        cand.sort(key=lambda f: (C.show(f)['q_type'] in ('MCQ', 'AR'), C.show(f)['stem'].lstrip().startswith('...'), -int(C.show(f)['year']),""",
     """        usual = collections.Counter()
        for f in reg:
            if v.by[f]['q_type'] not in ('MCQ', 'AR'):
                usual[C.worth(f)] += C.worth(f)
        usual = max(usual, key=lambda m: (usual[m], m)) if usual else 0
        cand.sort(key=lambda f: (C.show(f)['q_type'] in ('MCQ', 'AR'), C.show(f)['stem'].lstrip().startswith('...'), C.worth(f) != usual, -int(C.show(f)['year']),"""),
]
src = open(P, encoding='utf-8').read()
for old, new in FIX:
    if new in src:
        continue
    if src.count(old) != 1:
        sys.exit('pack.py has changed at a place this tool mends: look at pack_p2.py before building\n  ' + old[:120])
    src = src.replace(old, new)
exec(compile(src, P, 'exec'), {'__name__': '__main__', '__file__': P, '__doc__': ''})
