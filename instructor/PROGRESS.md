# Mining Instructor · PROGRESS

*One line per step. A step is ticked only by `python3 tools/mi.py save "…" --tick "…"`, in the same save that pushes its result. `Go.`, `Resume.` and `continue` start at the first open line (INSTRUCTOR.md §2 rule 10).*

## Setup (INSTRUCTOR.md §4, with MI-00 §3's settlements)
- [x] Setup 1 · INSTRUCTOR.md saved word for word and the CLAUDE.md line added (done 2026-12-04 by the build session, with MI-00 to MI-06, the tools and the reference files)
- [x] Setup 1b · the 7 Dec edition saved (INSTRUCTOR.md with every 4 Dec detail kept; MI-00 D8–D12; MI-07; both old texts in `reference/`) (saved 2026-12-07T04:25:28Z)
- [x] Setup 1c · the v19 order of 12 Dec applied in place: INSTRUCTOR.md is the 12 Dec edition; MI-00 D13–D16; MI-01, MI-02, MI-03 and README brought in line; the 7 Dec edition and the order as pasted kept word for word in `reference/`; LESSONS L-28, L-29 (saved 2026-12-12T14:17:41Z)
- [x] Setup 2 · inventory in plain language → `instructor/STATUS.md`: per subject, computed with `tools/mi.py vaults`; ask her once where her teachers want the papers (MI-05 §2) and write the answer there (saved 2026-12-11T05:52:13Z)
- [x] Setup 3 · index per subject → `instructor/index/<subject>.csv` (MI-02 §4), one save per subject (saved 2026-12-11T05:53:14Z)
- [x] Setup 4 · blueprint per subject → `instructor/blueprints/<subject>.md` from the vault's sample-paper BLUEPRINTS row (Chemistry: missing until its Batch 0; say so) (saved 2026-12-11T05:53:42Z)
- [x] Setup 5 · ledgers → `instructor/ledgers/taught.csv`, `served.csv`, `results.csv`, `red.csv`, `staff.csv`, `league.csv`, `pack_used.csv` (headers as INSTRUCTOR.md §4 step 5, MI-07 §1) (saved 2026-12-11T05:53:50Z)
- [x] Setup 6 · mock reserve → `instructor/ledgers/reserve.csv` (MI-03 §6); full mocks per subject, computed (saved 2026-12-11T05:54:21Z)
- [x] Setup 7 · Taught Register seeded as of the morning of Fri 4 Dec 2026 (INSTRUCTOR.md §4 step 7); later ORDER slips correct it (saved 2026-12-11T05:54:32Z)
- [x] Setup 8 · PDF pipeline sample page (INSTRUCTOR.md §4 step 8) and `instructor/tools/mi_gate.py` with its own test (MI-03 §9); code in `instructor/tools/`, method in STATUS (saved 2026-12-11T06:06:37Z)
- [x] Setup 9 · first Chapter Packs (INSTRUCTOR.md §6.1, MI-07), each with its Bank, in order: Physics Ch 1 Electric Charges and Fields → Maths Ch 7 Integrals → Chemistry Ch 8 Aldehydes, Ketones and Carboxylic Acids (MI-00 D10: from what is held, "based on <N> years") (saved 2026-12-11T06:12:34Z)
- [x] Setup 9b · next Packs, one chapter ahead of teaching in each subject (Physics Ch 2, Maths Ch 8, Chemistry Ch 9 unless an ORDER names another) (saved 2026-12-11T06:14:25Z)
- [x] Setup 10 · report to her in plain language (INSTRUCTOR.md §4 step 10) (saved 2026-12-11T06:14:37Z)

## Open
- [ ] v19 · first, before tonight's BUILD (Sat 12 Dec) builds the first sheets for Sun 13 Dec: check that INSTRUCTOR.md opens with "Edition of Sat 12 Dec 2026" (if not, the v19 pull request is not merged yet: tell her in one line before building); then teach the tools the new papers: `paper.py` and `mi_gate.py` take one plan with Maths and Physics items (a subject column; each morning item names its source uid and scheme line), the morning sheet's working lines come from PRINTED scheme lines, the evening sheet's size from `results.csv`, the stretch set from vault rows and `ncert.csv`; the gate's checks 12 and 13 (MI-03 §9) go into its own test, which passes before the first sheet goes out
- [ ] v19 · ledgers: `league.csv` gets the columns of INSTRUCTOR.md §4 step 5 (target 14 Physics, 14 Chemistry, 12 Maths; Chapter Test accuracy; practice-sheet accuracy; change); new `stretch.csv` (week, subject, item, uid or label, source, used on, class); practice results go into `results.csv` as score = right, maximum = total
- [ ] v19 · Chapter Test Chemistry Ch 7 (Tue 15 Dec) now opens Block 3 (7:00 pm, straight after the Professor's opening), not "end of Block 3, 8:25 to 9:30 pm" (INSTRUCTOR.md §5.5, MI-00 D16): correct its front page, its `tests.csv` line, STATUS and the Notice, gate again, before it is delivered; it stands in every Notice until its day
- [ ] v19 · Chapter Packs two chapters ahead (INSTRUCTOR.md §6.1): Physics Ch 2, Chemistry Ch 9 and Maths Ch 8 are built (11 Dec); next to build: Physics Ch 3 Current Electricity, Chemistry Ch 10 Biomolecules, Maths Ch 9 Differential Equations; then Chemistry Ch 9 and Maths Ch 8 updated with their 2025 papers (Chemistry Ch 8, Maths Ch 7 and Physics Ch 1 were updated on 12 Dec; reserved main papers counted, never quoted)
- [ ] Mon 14 Dec BUILD · deliver Chapter Test Chemistry Ch 7 (built 11 Dec, papers/2026-12-15/): check tonight's Chemistry ORDER (11 Dec) confirms Ch 7 pp. 212–219 taught and its 'solved in class' items against the 25 served uids (swap any for its twin, gate again); put it on LATEST.md and the Notice; list it on the 12–14 Dec Notices
- [x] Maths vault B03 now holds all 18 Maths 2025 main papers (no scheme lines yet): rerun reserve.py MAT when its schemes land; the Physics vault is now B13 (mocks were built from B12: rerun the gate on Mocks 1–10 in a quiet session) (saved 2026-12-12T14:34:45Z)
- [ ] Physics vault is now B13 (12 Dec 06:39; mocks were built from B12): rerun the gate on Physics Mocks 1–10 in a quiet session
- [ ] Maths and Chemistry Packs: move each idea map from the keyword rules to the registry's VERIFIED families (as Physics does) at the next update of each Pack, then compare the idea lists before saving
