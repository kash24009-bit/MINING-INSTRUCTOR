# One desk: what is left, and how it goes on

Saturday 26 December 2026. Kashvi, 9:59 am: *"I stopped it because for 30% is I need for 2 days, Saturday and Sunday … I want you to tidy all up because it has open 13 to 15 lanes."*

**There are no lanes any more.** Everything that P1 to P8 and PE and English had built is merged here, on `claude/one-desk-26-dec`. The old branches stay as they are; nothing on them is missing here, apart from twelve scheme pictures that the main session itself took out at 7:28 am (commit 4524b12). This page replaces `2026-12-25 LANES, who builds what.md` and the order of work in 37b.

## How one session works
1. **One session at a time.** Duet or Claude Code, never both: the newest save carries the ledgers, the other one's work would be left behind.
2. **Start:** clone with `GIT_LFS_SKIP_SMUDGE=1`, this branch, `python3 tools/mi.py boot`. Read CLAUDE.md's list and this page. If your session has to use a branch of its own, that's fine: boot brings this state over, and the next boot finds yours by its stamp.
3. **Take the first open job below,** only that one. Save after every part: `python3 tools/mi.py save "<what>"`. When it is done: at most five lines to her, then stop. She says "next".
4. **No wake-ups and no schedule,** for yourself or anybody else. When a limit or the credit runs out: save and stop. Nothing goes on without her word (MI-00 D19).
5. **In Duet:** do the work in Duet's own task. Never start or resume a Claude Code session from there: the Duet credit doesn't pay for it, her classes' usage would.
6. **At most one helper,** and only as the checker. Whoever built a thing never checks it.
7. **Secret:** she sits the mocks and prediction papers herself and can read your chat. Never write what is in one, nor which chapter a question comes from. Counts and PASS or FAIL only (L-53, L-54, L-56).

## What is finished
- **Packs and Banks: all 37 chapters** of Physics (14), Chemistry (10) and Maths (13), all built on 26 December with the shared `pack.py` from the newest vaults, each with its page Priorities, gate PASS on 37 of 37. New that morning: Chemistry 3, 6, 7 and Physics 9, 10, 11, 12.
- **Checked by separate code** (`instructor/tools/fresh_check.py`, not the gate): 6,899 question entries (every one of the 6,343 in the Banks, and those in the Packs), 9,442 pieces of wording and 9,256 pieces of scheme lines held against the vault. Not one differs, no mark is wrong, no reserved or held question and no deleted topic stands in one. (The check still names eight places, all its own: the two sample papers of 2021-22 share one label, and twice it reads "also in 2 other sets" as board text.)
- **PE:** a Pack and a Bank for all ten units, the list, the bank, prediction papers A and B, mocks 1 to 3, all with their KEYs, checked by a fresh reader and mended.
- **English:** a Pack and a Bank for all 19 chapters, for reading and for writing, the list, the bank. The papers are job 4.
- **What to learn first** and **The most likely questions** for Physics, Chemistry and Maths.

## The four jobs, in the order she needs them
**1 · Read the Packs as her Professor would.** The code can't see whether a question stands under the wrong idea, whether an idea's name is understandable, or whether something a student needs is missing. In the order her classes reach them (Board Teacher v21): Physics 14, 8, 11, 5, 6, 12, 13, 7 · Chemistry 5, 4, 1, 3, 2 · Maths 12, 1, 9, 10, 11, 2 · then Physics 9, 10, Chemistry 6, 7, Maths 5, and last the older ones. Already read by somebody: Physics 8, 13, 14, and Maths 3, 4, 6, 13, which a fresh helper also checked: only a short look there. Mend at the cause (rules file, `ncert_sections.csv`), build, gate, `fresh_check.py`. Physics 9, 10, 11 and 12 are first builds: their ideas come from the pattern families alone, so read these most carefully. The section numbers follow the rationalised printing; the Professor's own PDF wins.
*Done when:* one line per chapter in PROGRESS: read, what was moved.

**2 · The nine prediction papers** (Physics, Chemistry, Maths A, B, C). Drawn and built; after the first check eleven places, and later two more, were drawn again (`predict.py`, `left-out.csv`), and not every paper has been printed since. Left: finish or drop the unfinished pieces in `instructor/tools/unfinished/` (typeset formulas, scheme drawings), print all nine papers and KEYs once more, then a fresh helper: marks by code, every question worked against its scheme, every page looked at. **None is cleared until then.**
*Done when:* PASS on nine of nine, and the word "cleared" stands in PROGRESS.

**3 · The thirty mocks** (Physics, Chemistry, Maths 1 to 10). Built, all checks by code pass; some drawings were being cut again when it stopped. Left: the look of somebody who didn't build them. **Start with number 1 of each subject:** her first full papers are planned for Wed 13 January (Chemistry), Fri 15 January (Maths) and Sun 17 January (Physics).
*Done when:* `mocks.csv` says "checked".

**4 · The English papers:** prediction papers A and B, mocks 1 to 3. 19 of 58 places were swapped and everything printed again on 26 December; the fresh check was running when it stopped. Where it stands: `instructor/packs/checks-pe-english/STATE.md`. She needs them on 1 and 3 March.
*Done when:* a fresh reader has worked every question and looked at every page.

## Not on this list any more
Everything else in 37a and 37b is done. After the real Physics paper (Tue 16 February): score the Physics list the same day (D17 · 7).
