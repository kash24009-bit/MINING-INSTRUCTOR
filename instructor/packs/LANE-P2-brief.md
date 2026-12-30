# Lane P2, where it stands (Fri 25 Dec 2026, 11:25 am IST)

**Chapters:** Maths Ch 3, 4, 13, then 6. **Done:** nothing built yet. The four helpers were stopped by the usage limit at 11:11 am before any of them wrote a file.
**Saved here:** `instructor/tools/pack_ideas.py` (lists every question under its idea with the rule that placed it; reserved and held ones masked) and the brief below.
**Facts found by code:** Ch 3 has 175 questions (each once), Ch 4 156, Ch 13 243 (55 of them on the deleted topic T-13-06), Ch 6 265; every one has a VERIFIED pattern code, so `code:` rules can place all of them.
**Asked of lane ONE:** the order of the `idea:` rows in `ncert_sections.csv` as the order of ideas inside a section (being taken into `pack.py`).
**NCERT section numbers:** the web check did not finish. Seen in a search result: 4.4 Minors and Cofactors, 4.5 Adjoint and Inverse of a Matrix. The other numbers in the brief are still to be checked against the rationalised contents list.

**To go on (after the word of lane ONE, tonight after 9:35 pm):** boot, vaults, newest tools (`git checkout FETCH_HEAD -- instructor/tools`, keep `pack_ideas.py`); one copy of the repository per chapter outside it;
`python3 instructor/tools/pack_ideas.py MAT <NN> --codes > dump<NN>.txt` in each; one helper per chapter with the brief below; then build, read, a fresh helper's check, save.

---

# Brief for a chapter helper (Maths, CBSE Class 12, code 041, boards 2027)

You prepare the idea map of ONE chapter, so that `pack.py` can build the chapter's Pack: the book from which Kashvi's Maths Professor takes every
board fact in class. If a question lands under the wrong idea, the Professor teaches something wrong. Accuracy is everything; speed comes second
but matters: the clock runs out, aim to report within about 20 minutes.

## Where you work
Only in your own copy: `/tmp/claude-0/s/486224383322/scratchpad/ch<NN>` (below: YOUR FOLDER). Never touch `/home/user/MINING-INSTRUCTOR`, never commit,
never push, never message anyone, start no helpers of your own. Always `cd` into YOUR FOLDER first (each command: `cd <YOUR FOLDER> && ...`).

You write exactly two things there:
1. `instructor/packs/MAT-CH<NN>-rules.csv` (the rules that put every question under its idea)
2. the lines of your chapter in `instructor/packs/ncert_sections.csv` (append; leave the lines of other chapters as they are)

## Read first (one batch)
- `MI-07-CHAPTER-PACKS.md` (all), `INSTRUCTOR.md` §6.1 (grep for "### 6.1" and read it), in `instructor/LESSONS.md` the lessons L-30, L-34, L-41, L-43
- `instructor/packs/MAT-CH07-rules.csv` and `MAT-CH08-rules.csv`, `ncert_sections.csv`, `packs/Maths Ch 08 Chapter Pack.md` (how a finished one looks)
- in `instructor/tools/pack.py`: `Chapter.idea_of` (how a rule is applied) and `build`
- your chapter's questions: `/tmp/claude-0/s/486224383322/scratchpad/dump<NN>.txt` (every question once, by syllabus topic and pattern code). READ EVERY LINE OF IT.

## How rules work
CSV with the header `topic_id,keywords,idea`. First all `code:` rules in file order (`*,code:MA-03-002|MA-03-017[ <regex on stem and options>],<idea>`: the
row's VERIFIED pattern code must match in full, and the regex after the space, if any, must be found in stem + options, case ignored). Then, only for a row no
`code:` rule took, the keyword rules of its own topic_id in file order; `T-03-01,.,Other ...` is a catch-all. Every question of the four chapters HAS a verified
code, so `code:` rules can place everything; still add keyword rules or a last `.` rule per topic as a safety net. A `\|` in a regex also matches the " | "
between MCQ options (write `\|x`). A comma inside a field needs quotes round the field. Regexes run on the vault's one-line maths (x^2, sqrt(3), [[1, 2], [3, 4]], A^(-1), A').

## The ideas
- Each idea = one thing NCERT teaches in one place: a definition, a theorem or property, a method, a formula, a type of problem. Name it the way NCERT names it, in plain
  words a student and her Professor use, at most about 75 characters, no code names, no "(MCQ)", no "other". The name also stands in a table, so make it self-explanatory.
- NCERT order: section by section, and inside a section in the order in which NCERT teaches the ideas.
- About 14 to 22 ideas for a chapter: a separate idea when NCERT teaches it separately or when the board asks it in its own recognisable way and it is asked often
  enough to matter; never split one idea into two only because one is an MCQ and the other a long answer (the Pack itself shows the forms of each idea). An MCQ code and a
  written code on the same thing belong together. Never one idea that is a heap of different things.
- A pattern code can hold two different things: open every code with more than a handful of questions, read them, and split with `code:` + regex when needed. If the miner's
  code or topic is wrong for a question, let a regex rule place it where NCERT teaches it, and tell me in your report.
- Case-study parts go under the idea they test (a part "find P(A|B)" belongs to conditional probability), not under a "case" idea, unless the parts only
  make sense as a real-life modelling step (then an idea such as "Write the situation of a case as matrices" is right).
- Deleted-syllabus questions (marked DELETED in the dump) get an idea of their own, so they never mix with taught ones; the Pack then only counts them.
- Reserved questions show as "(reserved or held)": place them by their code. NEVER look up, print or quote their text, their paper or their number: Kashvi sits those papers
  herself and can read every command's output. If a regex splits a code, use words general enough that the reserved ones of that code fall right too; the tool shows which
  rule took each of them.

