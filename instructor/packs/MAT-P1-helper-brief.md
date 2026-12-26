# Brief: the idea map of one Maths chapter (for a helper building it)

You build the idea map of ONE chapter of CBSE Class 12 Maths for a "Chapter Pack": the file from which a Professor teaches the chapter
through the board's questions, in NCERT order, section by section and idea by idea. The Pack is printed by code (`pack.py`); the only thing
a person decides is **which idea every board question belongs to and what each idea is called**. If that is right, the Pack is right.

## Your folder
You work ONLY inside your own sandbox (a copy of the repository): `<the session's scratchpad>/ch<NN>`. Never touch
`/home/user/MINING-INSTRUCTOR`, never run git, never push, never run `mi.py save` or `lane.py`. Everything you need is on disk; no internet.

## Read first (in this order, only these)
1. `MI-07-CHAPTER-PACKS.md` (what a Pack is) in your sandbox.
2. The lessons on Packs: `grep -nE '^- \*\*L-(30|31|34|35|41|43)' instructor/LESSONS.md`.
3. Two finished rules files: `instructor/packs/MAT-CH07-rules.csv`, `instructor/packs/MAT-CH08-rules.csv`.
4. `idea_of`, `sec_of`, `code_majority` in `instructor/tools/pack.py` (lines 82 to 150): how a row finds its idea.
5. Every question of your chapter: `python3 instructor/tools/p1_dump.py <your sandbox> <NN> list`
   (columns: R = reserved, uid | year | pattern code | topic | type | marks | papers | stem || options). Read ALL of them; print in slices of
   about 60 lines so that nothing is cut off. The pattern codes' names: `work/vaults/MAT/j/REGISTRY.csv` (columns code, name, asks_you_to).

## How a rule works
`instructor/packs/MAT-CH<NN>-rules.csv`, header `topic_id,keywords,idea`. Rules are tried from top to bottom, first hit wins.
- `*,code:MA-10-020|MA-10-021,<idea>` places every question of these pattern codes. Every question of your chapter has a VERIFIED code, so
  code rules should place everything.
- `*,code:MA-10-002 parabola,<idea>`: the code AND a keyword regex (case-insensitive, searched in stem + options) splits one code between two ideas. Put the
  narrower rule ABOVE the general rule of the same code. A `\|` in a keyword also matches the " | " between MCQ options: write `\|x` style patterns with care.
- A name with a comma in it goes in double quotes (it is CSV).
- An idea may belong to an NCERT section other than its topic's: add a row `MAT,<NN>,idea:<exact idea name>,<section number>,<section name>`
  to `instructor/packs/ncert_sections.csv` (the topic rows for your chapter are already at its end; check them, tell me if one looks wrong).

## What a good idea map is
- An idea is what NCERT teaches as ONE thing: a definition, a formula, a theorem, a method, a type of problem. Named the way NCERT (rationalised
  2023-24 and later printing) and a Class 12 student would name it, with the formula in the name where that helps, e.g. "Shortest distance between two skew
  lines: |(a₂ − a₁)·(b₁ × b₂)| / |b₁ × b₂|". Plain words, unicode maths (² √ → · × ≤), never a code name, never a machine label, never "MCQ" or "(A-R)" in a name:
  an idea's MCQ, assertion-reason and written forms belong TOGETHER in one idea (the Pack lists its forms itself).
- About 12 to 20 ideas for the chapter. Big enough to matter, narrow enough that all its questions are solved by the same thought. Don't leave an idea with
  one question unless it is truly a thing of its own that NCERT teaches; don't lump two methods together to save a line.
- Every question in the RIGHT idea: read each question, not only its code's name. A code can cover two ideas (L-43): split it with a keyword rule. Parts of case
  questions go to the idea they test, unless the whole case is one kind of its own.
- No "Other ..." heap that a rule could sort. If a question fits nowhere, tell me which and why.
- Ideas inside a section print in order of how many questions they hold; sections print in number order.

## Then
1. Write the rules file (and any `idea:` rows) in your sandbox.
2. `python3 instructor/tools/p1_dump.py <your sandbox> <NN> ideas` and read every idea's list from top to bottom. Fix what is in the wrong
   place. Repeat until every question is where a good teacher would put it.
3. `cd <your sandbox> && python3 instructor/tools/pack.py MAT <NN>`: the gate must say PASS (size up to 34 KB). Then read the finished Pack
   `packs/Maths Ch <NN> Chapter Pack.md` from top to bottom as the Maths Professor would: is each idea's model question a good one, are the names clear, does any
   idea hold a question that is something else?
4. Report back in at most 25 lines: the list of ideas with section numbers and question counts; which codes you split and how; anything wrong in the vault itself
   (a question whose topic, marks, options or scheme line looks wrong: give the uid and what); every line of the finished Pack that reads badly although the idea map is right
   (that is a fault of the tool: quote the line). Never write the wording or answer of a reserved question (R) in the report: uid only.

Be thorough: read every question. Aim to be done in about 15 minutes.
