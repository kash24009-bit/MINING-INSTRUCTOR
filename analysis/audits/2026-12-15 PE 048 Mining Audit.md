# Physical Education (048) · Mining Audit, with fixes

*Tue 15 Dec 2026 · first audit of `phe-instructions` at vault `PHE-VAULT-B05-20261215-0805-1930r`, then corrected in session B06 · corrected vault `PHE-VAULT-B06-20261215-0908-2184r` on branch `claude/pe-b06-audit-fixes` (commits `f738fae` → `5af14e2`, all pushed) · every figure below comes from the kit or a script run on the vault.*

## Verdict

**Everything the audit found wrong in the mining is now corrected in the vault itself, through the repository's own gate.** Every check still passes:
- validate: 16/16;
- all 11 papers total correctly (37/37 questions and 70/70 marks; the 2022 Term 2 papers 18/18 and 35/35);
- the full-vault lint finds 0 findings.

The question text and marks needed no change; the first audit already found no errors there.

What changed: the wrong answer key, the syllabus (now official and verified), every untagged question, and three data-label inconsistencies. The Pack and Bank are rebuilt from the corrected vault.

## What was fixed

| # | Problem | Fix | Where it is recorded |
|---|---|---|---|
| 1 | **2026 Compartment Q10, wrong key.** The scheme prints "(C) 600 M – Run/Walk", but 600 m run/walk is option (B) in the paper; (C) is Sit and reach. The vault held only "(C)". | A reader confirmed both on 400 dpi crops: scheme p. 3 and paper p. 7. The scheme line now carries the printed words with *(sic)*, the vault's own convention for this kind of slip. | Correction ER-B06-001 (FIX-1); queue item Q-037; Pack §5 and the Bank. |
| 2 | **The syllabus list had never been checked.** All 42 topics were RECALLED from memory and the unit marks were blank. | Downloaded the official CBSE PE 2026-27 syllabus PDF and filed it at `outputs/sources/`. A reader read every Class XII topic, the weightage table and the asana lists on the page images. All **51** topics are now VERIFIED. **9 missing Class XII topics** were added: intramural and extramural tournaments; community sports programmes; classification and divisioning; inclusion; the Johnson–Metheny test; changes due to ageing; levers; motivation; exercise adherence. 3 topic wordings were corrected (fixtures now include the tabular method and combination tournaments; the Harvard step test only, with Rockport removed; the injury classification as printed). Unit marks were filled from p. 13. | `outputs/reports/PHE-SYLLABUS-CHECK-2026-27.md`; FIX-2; the vault's Batch 0 line is now ticked. |
| 3 | **84 questions had no topic.** My first report said 51. That was the count with no syllabus status; 84 is the count with no topic. | **59 rows re-tagged** to official topics, including 5 that already had a topic and now have the exact one. **0 rows** are left with an unknown status. | FIX-2; queue items Q-004 and Q-026 closed. |
| 4 | **Class XI content mixed into Class XII.** | **14 rows** are now marked Class XI, because the 2026-27 syllabus puts their topics there: the 10 disability and disorder questions of 2022 Term 2, 1 somatotype half-question, and **3 questions in the Sample Paper 2026-27 itself** (meaning of biomechanics, meaning of psychology, training load). Exercise adherence goes the other way: the miners had marked it Class 11, but it is Class XII Unit IX. | FIX-2; queue item Q-040 (for the pattern phase). |
| 5 | **BMI rows under three topics** (Q-032). | They ask different things. The healthy-weight range stays under weight control; BMI as a Khelo India test item, and its calculation, goes under the fitness-test topic. The queue item had also listed a Big Five question as a BMI row by mistake. | FIX-2; Q-032 closed. |
| 6 | **2022 Term 2 labels.** The main paper's files said "T2" while its questions said "MAIN". | Files aligned to MAIN; the term stays in the paper id. This was tested on a copy first: only one label in one table changes. | FIX-2; Q-039. |
| 7 | **VI part labels inconsistent** (Q-023). | The 5 rows of 2024 Main now match every other paper. | FIX-2; Q-023 closed. |
| 8 | **2026 Compartment Q13, doubtful key.** "Not a type of endurance" is keyed *Speed endurance*, which is a type. | The page shows letter and words agree, so it is kept as printed (the rule for a doubtful key) and queued. | Q-038; Pack §5. |
| 9 | **Lesson logged.** | A mistakes-ledger entry and a guard: an S5 reader compares the words a scheme prints beside a key letter with the paper's option under that letter. | `notes/PHE-03-ADDENDUM.md` W-B06-1 and W-B06-2; CONVENTIONS "Syllabus 2026-27, official". |

