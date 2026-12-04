# MI-04 · The pattern phase and the analysis

*Her decision of 4 Dec 2026 (MI-00 D2): patterns come after the papers. "Mining happens later, after the year end or after all the years end." This file says when and how.*

## 1 · What the pattern phase is
For each subject and each year: **S6** gives every mined row its pattern code (the method: `reference/<SUB>-10-PATTERN-SORTING.md`), then the papers with no scheme get TRANSFERRED or INFERRED steps (they need the codes), then **S7** derives the registers, chapter cards, index and year workbook, then **S8** validates and closes the year. A closed year is what the analysis (§3) trusts without a PREVIEW stamp.

## 2 · Where and when it runs
- **Where:** in the subject's own mining repository, because only its gate may write its vault (`<sub>_s6.py`, `<sub>_gate.py`, the kit). The mining sessions there never start these lines on their own: their year planner writes them already marked "DEFERRED to the Mining Instructor".
- **When:** the instructor decides and tells her. Default (her stronger wish, "at the very end, after the papers are mined"): a subject's pattern phase starts once all its years are mined (papers, schemes and year checks done). On her word, one year can go earlier.
- **How she starts it:** in a session on that subject's mining repository she types `Patterns <year>.`; that session works only the year's DEFERRED S6, S5-no-scheme, S7 and S8 lines, through its own gate, then stops. The instructor's `Plan patterns.` (MI-01 §4) lists the sessions needed, in order, with the numbers.
- **What it costs (measured, so she can plan):** the Maths sample paper's S6 (54 rows) took 40 minutes on 4 Dec 2026; Physics owed about 10 to 12 closing sessions when it left all its years to the end. Say these numbers once when planning, never as a reason to skip the phase.
- **Physics:** its papers and schemes were all mined by 16 Nov 2026; batch 12 already sorted many of its patterns (`reference/INSTRUCTOR-REPORT-PHYSICS-B12.md`: 973 patterns, years closed: none). Its closing plan stays in its own repository (`PHY-09-CLOSING-PLAN.md`).

## 3 · The analysis (`tools/mining_instructor.py`, from the 1 Dec instructor)
The method, the categories and the eleven checks are `reference/MINING-INSTRUCTOR.md` §3 to §8, unchanged. Here it runs on a vault that `tools/mi.py vaults` loaded:
1. `python3 tools/mining_instructor.py --vault work/vaults/<SUB> gate [--preview]`
2. `python3 tools/mining_instructor.py --vault work/vaults/<SUB> --out analysis/<SUB> analyse [--preview]` then `python3 tools/mi.py save "Analyse <SUB>: analysed"` (add `--tick "<text>"` only when an open PROGRESS line names this analysis; `save` refuses a tick that matches no open line).
3. Read `analysis/<SUB>/INSTRUCTOR-REPORT.md` and `INSTRUCTOR-CALIBRATION.md`; `grep` the CSVs and `show <code>`; never read a CSV whole.
4. Write `analysis/<SUB>/INSTRUCTOR-NOTES.md` (at most 40 lines: faults as `Fix: …` lines with row ids, also copied to `instructor/FIX-FOR-MINER.md`; the five things she must not miss; what the watch list and the yearly tweaks mean for 2027).
5. `python3 tools/mining_instructor.py --vault work/vaults/<SUB> --out analysis/<SUB> check`; a FAIL is fixed at its cause and `analyse` and `check` run once more; that is the only second run. Save.
Its outputs feed the watchlists, the most likely questions and the prediction papers (MI-03 §8), and the Chapter Packs' "What may come in 2027" (INSTRUCTOR.md §6.1 item 8).

**Edition 2026-12-04 of the tool** reads every table through the vault's own kit, so the ERRATA corrections are applied (the 1 Dec edition read raw CSVs and missed them; LESSONS L-05). Before trusting any number the 1 Dec edition printed, including the two Physics B12 files she pasted (`reference/INSTRUCTOR-*-PHYSICS-B12.md`), re-run `analyse --preview` on the newest Physics vault.

## 4 · What the pasted Physics B12 files tell the instructor (history, not orders)
- They are PREVIEWs from a vault with no closed year; their chances are backtested on 2024, 2025 and 2026.
- Their own headline: the pattern ranking did not beat every baseline, so no trust is claimed for the pattern order; the paper sweeps the syllabus (studying the top 40% of patterns covered 54% of 2026's marks).
- Use them for direction only (which forms recur), never as a list to skip chapters by (INSTRUCTOR.md §2 rule 9).
