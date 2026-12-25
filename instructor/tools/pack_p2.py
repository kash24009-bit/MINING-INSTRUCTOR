#!/usr/bin/env python3
"""pack_p2.py - the shared pack.py with two changes to how the model question is picked (lane P2, 26 Dec 2026), until pack.py has them itself.

  python3 instructor/tools/pack_p2.py MAT 13        (same arguments, same files, same gate as pack.py)

1. A whole question comes before a part of a case. Bayes' theorem was shown on "(ii) If he selects a green cap ..." (2 marks, half of its
   working in part (i)), while 3-mark questions with the full layout (events named, probabilities, theorem, result) were free.
2. An idea whose regular questions are all kept for papers, or stand on a figure, took none, although a question of a visually-impaired
   paper or of the sample paper was free (Ch 13 "Independent events that all happen", Ch 3 real-life totals). Now that one is shown; its
   label says which paper it is.
Nothing of pack.py is copied: its own text is read, changed in memory and run. A change pack.py already has is skipped; if pack.py has
moved on so far that a place can't be found, this stops and says so."""
import os, sys
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'pack.py')
FIX = [
    ("C.show(f)['q_type'] in PICK, C.show(f)['stem'].lstrip().startswith('...'), C.worth(f) < 1,",
     "C.show(f)['q_type'] in PICK, C.show(f)['stem'].lstrip().startswith('...'), bool(C.show(f)['case_id']), C.worth(f) < 1,"),
    ("return sorted((f for f in reg if usable(f) and C.show(f)['has_figure'] != 'y' and v.scheme(C.show(f))[1] != 'none'), key=lambda f: (",
     "free = lambda fs: [f for f in fs if usable(f) and C.show(f)['has_figure'] != 'y' and v.scheme(C.show(f))[1] != 'none']\n"
     "        return sorted(free(reg) or free(fs), key=lambda f: ("),
]
src = open(P, encoding='utf-8').read()
for old, new in FIX:
    if new in src:
        continue
    if src.count(old) != 1:
        sys.exit('pack.py has changed at a place this tool mends: look at pack_p2.py before building\n  ' + old[:120])
    src = src.replace(old, new)
exec(compile(src, P, 'exec'), {'__name__': '__main__', '__file__': P, '__doc__': ''})