**The Pack and Bank, rebuilt:**
- topics are the official 2026-27 topics, and every ◇ provisional topic is gone except one honest grouping: Unit III asana questions whose asana sits in several disease lists;
- the unit table now shows CBSE's own weights;
- a last section lists the Class XI content;
- the doubtful-key notes are updated.

## One thing I got wrong in the first audit
**"2023 and 2022 are not on `main`" was not a problem.** The repository is designed this way (runbook R§14): each session's gate pushes to its own branch, and the newest branch carries everything forward; you never merge. The newest branch is now `claude/pe-b06-audit-fixes`.

## Worth knowing from the official syllabus
- **The unit weights match the papers closely.** For example, Unit I is weighted 05 + 04b* = 9, and 8 of the 9 papers from 2023–26 plus the SQP give it exactly 9 marks (2024 Compartment gives 8). The b* part is the visually impaired candidates' alternative question.
- **CBSE's table has its own quirk:** the ten Class XII weights add up to 80, the marks a paper prints before the "attempt any" choices, while its total line says "Theory 70".
- **First aid** is no longer a numbered Class XII topic. It is still in the unit's learning objectives, and the Sample Paper 2026-27 asks PRICE, so it stays in.
- **The syllabus prints "Roll", not "Back Roll",** among the Johnson–Metheny items, and has spelling slips in the asana lists. Both are recorded as printed.

## Not changed, and why
- **The old tool copies at the repo root** (`pyqkit.py` and `phe_gate.py`, queue items Q-001 and Q-029). The repo's rules say you replace them yourself, and they forbid a session from editing your own files. Nothing is broken: the setup already uses the newer copies in `outputs/tools/` and only prints a "several copies" warning.
- **Linking repeats across years (S6).** This was deferred by your decision of 2026-12-04, to the Mining Instructor's pattern phase. Until then the Pack marks repeats as "check in the Bank".
- **More coverage** (2022 Term 1, the Sample Paper 2025-26, CBSE's competency practice questions). These are additions, not errors, and need the files.
- **A full re-read of 2022.** The year check sampled it and found 0 errors. A full re-read is optional extra assurance, not a fix.
- **The doubtful keys** (SQP Q10 and Q13, 2026 Compartment Q13 and Q31-iv, 2024 Compartment Q14). The board printed them, so the vault keeps them as printed. The Pack tells you which answer to learn.

## Still your call
**Mocks:** nothing in PE is reserved for unseen practice. If you want unseen full papers in January, set some aside before studying from the Bank, for example the 2026 Main and Compartment.

## Files
| File | What it is |
|---|---|
| `packs/PE 048 Board Pack (2022-2026 + SQP 2026-27).md` | Unit by unit and topic by topic, on the official topics: how often, marks, CBSE's weights, repeats, a model answer per topic, the formula sheet, slips and doubtful keys, Class XI content |
| `packs/PE 048 Question Bank (2022-2026 + SQP 2026-27).md` | All 369 printed questions and 29 VI alternatives, by unit → topic → marks, each with its scheme answer word for word |
| `analysis/audits/2026-12-15 PE 048 Mining Audit.md` | This report |
| `instructor/tools/build_pe_pack.py` | The builder (`python3 -I instructor/tools/build_pe_pack.py <unpacked-vault> <out-dir> [vault-name]`) |
