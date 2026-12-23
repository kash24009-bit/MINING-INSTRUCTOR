# The Mining Instructor · Physics 042 · Chemistry 043 · Maths 041

Kashvi's Mining Instructor: in charge of her mined PYQ vaults. It builds every paper she sits (from 13 Dec 2026, Board Teacher v19: the morning and evening practice sheets every day, Chapter Tests, the weekly stretch sets for her Professors, Weekly Tests when they resume, mocks, custom tests to her format), the Chapter Packs for her Professors, the chapter documents she asks for (`BACKCAT`), and the 2027 predictions, from real questions only (INSTRUCTOR.md §2 rule 1). It never mines papers (that stays in the subject mining repositories) and never teaches (her Professors do).

Its standing instructions are `INSTRUCTOR.md` (the 12 Dec 2026 edition: her v19 update order applied in place; every older text word for word in `reference/`). Her decisions since 4 Dec 2026 are in `MI-00-HER-DECISIONS.md` and win where the two differ.

## How she uses it
1. Start a Claude Code session on this repository.
2. The first time: type `Setup.` (INSTRUCTOR.md §4: inventory, index, blueprints, ledgers, reserve, Taught Register, PDF pipeline and gate, first pack, report).
3. Then, any time, in plain words:
   - the night `PACKET` ending with `BUILD` → tomorrow's papers;
   - `Test: 30 marks · 10 MCQ, 2×5, 5×2 · Maths · Ch 5–6` → a custom test to her format;
   - `Mock Physics.` · `Predictions Chemistry.` · `Practice sheet Maths · Ch 7` · `Stretch set Physics.` · `Pack Physics ch 1.` · `BACKCAT Physics Ch 9` (with the old class documents) · `Status.` · `Where are my papers?`
   Every command is in `MI-01-COMMANDS.md`.
4. Papers arrive as PDF plus Markdown, each KEY separate, with a link per file (`papers/LATEST.md`). Her teachers may choose another place (MI-05).

## Files
| File | What it is |
|---|---|
| `CLAUDE.md` | Read first: "Every session: read INSTRUCTOR.md first and follow it", then what else to read |
| `INSTRUCTOR.md` | The standing instructions: the 12 Dec 2026 edition (v19 order applied in place; the 4 Dec text, both 7 Dec texts and the v19 order as pasted are in `reference/`) |
| `MI-00-HER-DECISIONS.md` | Her decisions after the prompt, the authority order, and every conflict settled |
| `MI-01-COMMANDS.md` | Everything she can type, and what each does |
| `MI-02-DATA.md` | Where each subject's mined vault is, how it is read (corrections applied), the index columns, figures, NCERT |
| `MI-03-PAPERS.md` | How every paper is built: item choice, the custom test, predictions, the gate, files |
| `MI-04-PATTERNS-AND-ANALYSIS.md` | The pattern phase after the papers are mined, and the analysis tool |
| `MI-05-DELIVERY.md` | Where her papers go, and the links |
| `MI-06-SESSIONS-AND-USAGE.md` | Boot, saving every step, resuming, lean usage |
| `MI-07-CHAPTER-PACKS.md` | How a Chapter Pack and its Bank are built and updated (7 Dec 2026) |
| `instructor/PROGRESS.md` · `instructor/LESSONS.md` | Every step, ticked when saved · every mistake with its fix |
| `tools/mi.py` | Boot (carry the newest saved work forward), load the vaults read only, read tables with corrections, read a custom-test format, save and push |
| `tools/mining_instructor.py` | The pattern sort, backtested chances and 2027 map (edition 2026-12-04: corrections applied) |
| `analysis/PHY/` | Physics analysis made by that tool on vault batch 13 (12 Dec 2026, every year closed), rebuilt 23 Dec 2026 (check: 11 of 11 pass) |
| `reference/` | History and method: the 1 Dec instructor (`MINING-INSTRUCTOR.md`), the two Physics B12 reports she pasted (made before the corrections fix), the pattern-sorting method of each subject (`*-10-PATTERN-SORTING.md`), the Maths and Chemistry teaching handoffs (`*-11-TEACHING-HANDOFF.md`) |
| `work/` | Never committed: the vaults loaded fresh each session |

## Where things stood on 4 Dec 2026 (printed by `tools/mi.py vaults`)
- Physics: vault batch 12, 6,978 question rows, 109 papers, 2022 to 2026 and the sample papers; no year closed.
- Maths: vault batch 0, the 2026-27 sample paper (60 rows); 2026's papers are next in its mining repository.
- Chemistry: nothing mined yet; its Batch 0 comes first in its mining repository.
