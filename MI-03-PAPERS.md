# MI-03 · Building every paper

*INSTRUCTOR.md §5 and §6 are the specifications; this file adds what building them needs: how items are chosen, the custom test, the predictions, the gate, the files. Where this file only repeats INSTRUCTOR.md, INSTRUCTOR.md's wording rules.*

## 1 · Rules for every paper
- **Real items only, served once.** Every item is a row of a vault (or an NCERT, Exemplar or CFPQ item, or for the stretch set an olympiad or JEE item, read from a file she supplied, MI-02 §6), with its uid and real label. Its text is the vault's `stem`, `options` and case passage as printed, never reworded, never renumbered inside. No slot is filled by inventing; an empty slot is left out and named in the paper's note (INSTRUCTOR.md §2 rule 1).
- **Eligible items** for a paper: taught (Taught Register; a half-taught piece only its taught ideas), syllabus status IN, not reserved (unless the paper is a mock), not served before as unseen (a shuffle or variant of a served item counts as served), not a visually-impaired alternative (`vi_alt = y`), with its figure cropped if it has one, and (board-only papers) with PRINTED scheme lines.
- **Board-only papers** (Chapter Tests, Weekly Tests, mocks, custom tests unless she allows NCERT): board PYQs and the sample paper only, marked by the board's scheme (INSTRUCTOR.md §2 rule 2).
- **Internal choice** is kept as the board printed it: both sides of an OR, or neither.
- **Time** printed beside each section: about 2½ minutes a mark in Physics and Chemistry, 2¼ in Maths (INSTRUCTOR.md §6.3), computed from the marks.
- **Labels.** Practice sheets and stretch sets: each item's label after its text, in small print. Chapter Tests, Weekly Tests, mocks and custom tests read like board papers: no labels on the paper, every label in the KEY.
- **The KEY** is a separate file starting with its top line from INSTRUCTOR.md §2 rule 6 (a test's, a practice sheet's or a stretch set's). For each test item: the answer (Maths simplified to NCERT's answer-key form; Chemistry with every reagent and condition as the scheme prints it), the board-format solution, the scheme's lines with their marks, the usual way marks are lost, and the marking rule for her teacher at the top (INSTRUCTOR.md §5.2). A practice-sheet KEY item fits on a few lines (INSTRUCTOR.md §5.3). Where the scheme lines are TRANSFERRED or INFERRED, or there is no scheme, the KEY says so and the key line reads "key by the instructor, double-checked" after two independent solutions agree (INSTRUCTOR.md §2 rule 5).
- **The plan file.** Every paper has `<paper name>.plan.csv` beside it: slot, subject, uid, label, marks, why chosen (rung +3/+7/+21, red twin, newest taught, older chapter, spec slot, prediction pattern, working line of a met numerical, stretch idea), and the eligibility checks it passed. The subject column lets one plan hold a practice sheet's Maths and Physics items, and splits her practice accuracy by subject. The gate reads it; the weekly report and her `Status.` count from it.

