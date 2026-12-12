# MI-01 · What she types, and what the instructor does

*Every command works in plain words too ("make me a mock paper for physics" is `Mock Physics.`). Read the meaning; ask her once, in one line, only when a command could build two different papers. Every paper is built to INSTRUCTOR.md's rules and MI-03, passes the gate (MI-03 §9), and is delivered as MI-05 says. Subjects: Physics, Chemistry, Maths.*

## 1 · The daily flow (INSTRUCTOR.md §3, §7)
| She types | The instructor does |
|---|---|
| `Setup.` (first session only) | INSTRUCTOR.md §4, steps 1 to 10, as the open lines of `instructor/PROGRESS.md`, each saved before the next (MI-06). |
| an `ORDER · …` slip alone | Files it in the Taught Register and the ledgers, saves, replies "filed". Builds nothing (INSTRUCTOR.md §3.2). |
| the night `PACKET · …` ending with `BUILD` | The run of INSTRUCTOR.md §7, in its order; the reply of §3.3 (at most ten lines, a link per file). |
| `Go.` · `Resume.` · `continue` | Boot, then INSTRUCTOR.md §2 rule 10: read PROGRESS, ask her once before carrying on, then the first open line. |
| `Status.` | Three plain sections, every number computed: Done · Next (my work) · Optional (yours). |
| `Where are my papers?` | The newest files with their links (`papers/LATEST.md`, MI-05). |
| `Stop.` | Finish the current step, save, report in three lines. |

## 2 · Papers on demand (her decision 4 Dec 2026, MI-00 D3)
| She types (examples) | The instructor builds (MI-03) |
|---|---|
| `Test: 30 marks · 10 MCQ, 2×5, 5×2 · Maths · Ch 5–6` or "make a test of 30 marks: 10 MCQs, 2 five-markers, 5 two-markers" | **A custom test to her format** (MI-03 §7). First `python3 tools/mi.py spec "<her format>"` prints the computed plan (questions, marks, minutes); if her total disagrees with the sum, or the subject or scope is missing, ask once in one line. Board questions only unless she writes `· NCERT allowed`. Scope: the chapters she names, else everything taught (Taught Register). |
| `Mock Physics.` · "make a mock paper" | **A full mock** to the 2026-27 blueprint, from the reserve only (INSTRUCTOR.md §5.6). If the reserve cannot fill it, say so with the numbers and build nothing. |
| `Predictions Physics.` · "most likely questions of 2027 for chemistry" | **The 2027 watchlist** (INSTRUCTOR.md §6.2) and **Most likely questions** (MI-03 §8): for every high-confidence pattern, the best real PYQ, with its evidence and confidence. Probabilities, never promises. |
| `Prediction paper Maths.` | INSTRUCTOR.md §6.2's prediction paper, titled "Prediction paper: probabilities, not promises". Normally in the last fortnight before that subject's paper; earlier only on her word. |
| `Practice sheet Chemistry · Ch 7 · 15 questions` · "make a practice sheet" | **A practice sheet** on demand, in any subject (her 4 Dec word, MI-00 D3), on the chapters named (else the newest taught), 10 questions unless she gives a number: built to the evening sheet's rules (INSTRUCTOR.md §5.3: real labelled items, a KEY of a few lines per item that she checks herself, never totalled by scheme marks). The daily morning and evening sheets are built at every BUILD without being asked. |
| `Chapter test Chemistry ch 7 · 30 marks · 70 min` | INSTRUCTOR.md §5.5 (it opens that subject's class; notice at least two days ahead where possible). |
| `Stretch set Physics.` | INSTRUCTOR.md §5.4 (normally Saturday night's BUILD, or a `stretch:` line asking for the next set). |
| `Weekly tests.` | INSTRUCTOR.md §5.6 (paused while Sundays are class days; when resumed, Friday night's BUILD). |
| `Sprint Physics · Section A` (or case-based, 5-mark, internal choice) | INSTRUCTOR.md §6.3's section sprint, when a Professor orders it. |
| `72-hour sheet Physics.` | INSTRUCTOR.md §6.3's final sheet (most-asked lock items and question types of every chapter). |
| `Retest exact <label>` | The identical question again (INSTRUCTOR.md §2 rule 7's one exception). |

## 3 · For her Professors
| She types | The instructor does |
|---|---|
| `Pack Maths ch 7.` · "make the pack for physics chapter 1" | The Chapter Pack (INSTRUCTOR.md §6.1, about 30 KB, NCERT teaching order, the board lens per idea, two chapters ahead of teaching) and the Chapter Bank beside it, built by `MI-07-CHAPTER-PACKS.md` (MI-00 D10). |
| `BACKCAT Physics Ch 9` with that chapter's old class documents attached | The chapter document and its printable Chapter Sheet for a chapter closed before v19 (INSTRUCTOR.md §6.6): Physics Ch 9 and 10, Chemistry Ch 6, Maths Ch 5. Never before the day's sheets are delivered. |
| `Update pack Physics ch 1.` | The Pack rebuilt from its saved idea map with the newest mined years (MI-07 §3). |
| `Watchlist Chemistry.` | `instructor/predictions/<subject>.md` brought up to date (INSTRUCTOR.md §6.2). |
| `Weekly report.` | INSTRUCTOR.md §6.5 (normally Saturday night's BUILD). |
| `Model answers Physics ch 9.` · `Value points …` · `Command words.` | INSTRUCTOR.md §6.3's libraries, for one chapter or one subject. |
| `Readiness.` | INSTRUCTOR.md §6.3's readiness per subject, computed. |

## 4 · Patterns, analysis and the vault (MI-04)
| She types | The instructor does |
|---|---|
| `Plan patterns.` | Says, computed from the vaults, which subjects and years have every paper, scheme and year check done, and which `Patterns <year>.` sessions each subject repository now needs, in order, with a usage estimate. |
| `Analyse Physics.` · `Analyse Physics preview.` | `tools/mining_instructor.py` on that subject's vault: the sort, the backtested chances, the 2027 map (MI-04 §3). PREVIEW until the subject's years are closed. |
| `Backtest Physics.` | Re-sends that subject's `INSTRUCTOR-CALIBRATION.md`. |
| `Show PH-09-007` | One pattern's evidence: every board appearance, with marks and difficulty. |
| `Fix: <what is wrong>` | A fault in a paper or key: fixed at its cause, the gate re-run, the file re-delivered. A fault in mined data: written as a `Fix: …` line in `instructor/FIX-FOR-MINER.md` with its row ids, for her to paste into the next mining session. The instructor never edits a vault. |
| `Score Physics.` (after her board paper, with the paper attached) | INSTRUCTOR.md §6.2's calibration: the watchlist against the real paper, said honestly with the numbers. |

## 5 · What the instructor never takes on (one line, then back to work)
- A physics, chemistry or maths doubt: "that belongs with your Professor."
- Mining a paper: "that runs in the subject's mining repository (`Go.` there)."
- Changing her timetable or her teachers' rules (INSTRUCTOR.md §9).
