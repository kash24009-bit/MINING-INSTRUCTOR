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
*Older lines, from before 25 December. The work goes on at DESK 1, at the end of this file; start none of these without her word.*
- [ ] **FIRST OF ALL (30 Dec 2026, MI-00 D21): her new plan (strategy, mind map or prompt) is awaited. No mock is built, checked or served before it. If she says "Go" without it: ask for it in one line.**
- [ ] v19 · first, before tonight's BUILD (Sat 12 Dec) builds the first sheets for Sun 13 Dec: check that INSTRUCTOR.md opens with "Edition of Sat 12 Dec 2026" (if not, the v19 pull request is not merged yet: tell her in one line before building); then teach the tools the new papers: `paper.py` and `mi_gate.py` take one plan with Maths and Physics items (a subject column; each morning item names its source uid and scheme line), the morning sheet's working lines come from PRINTED scheme lines, the evening sheet's size from `results.csv`, the stretch set from vault rows and `ncert.csv`; the gate's checks 12 and 13 (MI-03 §9) go into its own test, which passes before the first sheet goes out
- [ ] v19 · ledgers: `league.csv` gets the columns of INSTRUCTOR.md §4 step 5 (target 14 Physics, 14 Chemistry, 12 Maths; Chapter Test accuracy; practice-sheet accuracy; change); new `stretch.csv` (week, subject, item, uid or label, source, used on, class); practice results go into `results.csv` as score = right, maximum = total
- [ ] v19 · Chapter Test Chemistry Ch 7 (Tue 15 Dec) now opens Block 3 (7:00 pm, straight after the Professor's opening), not "end of Block 3, 8:25 to 9:30 pm" (INSTRUCTOR.md §5.5, MI-00 D16): correct its front page, its `tests.csv` line, STATUS and the Notice, gate again, before it is delivered; it stands in every Notice until its day
- [x] v19 · Chapter Packs two chapters ahead (INSTRUCTOR.md §6.1): Physics Ch 2, Chemistry Ch 9 and Maths Ch 8 are built (11 Dec); Physics Ch 3 and Ch 4 and Chemistry Ch 10 built 22 Dec; next to build: Maths Ch 9 Differential Equations (Maths Ch 7 and Ch 8, Chemistry Ch 8 and Ch 9 updated 15 Dec from vaults B05 with 2024, 2025 and 2026; Physics Ch 1 on 12 Dec; reserved main papers counted, never quoted) (26 Dec 2026: every Pack was built again on 26 Dec from the newest vaults)
- [ ] Mon 14 Dec BUILD · deliver Chapter Test Chemistry Ch 7 (built 11 Dec, papers/2026-12-15/): check tonight's Chemistry ORDER (11 Dec) confirms Ch 7 pp. 212–219 taught and its 'solved in class' items against the 25 served uids (swap any for its twin, gate again); put it on LATEST.md and the Notice; list it on the 12–14 Dec Notices
- [x] Maths vault B03 now holds all 18 Maths 2025 main papers (no scheme lines yet): rerun reserve.py MAT when its schemes land; the Physics vault is now B13 (mocks were built from B12: rerun the gate on Mocks 1–10 in a quiet session) (saved 2026-12-12T14:34:45Z)
- [ ] ⏸ (waits for her new plan, MI-00 D21) Physics vault is now B13 (12 Dec 06:39; mocks were built from B12): rerun the gate on Physics Mocks 1–10 in a quiet session
- [ ] Maths and Chemistry Packs: move each idea map from the keyword rules to the registry's VERIFIED families (as Physics does) at the next update of each Pack, then compare the idea lists before saving (15 Dec: Maths Ch 7 and Chemistry Ch 9 have `code:` rules for their main codes, and "Other …" catch-all rows join their code's majority idea, L-34; Maths Ch 8 and Chemistry Ch 10 have them since 22 Dec; still keyword-only: Chemistry Ch 8)
- [x] Maths and Chemistry 2023 are not mined (15 Dec; her 2023 papers are uploaded, mining is the miner's job, MI-00 D1). When a vault with 2023 arrives: audit it as on 15 Dec (`instructor/tools/vault_accuracy.py`, `vault_marks_check.py`, report in `analysis/audits/`), then update the Maths Ch 7 and Ch 8 and Chemistry Ch 8 and Ch 9 Packs with it (her order of 15 Dec) (saved 2026-12-22T18:18:45Z)
- [ ] ⏸ (waits for her new plan, MI-00 D21) Mock gate: `mi_gate.py` and `build_mock.py` count a paper's marks with `milib.paper_marks` (an internal choice once, an "any k of n" question at its printed marks) before any 2024 Chemistry mock is built (L-32)
- [ ] Physics Ch 1 entered as taught from her 20 Dec test order (no Physics ORDER slip since 4 Dec): correct taught.csv from the next Physics ORDER's taught: line
- [x] English Packs: rebuild Flamingo Ch 1 and Ch 2 when the English miner finishes the 2024 schemes (and the 2024 compartment sets 1/S/2, 1/S/3): unpack the newest ENG vault into work/vaults/ENG, run build_eng_pack.py 07 08 (26 Dec 2026: built again by the PE and English lane)
- [x] Update the Maths Ch 7, Chemistry Ch 8 and Chemistry Ch 9 Packs with 2023 (her order of 15 Dec; the 2023 vaults B06 arrived 21 Dec and passed the audit of 22 Dec; Maths Ch 8 is done). On 22 Dec she asked for no other chapters that day: offered, waiting for her word (26 Dec 2026: every Pack was built again on 26 Dec from the newest vaults)
- [x] Rebuild Physics Ch 1 and Ch 2, Chemistry Ch 9 and Maths Ch 7 Packs at their next update with the L-43 note filter: a few of their trap notes and case pointers still name reserved questions (Physics Ch 1 8 lines, Ch 2 26, Chemistry Ch 9 8, Maths Ch 7 1) (26 Dec 2026: every Pack was built again on 26 Dec from the newest vaults)
- [ ] test_gate.py: its sample paper uses a question already served to her (see served.csv: 2026-6511-Q07, 2026-6531-Q21 or 2026-6521-Q23), so every case also fails line 3 'already served'; the gate itself is right. Swap that sample question for an unserved one before the next paper is built

## Fri 25 Dec 2026 · THE 2027 PREDICTION (MI-00 D17; the order: `instructor/orders/2026-12-25 37a …`). Done first, then the long list (D18). Clock: nothing is started 12:50 pm to 9:30 pm or 7:30 to 8:40 am IST
- [x] D17 · 1a · forecast.py saved as given, run for Physics, Chemistry and Maths; every control number comes out (saved 2026-12-25T05:02:39Z)
- [x] D17 · 1b · PE forecast by topic from its own vault (control: 17 HIGH of 51 held 59% of 2026, random 39%) (saved 2026-12-25T05:05:24Z)
- D17 and D18 run in two sessions since 25 Dec, 10:45 am (MI-00 D18): this branch builds Physics, Chemistry and Maths; branch claude/pe-english-2027 builds PE and English and is merged here.
- [x] D17 · 2 · session one · priority lists: Physics, Chemistry, Maths (saved 2026-12-25T05:20:01Z)
- [x] D17 · 2 · session two · priority lists: PE, English by its 13 questions (saved 2026-12-25T10:43:06Z)
- [x] D17 · 3 · session one · banks "The most likely questions", every question in served.csv as "bank 2027": Physics, Chemistry, Maths (saved 2026-12-25T19:56:20Z)
- [x] D17 · 3 · session two · banks "The most likely questions", every question in served.csv as "bank 2027": PE, English (26 Dec 2026: built, merged on 26 Dec; the check of the English papers is job 4 of ONE DESK)
- [x] D17 · 4 · session one · prediction papers with KEYs (never write in the chat what is in them): Physics A B C, Chemistry A B C, Maths A B C (saved 2026-12-25T19:23:14Z)
- [x] D17 · 4 · session two · prediction papers with KEYs (never write in the chat what is in them): PE A B, English A B (26 Dec 2026: built, merged on 26 Dec; the check of the English papers is job 4 of ONE DESK)
- [x] D17 · 5 · session one · every PDF checked by a second helper: control numbers, 20 questions word for word, marks by code, every prediction question against its scheme, every page looked at: Physics, Chemistry, Maths (26 Dec 2026: NOT done, moved to DESK 2 below)
- [x] D17 · 5 · session two · every PDF checked by a second helper: control numbers, 20 questions word for word, marks by code, every prediction question against its scheme, every page looked at: PE, English (26 Dec 2026: NOT done, moved to DESK 4 below)
- [ ] D17 · 7 · Tue 16 Feb 2027, the day of the Physics paper: score the list (HIGH, HIGH and MEDIUM, chapters told and come), say it as it is

## Fri 25 Dec 2026 · THE LONG LIST (MI-00 D18; the order: `instructor/orders/2026-12-25 37b …`). Goes on when D17 is done
- [x] D18 · 1 · Pack and Bank Maths Ch 9 (26 Dec 2026: built with the shared pack.py, gate PASS, every quote and mark held against the vault by separate code; the reading is job 1 of ONE DESK)
- [x] D18 · 1 · Pack and Bank Maths Ch 10 (26 Dec 2026: built with the shared pack.py, gate PASS, every quote and mark held against the vault by separate code; the reading is job 1 of ONE DESK)
- [x] D18 · 1 · Pack and Bank Maths Ch 11 (26 Dec 2026: built with the shared pack.py, gate PASS, every quote and mark held against the vault by separate code; the reading is job 1 of ONE DESK)
- [x] D18 · 1 · Pack and Bank Maths Ch 3 (26 Dec 2026: built with the shared pack.py, gate PASS, every quote and mark held against the vault by separate code; the reading is job 1 of ONE DESK)
- [x] D18 · 1 · Pack and Bank Maths Ch 4 (26 Dec 2026: built with the shared pack.py, gate PASS, every quote and mark held against the vault by separate code; the reading is job 1 of ONE DESK)
- [x] D18 · 1 · Pack and Bank Maths Ch 13 (26 Dec 2026: built with the shared pack.py, gate PASS, every quote and mark held against the vault by separate code; the reading is job 1 of ONE DESK)
- [x] D18 · 1 · Pack and Bank Maths Ch 1 (26 Dec 2026: built with the shared pack.py, gate PASS, every quote and mark held against the vault by separate code; the reading is job 1 of ONE DESK)
- [x] D18 · 1 · Pack and Bank Maths Ch 2 (26 Dec 2026: built with the shared pack.py, gate PASS, every quote and mark held against the vault by separate code; the reading is job 1 of ONE DESK)
- [x] D18 · 1 · Pack and Bank Maths Ch 12 (26 Dec 2026: built with the shared pack.py, gate PASS, every quote and mark held against the vault by separate code; the reading is job 1 of ONE DESK)
- [x] D18 · 1 · Pack and Bank Chemistry Ch 1 (26 Dec 2026: built with the shared pack.py, gate PASS, every quote and mark held against the vault by separate code; the reading is job 1 of ONE DESK)
- [x] D18 · 1 · Pack and Bank Chemistry Ch 2 (26 Dec 2026: built with the shared pack.py, gate PASS, every quote and mark held against the vault by separate code; the reading is job 1 of ONE DESK)
- [x] D18 · 1 · Pack and Bank Chemistry Ch 3 (26 Dec 2026: built with the shared pack.py, gate PASS, every quote and mark held against the vault by separate code; the reading is job 1 of ONE DESK)
- [x] D18 · 1 · Pack and Bank Chemistry Ch 4 (26 Dec 2026: built with the shared pack.py, gate PASS, every quote and mark held against the vault by separate code; the reading is job 1 of ONE DESK)
- [x] D18 · 1 · Pack and Bank Chemistry Ch 5 (26 Dec 2026: built with the shared pack.py, gate PASS, every quote and mark held against the vault by separate code; the reading is job 1 of ONE DESK)
- [x] D18 · 1 · Pack and Bank Physics Ch 5 (26 Dec 2026: built with the shared pack.py, gate PASS, every quote and mark held against the vault by separate code; the reading is job 1 of ONE DESK)
- [x] D18 · 1 · Pack and Bank Physics Ch 6 (26 Dec 2026: built with the shared pack.py, gate PASS, every quote and mark held against the vault by separate code; the reading is job 1 of ONE DESK)
- [x] D18 · 1 · Pack and Bank Physics Ch 7 (26 Dec 2026: built with the shared pack.py, gate PASS, every quote and mark held against the vault by separate code; the reading is job 1 of ONE DESK)
- [x] D18 · 1 · Pack and Bank Physics Ch 8 (26 Dec 2026: built with the shared pack.py, gate PASS, every quote and mark held against the vault by separate code; the reading is job 1 of ONE DESK)
- [x] D18 · 1 · Pack and Bank Physics Ch 11 (26 Dec 2026: built with the shared pack.py, gate PASS, every quote and mark held against the vault by separate code; the reading is job 1 of ONE DESK)
- [x] D18 · 1 · Pack and Bank Physics Ch 12 (26 Dec 2026: built with the shared pack.py, gate PASS, every quote and mark held against the vault by separate code; the reading is job 1 of ONE DESK)
- [x] D18 · 1 · Pack and Bank Physics Ch 13 (26 Dec 2026: built with the shared pack.py, gate PASS, every quote and mark held against the vault by separate code; the reading is job 1 of ONE DESK)
- [x] D18 · 1 · Pack and Bank Physics Ch 14 (26 Dec 2026: built with the shared pack.py, gate PASS, every quote and mark held against the vault by separate code; the reading is job 1 of ONE DESK)
- [x] D18 · 3 · Mocks Maths 1 to 10 from the reserve, each with its KEY (26 Dec 2026: built, all checks by code pass; the look of somebody else is job 3 of ONE DESK)
- [x] D18 · 3 · Mocks Chemistry 1 to 10 from the reserve, each with its KEY (26 Dec 2026: built, all checks by code pass; the look of somebody else is job 3 of ONE DESK)
- [x] D18 · 3 · the gate again on Physics Mocks 1 to 10 (26 Dec 2026: built, all checks by code pass; the look of somebody else is job 3 of ONE DESK)
- [x] D18 · 5 · Packs and Banks for the chapters already taught: Physics 9, 10 · Chemistry 6, 7 · Maths 5, 6 (26 Dec 2026: built from the newest vaults with the L-43 filter, gate PASS, checked by separate code)
- [x] D18 · 5 · brought up to date with the newest vaults and the L-43 filter: Physics 1, 2 · Chemistry 8, 9 · Maths 7 (26 Dec 2026: built from the newest vaults with the L-43 filter, gate PASS, checked by separate code)
- [x] D18 · 6 · English: Pack and Bank for every chapter still missing (Flamingo prose and poems, Vistas), one for reading, one for writing (26 Dec 2026: built, merged on 26 Dec)
- [x] D18 · 6 · PE: a Pack and a Bank for every unit (26 Dec 2026: built, merged on 26 Dec)
- [x] D18 · 6 · three mocks each for English and PE, from the newest whole board papers, with their KEY (26 Dec 2026: built; PE checked by a fresh reader; the check of the English ones is job 4 of ONE DESK)


## Sat 26 Dec 2026 · ONE DESK (MI-00 D19; `instructor/orders/2026-12-26 ONE DESK, what is left.md`). One session, one job at a time, no wake-ups
- [x] DESK 1 · read the Packs as her Professor would, in the order her classes reach them: Physics 14, 8, 11, 5, 6, 12, 13, 7 · Chemistry 5, 4, 1, 3, 2 · Maths 12, 1, 9, 10, 11, 2 · then the rest (30 Dec 2026: all 37 read; one line a chapter below; words held against the vault by `fresh_check.py`, numbers by `recount.py`, none differs)
- [x] D20 · the 18 lanes ticked (30 Dec, 2:20 pm): all of them are finished, their work is merged here; this session is "⭐ MAIN · One desk"
- [x] D20 · new years added (30 Dec 2026, vault ENG B11): English 2022 and 2023 in all 21 Packs and Banks (93 board papers instead of 57), in the list "What to learn first" (13 pages) and in the likely bank (266 questions instead of 240: 26 more for the thin kinds, every one held against the kept questions by a reader's eye); counted again by separate code: 3,318 and 664 numbers equal. Chemistry and Maths 2022: in Packs and Banks since 28 Dec; tested for the forecast, it doesn't make it better, so the forecast stays (`instructor/predictions/2027/checks/2026-12-30 Does 2022 help the forecast.md`)
- [x] DESK 2 · the nine prediction papers of Physics, Chemistry and Maths: print again, fresh check, cleared (replaces D17 · 5 session one) **State 30 Dec, 1:20 pm:** Physics read three times (every number, sign and mark right), 37 of 39 places mended and printed again (two left on purpose); next: (1) one fresh reader for the mended places and for the typeset questions against the board's own print (list in `instructor/predictions/2027/checks/`), (2) one for Chemistry, (3) one for Maths; then "cleared".
  - **Physics A, B, C: cleared (30 Dec, 4:00 pm).** Four readings, every fault mended at its cause, the last look PASS on all three (`instructor/predictions/2027/checks/2026-12-30 Physics papers, fourth reading.md`). Chemistry and Maths: NOT cleared yet.
  - **Chemistry A, B, C: cleared (30 Dec, 9:25 pm); Mock Chemistry 1 checked.** One fresh reader, every fault mended at its cause, looked at again until PASS (`instructor/predictions/2027/checks/2026-12-30 Chemistry papers, fresh reading.md`). Each kind of fault is now a search by code over papers and mocks: `clerkwords.py`, `pagebreaks.py` (L-68).
  - **Her word (30 Dec, 8:28 pm): go on with Chemistry and Maths; work first, the task sheet after it; then stop and let her decide about the rest.**
  - **Maths A, B, C: cleared (30 Dec, 10:35 pm); Mock Maths 1 checked.** Every answer right, every fault was print, mended at its cause, looked at again by a second fresh reader until PASS (`instructor/predictions/2027/checks/2026-12-30 Maths papers, fresh reading.md`). New search by code: `timesigns.py` (L-69). **All nine papers of Physics, Chemistry and Maths are cleared.** `instructor/tools/unfinished/` is dropped (it stays in the git history).
  - **Now: stopped, as promised (30 Dec, 10:35 pm). She has the task sheet and decides what comes next (jobs 12 to 15 of `instructor/TASK-SHEET.md`).**
  - How to go on with a mock, when she says so (written 30 Dec, 4:00 pm; Chemistry and Maths are done, mock 1 of Physics is next): `python3 instructor/tools/reader.py CHE <folder outside the repo>` lays out the pictures, our questions beside the board's print and the ORDER; the words of the KEY lines are already held against the board's scheme pages by code (`keypages.py`: Chemistry and Maths clean); (3) mock 1 of Physics (`reader.py PHY <folder> 1`). A reader takes about a fifth of a 5-hour window, so none is started while a class of hers needs the window. Prints an eye must see in the mocks: Chemistry 3 Q8, 4 Q5, 5 Q18, Physics 9 Q21; Chemistry 2 Q33 side (b): parts add to 6, the scheme gives 5.
- [ ] ⏸ (waits for her new plan, MI-00 D21) DESK 3 · the thirty mocks: the look of somebody who did not build them, number 1 of each subject first (needed 13, 15 and 17 January)
- [ ] ⏸ (waits for her new plan, MI-00 D21) DESK 4 · English prediction papers A and B and mocks 1 to 3: the fresh check (replaces D17 · 5 session two)

### DESK 1, chapter by chapter (30 Dec 2026)
- [x] DESK 1 · Physics Ch 1 · read; 13 ideas became 15, set by question kind: charge and sharing, Coulomb force, net force, field and field lines, zero field, uniform field, flux, dipole, torque, ring, Gauss's law in five; every written kind of question named
- [x] DESK 1 · Physics Ch 2 · read; nothing had to move; every written kind of question named
- [x] DESK 1 · Physics Ch 3 · read; nothing had to move; every written kind of question named
- [x] DESK 1 · Physics Ch 4 · read; four ideas renamed so that a Professor understands them (force on a conductor, axis of a loop, Ampere's law, magnetic moment); every written kind of question named
- [x] DESK 1 · Physics Ch 5 · read; nothing had to move; every written kind of question named
- [x] DESK 1 · Physics Ch 6 · read; nothing had to move; every written kind of question named
- [x] DESK 1 · Physics Ch 7 · read; nothing had to move; every written kind of question named
- [x] DESK 1 · Physics Ch 8 · read; nothing had to move; every written kind of question named
- [x] DESK 1 · Physics Ch 9 · read; mirrors, critical angle, thin lens, lens in another medium, prism (path, numericals) and the reasons behind instruments set apart; one question moved to refraction at a spherical surface; every written kind of question named
- [x] DESK 1 · Physics Ch 10 · read; 10 ideas became 14: proofs with Huygens' construction, coherent sources, fringe width, what changes the fringes, two wavelengths, the central maximum; every written kind of question named
- [x] DESK 1 · Physics Ch 11 · read; threshold and work function, why the wave theory fails, and de Broglie numericals set apart; every written kind of question named
- [x] DESK 1 · Physics Ch 12 · read; one kind moved under Bohr's postulates; every written kind of question named
- [x] DESK 1 · Physics Ch 13 · read; nothing had to move; every written kind of question named
- [x] DESK 1 · Physics Ch 14 · read; nothing had to move; every written kind of question named
- [x] DESK 1 · Chemistry Ch 1 · read; one kind moved to reverse osmosis; every written kind of question named
- [x] DESK 1 · Chemistry Ch 2 · read; eight kinds moved: equilibrium constant, conductivity graphs, Kohlrausch, cells; every written kind of question named
- [x] DESK 1 · Chemistry Ch 3 · read; three kinds moved: half-life, zero order; every written kind of question named
- [x] DESK 1 · Chemistry Ch 4 · read; nothing had to move; every written kind of question named
- [x] DESK 1 · Chemistry Ch 5 · read; nothing had to move; every written kind of question named
- [x] DESK 1 · Chemistry Ch 6 · read; nothing had to move; every written kind of question named
- [x] DESK 1 · Chemistry Ch 7 · read; nothing had to move; every written kind of question named
- [x] DESK 1 · Chemistry Ch 8 · read; all questions set by kind instead of keywords, 22 ideas; every written kind of question named
- [x] DESK 1 · Chemistry Ch 9 · read; all questions set by kind instead of keywords, 19 ideas; every written kind of question named
- [x] DESK 1 · Chemistry Ch 10 · read; one kind moved to the structure of proteins; every written kind of question named
- [x] DESK 1 · Maths Ch 1 · read; nothing had to move; every written kind of question named
- [x] DESK 1 · Maths Ch 2 · read; nothing had to move; every written kind of question named
- [x] DESK 1 · Maths Ch 3 · read; nothing had to move; every written kind of question named
- [x] DESK 1 · Maths Ch 4 · read; nothing had to move; every written kind of question named
- [x] DESK 1 · Maths Ch 5 · read; nothing had to move; every written kind of question named
- [x] DESK 1 · Maths Ch 6 · read; nothing had to move; every written kind of question named
- [x] DESK 1 · Maths Ch 7 · read; nothing had to move; every written kind of question named
- [x] DESK 1 · Maths Ch 8 · read; nothing had to move; every written kind of question named
- [x] DESK 1 · Maths Ch 9 · read; nothing had to move; every written kind of question named
- [x] DESK 1 · Maths Ch 10 · read; nothing had to move; every written kind of question named
- [x] DESK 1 · Maths Ch 11 · read; nothing had to move; every written kind of question named
- [x] DESK 1 · Maths Ch 12 · read; nothing had to move; every written kind of question named
- [x] DESK 1 · Maths Ch 13 · read; nothing had to move; every written kind of question named
