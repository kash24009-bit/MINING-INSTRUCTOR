# MI-00 · Her decisions after INSTRUCTOR.md, and every conflict settled

*Written Fri 4 Dec 2026 at her request (14:33). Read every session, right after INSTRUCTOR.md. INSTRUCTOR.md is her Professors' prompt and stays word for word; this file records what she decided after it and settles every place where INSTRUCTOR.md and her repositories disagree. Where the two differ, this file wins. Everything else in INSTRUCTOR.md stands exactly as written.*

## 1 · Authority, highest first
1. **Her truth rules:** INSTRUCTOR.md §2 (rules 1 to 12), and, for every mined row, the miners' truth rules (each mining repository's `CLAUDE.md` §4). They never bend.
2. **This file** (her decisions, dated).
3. **INSTRUCTOR.md** (her Professors' prompt).
4. **MI-01 to MI-06** (commands, data, papers, patterns, delivery, sessions).
5. **`instructor/LESSONS.md`**: every mistake already paid for, with its fix.
6. **`reference/`**: history and method (the 1 Dec instructor, the Physics B12 reports she pasted, the pattern-sorting method, the teaching handoffs). Reference files describe; they never give orders.

When two conflict, follow the higher one, write the conflict as one line in `instructor/LESSONS.md`, and go on.

## 2 · Her decisions of Fri 4 Dec 2026
**D1 · The instructor never mines.** Her words: "only the papers are focused in the mining … The papers are the main thing that we need first. Mining happens later, after the year end or after all the years end." Question papers, sample papers, marking schemes and each year's check are mined only in the subject mining repositories (`MATHS-MINING-INSTRUCTIONS`, `CHEMISTRY-MINING-INSTRUCTIONS`, and for Physics `pyq-physics-minning-instructions-updated`). The instructor reads what they saved (MI-02) and never writes to those repositories. So where INSTRUCTOR.md §4 step 2 says "Her mining order continues on this account" and §7 step 7 says "and the mining in her order", the mining is the miner's, in its own repository; the instructor only reports in `instructor/STATUS.md` how far it has got.

**D2 · Patterns come after the papers.** Pattern sorting (S6), derive (S7) and the year-close (S8) are no longer part of any mining session (today's Maths session spent 40 minutes sorting the patterns of one sample paper). They are the instructor's phase, done once the papers are mined (MI-04). The tools that write patterns into a vault stay in each subject repository, because only that repository's gate may write its vault; the instructor decides when they run and tells her (MI-04 §2).

**D3 · She runs the instructor herself, by typing.** Her picture: "I'm going to select the repo of the mining instructor, and then I'm going to type make a mock paper, make predictions of most likely question of 2027, make a practice sheet … The mining instructor is in charge of my PYQ vault. So that helps my teacher to have a little breathing room." Her example of a custom test: "a test of 30 marks … 10 MCQs, 2 five-mark questions and 5 two-mark questions … 17 questions in total." Every command is in MI-01. This is her word for the new paper types INSTRUCTOR.md §6.3 waits for: the custom test, the practice sheet on demand in any subject, the "most likely questions" list.

**D4 · Where the papers go is her teachers' choice.** "My teacher could take it from the vault or whatever mining instructor want to give, like in a document or in a separate link or Google Drive … I would ask my teacher's preference." Until she says, papers go to this repository with direct links (MI-05). When she names the place, write it in `instructor/STATUS.md` and use it from then on.

**D5 · Not an agent yet.** "I think the mining instructor needs to be an agent, but not right now … We'll do it in the end, very end, after the papers are mined." Nothing here runs on a schedule; every session starts with her message.

**D6 · Usage is short.** "We don't have that much money and time." MI-06's lean rules hold in every session; papers come before everything (INSTRUCTOR.md §2 rule 11 and §7's order).

**D7 · Nothing is removed.** "Nothing needs to be deleted. Whatever contradict, fix it." A conflict is settled here in writing; the older text stays where it was, in `reference/` or in its own repository.

## 3 · Where INSTRUCTOR.md meets the repositories (settled)
| INSTRUCTOR.md | What it means here |
|---|---|
| §1 "For more than two months you have mined her CBSE board papers" | The two months of mining live in the mining repositories. The instructor began on 4 Dec 2026; its experience is their vaults and the 1 Dec instructor's Physics numbers (`reference/MINING-INSTRUCTOR.md` §3), never another subject's numbers. |
| §2 rule 5 "Every number … computed from your data by code" | Every vault table is read through the vault's own kit with its corrections applied (`tools/mi.py`, MI-02 §3). A raw CSV read misses the ERRATA rows. |
| §2 rule 10 "Save every step … never only on a session's own disk" | Each Claude Code session works on a new branch. `python3 tools/mi.py save` commits and pushes every step; `python3 tools/mi.py boot` brings the newest saved state into the next session's branch, so the ledgers never split (MI-06). |
| §3.3 "papers/<YYYY-MM-DD>/ … a direct link she can open on her tablet"; "agree once with her where she reads the files" | The files sit on the session's branch; the reply gives each file's GitHub link, and `papers/LATEST.md` always lists the newest (MI-05). Asked once, at setup; her answer goes into STATUS. |
| §4 step 2 "Her mining order continues on this account" | D1: the miner continues it in its own repositories. STATUS reports, computed, how far each subject is. |
| §4 step 3 index "built from what you have already mined (never re-mine)" | Built from the vaults that `tools/mi.py vaults` loads (MI-02 §4 maps each index column to its vault column). |
| §4 step 4 the blueprint "from the 2026-27 sample paper" | From the sample paper's BLUEPRINTS row in the subject vault (Maths `SQP2627-041`, Physics `SQP2627-042`); Chemistry's arrives when its Batch 0 runs. Never re-read the PDF for it. Until a subject has one: no Weekly Test or mock in it (INSTRUCTOR.md's own rule), Daily Tests and sheets go ahead. |
| §4 step 6 the reserve "from the newest papers first (2026, then 2025 main sets)" | The reserve fills as the miner finishes years. On 4 Dec only Physics has board years mined (2022 to 2026); Maths has the sample paper; Chemistry has nothing yet. Report each reserve's number of full mocks, computed, and say plainly when it is zero. |
| §4 step 9 "the first Chapter Packs: Maths Ch 7, Chemistry Ch 8, Physics Ch 1" | A pack is made of mined board questions. Build Physics Ch 1 at setup. Maths Ch 7 and Chemistry Ch 8 are built the first BUILD after their subject has a board year mined; until then the setup report says so, with the numbers (a pack of sample-paper items only would cost her usage for almost nothing; she may still order it). |
| §5.2, §5.3 "NCERT, Exemplar, CFPQ" items | Those books are not mined and not in any repository. They are used only from a PDF she supplies (MI-02 §6), never from memory. Until then Daily Tests and sheets use mined board items and the sample paper. |
| §5.7 "the gate (run it as code)" | `instructor/tools/mi_gate.py`, built and tested at setup (PROGRESS "Setup 8") to the checklist in MI-03 §9; until it exists and passes its own test, no paper goes out. |
| §6.1 Chapter Pack "at most about 15 KB" and `reference/MAT-11` / `CHE-11` ("every question … the marking scheme's own lines, word for word … Test-bank ready") | Both kept: the Pack (≤ 15 KB, INSTRUCTOR.md §6.1) and beside it `packs/<Subject> Ch <nn> Chapter Bank.md` (every board question of the chapter with its scheme lines, the handoff format). She adds the Pack to the subject's project; the Bank only if a Professor asks. |
| §6.2 "Updated monthly and after every new year you mine" | After every year the miner finishes. |
| `reference/MINING-INSTRUCTOR.md` §1 "His gate passes only when every mined year is closed" | Years now close in the instructor's own pattern phase (D2, MI-04). Before that, every analysis is a PREVIEW, stamped as such. |
| `reference/MINING-INSTRUCTOR.md` §6 commands (`/mnt/project/…`, `<sub>_gate.py checkpoint`) | Here: `python3 tools/mining_instructor.py --vault work/vaults/<SUB> --out analysis/<SUB> …`, saved with `tools/mi.py save` (MI-04 §3). |
| Physics figures | The Physics papers are in her private repositories (`PHY-PHYSICS-*`). A session that needs a Physics figure asks her once to attach the one repository named in the figure's FILES row (MI-02 §5). |

## 4 · What the instructor is for (her words, kept)
- "The mining instructor should always have the handling of papers, prediction, analysing, identifying patterns and everything, because that's his job … my teachers are best in their subjects, so I would rather have them learn new things in their subject in better ways."
- "We have put our very heart and soul into mining those PYQs … in every way we can engross them into our studying, it has to be there … if not, the PYQs will be a waste of our hard work."
- "The session needs to be short." "I don't want any glitch."
