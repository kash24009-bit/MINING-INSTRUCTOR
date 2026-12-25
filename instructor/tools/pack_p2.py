#!/usr/bin/env python3
"""pack_p2.py - the shared pack.py with eight small changes (lane P2, 26 Dec 2026), until pack.py has them itself.

  python3 instructor/tools/pack_p2.py MAT 13        (same arguments, same files, same gate as pack.py)

1. A whole question comes before a part of a case. Bayes' theorem was shown on "(ii) If he selects a green cap ..." (2 marks, half of its
   working in part (i)), while 3-mark questions with the full layout (events named, probabilities, theorem, result) were free.
2. An idea whose regular questions are all kept for papers, or stand on a figure, took none, although a question of a visually-impaired
   paper or of the sample paper was free (Ch 13 "Independent events that all happen", Ch 3 real-life totals). Now that one is shown; its
   label says which paper it is.
3. The keys of assertion-reason questions were counted only when printed in capitals; the 2023 schemes print "(a)", so those were missed.
4. A deleted topic stood under "syllabus limits" with the miner's words "kept for the method layer". It now says that it isn't taught.
5. A value point could name the sample paper by its vault number ("in SQP2627-041-Q35 the events ..."). Such a piece is left out, as pieces
   about one paper already are.
6. The Professor's eye may pick a better model than the newest question: a line "model,<uid>," in <SUB>-pack-notes.csv puts that question
   first in its idea, also when the paper prints a figure beside it that the answer doesn't need (the label still says so).
7. Value points that stand word for word under an earlier idea are pointed at ("as under idea 10") and not printed again: MI-07 §4, trim
   repetition first. In Ch 6 the same 370 letters stood under three ideas, while eleven ideas had no room for their scheme lines.
8. Descriptions the miner gives of a drawing in the scheme ("(sign chart on 0, 2: + between 0 and 2 ...)", "(one brace over the four lines)")
   print as *[note: ...]* like its other notes; they stood there as the board's own words.
Nothing of pack.py is copied: its own text is read, changed in memory and run. A change pack.py already has is skipped; if pack.py has
moved on so far that a place can't be found, this stops and says so."""
import os, sys
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'pack.py')
ONCE = '''    def once(new, before):
        """value points already printed under an earlier idea are pointed at, not printed again"""
        at, head = {}, None
        for l in '\\n'.join(before).splitlines():
            h, m = re.match(r'### (\\d+)\\. ', l), re.match(r'(?:3\\. \\*\\*Value points:\\*\\* |    - )(.{160,})$', l)
            head = h[1] if h else head
            if m and head:
                at.setdefault(m[1], head)
        out = []
        for l in new:
            m = re.match(r'(3\\. \\*\\*Value points:\\*\\* |    - )(.+)$', l)
            out.append(f"{m[1]}{m[2].split(':', 1)[0]}: as under idea {at[m[2]]}." if m and m[2] in at else l)
        return out

'''
FIX = [
    (r"|^read as\b|^see the first\b', re.I)", r"|^read as\b|^see the first\b|\bsign chart\b|^number line\b|\bbrace\b|\bnot a slip\b|\blabelled\b|\bscheme labels\b|\bis not mentioned\b|\bbeside\b', re.I)"),
    ("C.show(f)['q_type'] in PICK, C.show(f)['stem'].lstrip().startswith('...'), C.worth(f) < 1,",
     "C.show(f)['q_type'] in PICK, C.show(f)['stem'].lstrip().startswith('...'), bool(C.show(f)['case_id']), C.worth(f) < 1,"),
    ("        self.lead = {r['key']:", "        self.first = {r['key'] for r in read_csv(os.path.join(ROOT, f'instructor/packs/{sub}-pack-notes.csv')) if r['kind'] == 'model'}\n        self.lead = {r['key']:"),
    ("return sorted((f for f in reg if usable(f) and C.show(f)['has_figure'] != 'y' and v.scheme(C.show(f))[1] != 'none'), key=lambda f: (",
     "first = lambda f: C.show(f)['instance_id'] in C.first\n"
     "        free = lambda fs: [f for f in fs if usable(f) and (first(f) or C.show(f)['has_figure'] != 'y') and v.scheme(C.show(f))[1] != 'none']\n"
     "        return sorted(free(reg) or free(fs), key=lambda f: (not first(f), "),
    ("            L.extend(points(k, 1))", "            L.extend(once(points(k, 1), L))"),
    ("        L.extend(points(k, 2 if k in rich else 1))", "        L.extend(once(points(k, 2 if k in rich else 1), L))"),
    ("    def points(k, most):", ONCE + "    def points(k, most):"),
    ("m = re.search(r'\\(([A-D])\\)', next(", "m = re.search(r'\\(([A-Da-d])\\)', next("),
    ("ar[m.group(1)] += 1", "ar[m.group(1).upper()] += 1"),
    ("        if t['limitation'] or nd:\n            L.append(f\"- {t['topic']}: \"",
     "        if t['status'] == 'DELETED':\n            L.append(f\"- {t['topic']}: not in the 2026-27 syllabus, so it isn't taught.\")\n"
     "        elif t['limitation'] or nd:\n            L.append(f\"- {t['topic']}: \""),
    ("'; '.join(s for s in segments(t) if not CITE.search(s))", "'; '.join(s for s in segments(t) if not (CITE.search(s) or re.search(r'\\bSQP\\d{4}-\\d{3}', s)))"),
]
src = open(P, encoding='utf-8').read()
for old, new in FIX:
    if new in src:
        continue
    if src.count(old) != 1:
        sys.exit('pack.py has changed at a place this tool mends: look at pack_p2.py before building\n  ' + old[:120])
    src = src.replace(old, new)
exec(compile(src, P, 'exec'), {'__name__': '__main__', '__file__': P, '__doc__': ''})
