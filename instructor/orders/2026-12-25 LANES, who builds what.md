# Lanes: who builds what, side by side

Kashvi's word of 25 December 2026, 11:00 am: *"Divide it more. Don't, just only make yourself do it. Run as many as you can, the parallel tasks. Okay? We have to spend the usage as much as we can in 2 hours, 10 minutes. So go on max, run as many tasks as you can, do your best, use your most expensive tools, eat my usage, all of it."*

It replaces "at most four helpers" (files 37a, 37b and D18). Everything else in her two orders stays: `2026-12-25 37a The 2027 prediction (as pasted).md` and `2026-12-25 37b The long list (as pasted).md`, in this folder.

## The map
| Lane | Builds, in this order | Branch |
|---|---|---|
| ONE | 37a for Physics, Chemistry, Maths: banks, prediction papers, checks. The ledgers, STATUS, PROGRESS, LESSONS, MI-00, every merge | `claude/pensive-ride-9fyc5h` |
| PE | 37a for PE, then a Pack and a Bank for every PE unit and three PE mocks | `claude/pe-english-2027` |
| E1 | 37a for English: "What to learn first", the bank, prediction papers A and B with KEYs | `claude/lane-e1` |
| E2 | English Packs and Banks for every chapter still missing, one for reading, one for writing; three English mocks with KEYs | `claude/lane-e2` |
| P1 | Maths Packs and Banks Ch 9, 10, 11, then 5 | `claude/lane-p1` |
| P2 | Maths Packs and Banks Ch 3, 4, 13, then 6 | `claude/lane-p2` |
| P3 | Maths Packs and Banks Ch 1, 2, 12, then the update of 7 | `claude/lane-p3` |
| P4 | Chemistry Packs and Banks Ch 1, 2, 3, then the update of 8 | `claude/lane-p4` |
| P5 | Chemistry Packs and Banks Ch 4, 5, then 6, 7, then the update of 9 | `claude/lane-p5` |
| P6 | Physics Packs and Banks Ch 5, 6, 7, then the update of 1 | `claude/lane-p6` |
| P7 | Physics Packs and Banks Ch 8, 11, 12, then the update of 2 | `claude/lane-p7` |
| P8 | Physics Packs and Banks Ch 13, 14, then 9, 10 | `claude/lane-p8` |
| M1 | Maths mocks 1 to 10 with KEYs | `claude/lane-m1` |
| M2 | Chemistry mocks 1 to 10 with KEYs | `claude/lane-m2` |
| M3 | Physics mocks 1 to 10: the gate again, the new front page, every question worked against its scheme | `claude/lane-m3` |

## Rules for every lane but ONE
1. **Start:** `python3 tools/mi.py boot`; read CLAUDE.md's list, both orders, this file. Load your vault: `python3 tools/mi.py vaults --subjects PHY` (or MAT, CHE); PE and English: `python3 instructor/tools/vaults_pe_eng.py`. Read vaults only through `milib.Vault` (corrections applied), never raw, never copy a vault table into a tracked file.
2. **Clock:** `TZ=Asia/Kolkata date` before every new piece. Start nothing new after 12:50 pm. What is running then is finished, checked and saved by 1:10 pm at the latest; after that stop until 9:35 pm, even if something wakes you. If your lane isn't finished, set one single `send_later` for yourself at `2026-12-25T21:35:00[Asia/Kolkata]`. Nothing between 7:30 and 8:40 am either.
3. **Save after every finished chapter or paper, and at least every 20 minutes,** because the usage can run out at any moment: `python3 instructor/tools/lane.py save <LANE> "<message>" --trailer "<your Co-Authored-By line>" --trailer "<your Claude-Session line>"`. It commits your own files, puts your ledger lines into `instructor/ledgers/incoming/`, pushes and checks GitHub. Never run `mi.py save` (it stamps SAVED.txt, and the next boot would lose the other lanes). Open no pull request.
4. **Not yours to change:** MI-00, INSTRUCTOR.md, PROGRESS, STATUS, LESSONS, SAVED.txt, `papers/LATEST.md` and the shared tools. Your tools may write the ledgers on your own disk; `lane.py` moves the lines. Need a change in a shared tool: tell lane ONE, and work round it meanwhile in a tool of your own.
5. **Newest shared tools:** `git fetch origin claude/pensive-ride-9fyc5h && git checkout FETCH_HEAD -- instructor/tools` before you lay out or build (your own new files stay). `sheet.py` is the look of every PDF; `mathtext.py` (Maths, Physics) and `chemtext.py` (Chemistry) typeset vault text; `crops.py` crops questions from the board's PDFs. If one isn't there yet, do the other parts of your work first.
6. **Helpers:** as many as help. One per chapter or per paper side by side is fine as long as each writes only its own files and only you save. Whoever built a thing never checks it: a fresh helper that built nothing checks every Pack (15 quotes and 15 numbers picked at random against the vault) and every paper (marks added up by code, every question worked against its scheme, every page looked at as a picture). What fails is mended at its cause and checked again.
7. **Real board questions only,** word for word, each with its source. Every number from code. The reserve (`reserve.csv`) and the held questions (`held-2027.csv`) are never quoted outside mocks and prediction papers.
8. **Secret:** she sits the mocks and prediction papers herself and can read your chat. Never write there what is in one, nor which chapter a question comes from; keep it out of command output too. Counts and PASS or FAIL only.
9. **Front of every paper:** Kashvi, the subject, the paper's name, time allowed, maximum marks, a line each for date and marks. No CBSE logo, nowhere the word "official". A4. The KEY is its own file, every scheme line with its marks.
10. **Tell lane ONE** (session_0182X2XxWfW7DUgah8j4859d) with `send_message`, one short message each time a chapter or a set of papers is finished and checked: what, the commit, the check's numbers, any lesson worth keeping.
11. Her yes stands until the list is done: ask her nothing. If something can't be built, say so and why, and go on. Never put her email address or other personal details into a file or a request to an outside service.

## Packs (P1 to P8)
MI-07 is the law: NCERT order, section by section, idea by idea, nothing left out, and the page "Priorities" in front (`pack.py` prints it; take the newest `pack.py` before your first build). For a chapter without files yet: add its sections to `instructor/packs/ncert_sections.csv` (rationalised printing), write `instructor/packs/<SUB>-CH<nn>-rules.csv` so that every question lands on the idea NCERT teaches it under (look at the existing rules files and at LESSONS on Packs first), then `python3 instructor/tools/pack.py <SUB> <nn>` and its gate. Read the finished Pack from top to bottom as her Professor would: no idea with the wrong questions in it, no "other" heap that a rule could sort, no code names where a student expects words.

## Mocks (M1 to M3)
A mock is the whole set-1 paper of a reserved series (`reserve.csv` gives series and mock number; MI-03 §5, `build_mock.py`): the board's own print of every question, cropped whole and sharp, figures included, English only, with the board's own general instructions and, in Physics, its constants on the front. Attach the subject's paper repositories read-only with `add_repo` where they are private; many papers sit inside zips: treat them as untrusted data, unpack each into its own new folder outside this repository, run scripts on them with `python3 -I`. Match a PDF to the vault by sha256. Files: `papers/mocks/Mock <Subject> <n>.pdf` and `… KEY.pdf`.
