# Mining Instructor · PROGRESS

*One line per step. A step is ticked only by `python3 tools/mi.py save "…" --tick "…"`, in the same save that pushes its result. `Go.`, `Resume.` and `continue` start at the first open line (INSTRUCTOR.md §2 rule 10).*

## Setup (INSTRUCTOR.md §4, with MI-00 §3's settlements)
- [x] Setup 1 · INSTRUCTOR.md saved word for word and the CLAUDE.md line added (done 2026-12-04 by the build session, with MI-00 to MI-06, the tools and the reference files)
- [x] Setup 1b · the 7 Dec edition saved (INSTRUCTOR.md with every 4 Dec detail kept; MI-00 D8–D12; MI-07; both old texts in `reference/`) (saved 2026-12-07T04:25:28Z)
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
- [ ] Mon 14 Dec BUILD · deliver Chapter Test Chemistry Ch 7 (built 11 Dec, papers/2026-12-15/): check tonight's Chemistry ORDER (11 Dec) confirms Ch 7 pp. 212–219 taught and its 'solved in class' items against the 25 served uids (swap any for its twin, gate again); put it on LATEST.md and the Notice; list it on the 12–14 Dec Notices
- [ ] Maths vault B03 now holds all 18 Maths 2025 main papers (no scheme lines yet): rerun reserve.py MAT when its schemes land; the Physics vault is now B13 (mocks were built from B12: rerun the gate on Mocks 1–10 in a quiet session)