## `ncert_sections.csv` lines
Columns `subject,chapter,topic_id,section_no,section_name`. First one line per syllabus topic (`MAT,<NN>,T-<NN>-01,...`), then ONE LINE FOR EVERY IDEA, IN NCERT ORDER:
`MAT,<NN>,"idea:<exact idea name>",<section number>,<section name>`. The order of these `idea:` lines is the order in which the Pack will teach the ideas inside a section, so
think about it as NCERT does. Section numbers and names are those of the current rationalised printing:
- Ch 3: 3.2 Matrix · 3.3 Types of Matrices (Equality of matrices is inside it) · 3.4.1 Addition of Matrices · 3.4.2 Multiplication of a Matrix by a Scalar · 3.4.5 Multiplication of Matrices ·
  3.4.6 Properties of Multiplication of Matrices · 3.5 Transpose of a Matrix · 3.6 Symmetric and Skew Symmetric Matrices · 3.7 Invertible Matrices
- Ch 4: 4.2 Determinant · 4.3 Area of a Triangle · 4.4 Minors and Cofactors · 4.5 Adjoint and Inverse of a Matrix · 4.6 Applications of Determinants and Matrices
- Ch 13: 13.2 Conditional Probability · 13.2.1 Properties of Conditional Probability · 13.3 Multiplication Theorem on Probability · 13.4 Independent Events ·
  13.5.1 "Partition of a Sample Space; Theorem of Total Probability (13.5.2)" · 13.5.2 "Bayes' Theorem (stated in 13.5 right after the theorem of total probability, 13.5.2)"
- Ch 6: 6.2 Rate of Change of Quantities · 6.3 Increasing and Decreasing Functions · 6.4 Maxima and Minima · 6.4.1 Maximum and Minimum Values of a Function in a Closed Interval
Use a section number with digits and dots only.

## Steps
1. Read the whole dump. Write down your idea list, then the rules, then the section lines.
2. `python3 instructor/tools/pack_ideas.py MAT <NN>` lists every idea with every question under it and the rule that took it. Read ALL of it, question by question: is this question really
   about this idea? Fix the rules until every single one is right, no idea is called "Other …", and no question reaches a catch-all.
3. `python3 instructor/tools/pack.py MAT <NN>` builds `packs/Maths Ch <NN> Chapter Pack.md` and its Bank and runs the gate. Read the finished Pack from top to bottom as her Professor would.
   Is any idea illustrated with a question that is not about it? Is a trap note printed under the wrong idea? Does a name read badly? Fix rules and names, build again, read again.
4. Report back (your last message, at most 60 lines): the final idea list in order with section number and question count; which codes you split and why; every question whose code or topic
   in the vault looks wrong (its label, unreserved ones only); anything in a stem or scheme line that looks like a mistake in the vault (label, what, why), unreserved only; what the
   gate said and the Pack's size; anything in the Pack that reads badly because of the tool itself (say which line and what you would change); anything you are unsure about.
   Also say that both files are written and valid.

---

# Round two, where it stands
- **Sat 26 Dec, 2:20 am:** merged `pack.py` taken in (623a2a8). Ch 13 rules and NCERT sections written (20 taught ideas and the deleted topic, 243 questions, each split read by eye). NCERT's own headings seen in a web search: 6.4.1, 13.2.1, 13.5.1, 13.5.2 (the NCERT site itself can't be opened from here). Next: rebuild 3 and 4, build 13, read, check; then the rules for Ch 6.
- **Sat 26 Dec, 2:35 am:** Ch 3, 4 and 13 built with the merged tool, read from top to bottom, mended (`pack_p2.py` holds six small changes for the shared `pack.py`; `MAT-pack-notes.csv` the data lines of the case parts and two chosen model questions). A fresh check of the three is running. Ch 6: rules and sections written (21 ideas, 265 questions, each open one read by eye). Next: build Ch 6, read, mend what the check finds, second check for Ch 6.
- **Sat 26 Dec, 7:20 am:** all eight changes are in the shared `pack.py` (3d7ab54), my wrapper is gone. Ch 3, 4, 13 and 6 rebuilt with it, gate PASS, each read from top to bottom (21, 20, 20 and 19 ideas). The check was cut off at 2:30 am by the usage limit; it goes on now on these files, Ch 6 included. Next: mend what it finds, check again, tell lane ONE.
- **Sat 26 Dec, 7:50 am:** first check of the four chapters done by a helper that built nothing: 60 of 60 quotes, 60 of 60 numbers, 0 kept questions in the files, 48 of 48 placements; its findings are mended (c934f29). Thirteen changes for the shared `pack.py` stand in `pack_p2.py` (list FIX), told to lane ONE. A second, small check of the mended places runs. Next: mend what it finds, rebuild with the shared tool once it holds the changes (the files must come out the same), save, last message to lane ONE, end.
- **Sat 26 Dec, 12:15 pm: paused on Kashvi's word** ("pause. and save.", 12:12 pm, passed on by lane ONE). Ch 3, 4, 13 and 6 are built, checked once and mended; lane ONE has them merged, with all thirteen changes in the shared `pack.py` (`pack_p2.py` is no longer needed). **Left, only when she says resume:** the second small check of the mended places. It was cut off by the usage limit before it reported anything; its brief: numbers, weight lines, Priorities rows and year tables again (`pack_check.py --seed 77`), the secret-question check, the moved and split ideas, the lines "warn", "trap", "model" of `MAT-pack-notes.csv`, every model question whole and right, each Pack read once. The checkers' scripts are in `instructor/tools/unfinished/lane-p2/` (check, check2), the scripts that wrote the rules in `builder`.
