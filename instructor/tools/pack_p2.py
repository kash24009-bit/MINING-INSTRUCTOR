#!/usr/bin/env python3
"""pack_p2.py - the shared pack.py with the changes the fresh check of Maths 3, 4, 13 and 6 asked for (lane P2, 26 Dec 2026), until pack.py has them itself.

  python3 instructor/tools/pack_p2.py MAT 13        (same arguments, same files, same gate as pack.py)

 1. The year table counted deleted-syllabus questions (Ch 13: 5.8 compulsory marks in 2024 where 4.2 can be taught), while every other number leaves them out.
 2. A model question without room for its scheme lines was cut after 120 letters: the ladder question stopped before what it asks. It prints whole now.
 3. The title is NCERT's chapter name ("Application of Derivatives"), not the syllabus's.
 4. "Q26(d1)" is the miner's split of one printed question; it reads "Q26 (part 1)".
 5. A code rule may also read the row's data line: put (?#givens) into its keyword part. A case part often names its function only there.
 6. Point 10 named four case parts as if there were no more: "; 4 more in the Bank". Where no part is free it said only "all reserved for mocks": that line falls
    away and leaves its room to scheme lines.
 7. The header says that the twist counts hold the sample papers' questions, and what is shown of a kept question (its form, nothing else).
 8. The miner's drawings in square brackets ("[number line printed: ...]") are notes too.
 9. "warn,<uid>,<text>" in <SUB>-pack-notes.csv: the instructor's warning on a board question whose print or data are wrong; it stands under point 5 of
    its idea and after the question in the Bank.
10. "trap,<pattern code>,<text>" there puts a corrected text in place of a wrong trap note of the registry.
11. A model question chosen by hand ("model,<uid>,") may come from a VI paper although a regular one is free.
12. A twist whose example is the model question says "the model question" and doesn't print its first words a second time (about 100 letters an idea).
Nothing of pack.py is copied: its own text is read, changed in memory and run. A change pack.py already has is skipped; if pack.py has
moved on so far that a place can't be found, this stops and says so."""
import os, sys
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'pack.py')
NOTES = "read_csv(os.path.join(ROOT, f'instructor/packs/{sub}-pack-notes.csv'))"
FIX = [
    ("sum(v.marks(r) for r in rs if r['chapter'] == self.ch)", "sum(v.marks(r) for r in rs if r['chapter'] == self.ch and not v.deleted(r))"),
    ("quote(cand[0], full=False, n=120)", "quote(cand[0])"),
    ("        self.name = next((t['chapter_name'] for t in v.syl.values() if t['chapter'] == ch), '')\n",
     "        self.name = next((t['chapter_name'] for t in v.syl.values() if t['chapter'] == ch), '')\n"
     "        self.name = {'Applications of Derivatives': 'Application of Derivatives', 'Application of the Integrals': 'Application of Integrals',\n"
     "                     'Three-dimensional Geometry': 'Three Dimensional Geometry'}.get(self.name, self.name)      # NCERT's own names\n"
     f"        self.warn = {{r['key']: r['text'] for r in {NOTES} if r['kind'] == 'warn'}}\n"
     f"        self.trap = {{r['key']: r['text'] for r in {NOTES} if r['kind'] == 'trap'}}\n"),
    ("\nTODAY = ", "\n_label = label\n\n\ndef label(r):\n    \"\"\"the miner splits one printed question into (d1), (d2); the paper has no such parts\"\"\"\n"
                  "    return re.sub(r'\\(d(\\d)\\)', r' (part \\1)', _label(r))\n\n\nTODAY = "),
    ("            if c and re.fullmatch(cre, c) and (not kre or re.search(kre, text, re.I)):",
     "            if c and re.fullmatch(cre, c) and (not kre or re.search(kre, text + (' ' + r['givens'] if '(?#givens)' in kre else ''), re.I)):"),
    ("            L.append('10. **Case passages on it:** ' + ('; '.join(sorted({label(C.show(f)) for f in cf if not C.reserved(f)})[:4]) or 'all reserved for mocks') + '.')",
     "            cl = sorted({label(C.show(f)) for f in cf if not C.reserved(f)})\n"
     "            if cl:\n                L.append('10. **Case passages on it:** ' + '; '.join(cl[:4]) + f\"; {len(cl) - 4} more in the Bank\" * (len(cl) > 4) + '.')"),
    ("4 twists: each form asked, simplest first, with one real ", "4 twists: each form asked (sample papers counted in), simplest first, with one real "),
    ("their words, kinds and keys are never shown", "of them only the form (MCQ, proof, ...) is counted with the rest, their words and keys are never shown"),
    ("    return NOTE_RE.sub(sub, t)\n", "    t = NOTE_RE.sub(sub, t)\n"
     "    return re.sub(r'\\[((?:figure|graph|number line|sign chart|sign of|diagram|drawing|curve|sketch)\\b[^\\[\\]]*)\\]', r'*[note: \\1]*', t)\n"),
    ("        if note:\n            L.append(f\"5. **Traps:** {note}.\")",
     "        own = [f\"{label(C.show(f))}: {C.warn[C.show(f)['instance_id']]} *(instructor's note)*\" for f in fs if usable(f) and C.show(f)['instance_id'] in C.warn]\n"
     "        note = ' · '.join([note] * bool(note) + own)\n"
     "        if note:\n            L.append(f\"5. **Traps:** {note}.\")"),
    ("            B.append(f\"- **{quote(f)}**\" + (", "            B.append(f\"- **{quote(f)}**\" + (f\" *[instructor's note: {C.warn[C.show(f)['instance_id']]}]*\" if C.show(f)['instance_id'] in C.warn else '') + ("),
    ("t = clean_trap(v, v.reg[c].get('traps'), set(fs), C.secret)", "t = clean_trap(v, C.trap.get(c) or v.reg[c].get('traps'), set(fs), C.secret)"),
    ("clean_trap(v, v.reg[c].get('traps'), mqf, C.secret)", "clean_trap(v, C.trap.get(c) or v.reg[c].get('traps'), mqf, C.secret)"),
    ("quote(ex[0], full=False, n=70) if k in rich else tag(ex[0])", "'the model question' if ex[0] == (models(fs) or [''])[0] else quote(ex[0], full=False, n=70) if k in rich else tag(ex[0])"),
    ("return sorted(free(reg) or free(fs), key=lambda f:", "return sorted(dict.fromkeys((free(reg) or free(fs)) + [f for f in free(fs) if first(f)]), key=lambda f:"),
]
src = open(P, encoding='utf-8').read()
for old, new in FIX:
    if new in src:
        continue
    if src.count(old) != 1:
        sys.exit(f'pack.py has changed at a place this tool mends ({src.count(old)} times there): look at pack_p2.py before building\n  ' + old[:140])
    src = src.replace(old, new)
exec(compile(src, P, 'exec'), {'__name__': '__main__', '__file__': P, '__doc__': ''})