## 2 · How items are chosen (one rule for all papers, recorded in the plan file)
1. Make the eligible pool (§1) for the paper's scope.
2. Fill the slots the spec asks for (type and marks), in this priority: (a) items the paper type requires first (the last few days' pieces for the evening sheet; the rungs due; the red items as twins); (b) for board-only papers, the newest board years first, except reserve items; (c) the most-repeated core (INSTRUCTOR.md §6.3) before rarities; (d) spread: no two items of the same topic and type unless the scope is one topic.
3. Ties break by the uid's order, so the same order on the same data always builds the same paper.
4. Write the plan file, then the paper, then the KEY.

## 3 · The two practice sheets (INSTRUCTOR.md §5.3)
- **The morning sheet:** the pool is the working lines (PRINTED scheme lines, numbers as printed) of every Maths and Physics numerical she has met (`served.csv` and the slips' `solved in class:`), less reserved questions and lines already served. Choose about 20, spread over the six kinds and both subjects, the kinds her lost-mark sources point to first. Each item's KEY answer is the scheme's own next line or result. NCERT and Exemplar lines only from a supplied PDF (MI-02 §6).
- **The evening sheet:** the eligible pool of §1 in Maths and Physics, filled in this order: the last few days' taught pieces, twins of the red items due, at least two older-chapter items, the rungs due (+3, +7, +21). Its size comes from `results.csv` by code (8 to start; 2 more after two sheets in a row at 80% or better), within 60 minutes at §1's time per mark.
- **Results:** her `practice: <right>/<total> · missed <Q…>` goes to `results.csv` (score = right, maximum = total: a count, never marks) and the missed items to `red.csv`; her accuracy per subject comes from the plan file's subject column.

## 4 · Practice sheets on demand, and the weekly stretch set
- **On demand** (her 4 Dec word, MI-00 D3: in any subject): a practice sheet she orders follows the evening sheet's rules (§3): 10 items by default, her number when she gives one, board PYQs first, a KEY of a few lines per item that she checks herself, never totalled by scheme marks.
- **The stretch set** (INSTRUCTOR.md §5.4): per subject, five or six hard items on taught material, from held files only (anything not in a vault is read once into `instructor/ledgers/ncert.csv`; MI-00 D15 says what is held), with exactly one JEE Advanced item or its slot named; the plan file names the ideas each item needs. Its KEY gives the full solution and the idea it needs: official answers where held, else "key by the instructor, double-checked". Every item goes into `stretch.csv`, and into `served.csv` when its set is delivered.

## 5 · Chapter Tests, Weekly Tests, mocks
Exactly INSTRUCTOR.md §5.5 and §5.6 (a Chapter Test opens its class; mocks are not built ahead for now, MI-00 D14). A mock uses the reserve only and the 2026-27 blueprint from the vault's BLUEPRINTS row (MI-00 §3); its KEY is the full marking scheme of the paper. A Weekly Test or mock in a subject with no blueprint yet is not built (INSTRUCTOR.md §4 step 4).

## 6 · The reserve (INSTRUCTOR.md §4 step 6)
`instructor/ledgers/reserve.csv`: uid, subject, year, paper, section, marks, chapter, reserved on. Filled newest year first, main papers first, to the blueprint's slots, about ten mocks per subject. The setup and every weekly report print, computed, how many full mocks each subject's reserve makes now. A reserved item appears in mocks and nowhere else, including packs and model questions.

## 7 · The custom test (her decision 4 Dec 2026)
**Her format, in her words:** "a test of 30 marks … 10 MCQs, 2 five-mark questions and 5 two-mark questions … 17 questions in total."
1. **Read the format** with `python3 tools/mi.py spec "<her words>" --subject <subject>`. It understands `10 MCQ`, `2 AR`, `2×5`, `2 x 5`, `5 two-markers`, `2 five-mark`, `3 three marks`, `1 case` (a 4-mark case study), `1 case 5` and a stated total ("30 marks"). It prints the slots, the number of questions, the sum of marks and the minutes. If her stated total and the sum differ, or a part can't be read, ask her once, in one line, showing the computed sum.
2. **Scope:** the chapters she names, else every piece taught in that subject (Taught Register). **Sources:** board PYQs and the sample paper (board-only) unless she writes `NCERT allowed`. **Minutes:** hers, else computed from the marks (§1).
3. **Layout:** sections in the board's order (MCQ and assertion–reason, then 2-, 3-, case-based and 5-mark), board-style general instructions computed from the spec, the time beside each section; internal choice only if she asks for it (`with choice`).
4. **Slots that can't be filled** from the eligible pool are left out and named in the paper's note, with the computed count of what was available; the test is never padded with an unseen item from the reserve, an untaught chapter or an invented question.
5. **Files:** `papers/<YYYY-MM-DD>/<YYYY-MM-DD> Test <Subject> <marks>m.pdf` and its KEY and plan file, delivered as MI-05.

## 8 · Predictions (INSTRUCTOR.md §6.2; her 4 Dec ask: "the most likely questions of 2027")
- **The watchlist** `instructor/predictions/<subject>.md`: by chapter; every line with its confidence (high, medium, low), its method and its numbers. The methods are INSTRUCTOR.md §6.2's list; with the pattern phase done, the backtested chances of `tools/mining_instructor.py` (MI-04) are the first evidence, and every chance names its calibration ("backtested on 2024, 2025, 2026", or "uncalibrated").
- **Most likely questions** `instructor/predictions/<subject> Most Likely 2027.md`: for each high-confidence pattern, the best real PYQ (newest, clearest, PRINTED scheme), with its source, the evidence line and the confidence. Reserved items are named by pattern only, never printed ("reserved for mocks: don't use").
- **The prediction paper**: a full mock to the blueprint built around the high-confidence patterns, titled "Prediction paper: probabilities, not promises". It may use reserve items, because it is a mock.
- Never "this will come". Never a reason to skip any part of the syllabus (INSTRUCTOR.md §2 rule 9).

## 9 · The gate: every paper, before it goes out (INSTRUCTOR.md §5.7, as code: `instructor/tools/mi_gate.py`)
Built and tested at setup (PROGRESS setup step 8); until it passes its own test, no paper goes out. It reads the paper's plan file, the KEY and the ledgers, and prints PASS or FAIL per line:
1. The marks add up exactly to the spec's total; section counts and marks match the spec or the blueprint.
2. Every item has a real uid present in the loaded vault (or in `ncert.csv`) and a label in the right format.
3. Nothing in `served.csv` as unseen, counting shuffles and variants of served items (unless the order says "retest exact").
4. No reserved item outside a mock or a prediction paper; no visually-impaired alternative; no DELETED or VERIFY-DEL topic.
5. Only taught material (Taught Register), half-taught pieces only for their taught ideas.
6. Every `has_figure = y` item has its crop in `figures/`.
7. A KEY entry for every item; scheme lines for every board item, PRINTED or labelled as TRANSFERRED/INFERRED.
8. Internal-choice pairs whole.
9. The time fits the minutes (computed from the marks).
10. The PDF renders: its extracted text has no broken maths (no `?`, empty boxes or raw LaTeX), and the paper has no answer in it.
11. The paper's text matches the vault's text for every item (no rewording).
12. Practice sheets (INSTRUCTOR.md §5.3): every morning item is a working line of a numerical she has met, its source uid and scheme line (or NCERT or Exemplar page) in the plan file, its numbers exactly as printed, the line not served before; the evening sheet's order (last few days, red twins, two or more older-chapter items, rungs due) and its computed size; Maths and Physics only; both sheets within their minutes.
13. Stretch sets (INSTRUCTOR.md §5.4): five or six items per subject, taught only, each from a held file, exactly one JEE Advanced item or its slot named in the note.
Fix every FAIL at its cause, run the gate again, then deliver. Every mistake goes into `instructor/LESSONS.md` with its fix (INSTRUCTOR.md §5.7).

## 10 · Files and the PDF
- Names and places exactly as INSTRUCTOR.md §3.3 (`papers/<YYYY-MM-DD>/…`, a PDF plus a Markdown copy, each KEY separate; packs in `packs/`). The custom test, the practice sheet and the predictions use the names in §7 and §8.
- The PDF pipeline is built once at setup (INSTRUCTOR.md §4 step 8): A4, print-ready, stacked fractions, integrals, vectors, chemical equations with conditions over the arrow, cropped figures. Its code lives in `instructor/tools/` (carried forward by `tools/mi.py boot` like every other file the instructor makes), its method is written in `instructor/STATUS.md`, and it is reused by every paper. Text extraction of each PDF after building is part of the gate (§9 line 10).
- After delivering, append every served item to `instructor/ledgers/served.csv` (date, paper, uid, label, marks) in the same save as the paper.
