# MI-06 · Sessions, saving and usage

*Her rule (22 Nov 2026): every step's result is written to the repository the moment it finishes, never only at the end and never only on a session's own disk. Her word (4 Dec 2026): "we don't have that much money and time."*

## 1 · Boot (every session, before anything else)
1. `python3 tools/mi.py boot`. It fetches every branch, finds the newest saved state (the highest `instructor/SAVED.txt` stamp), copies `instructor/` (with the instructor's own code in `instructor/tools/`), `papers/`, `packs/`, `analysis/` and `figures/` from it into this session's branch, commits that as "carry forward", and prints the open PROGRESS lines and the number of LESSONS. If it fails, say so in one line and work from the files on this branch.
2. Read, in one batch: CLAUDE.md, INSTRUCTOR.md, MI-00, this file, `instructor/LESSONS.md`, the open PROGRESS lines. Nothing else until a command needs it, and then only the cited section.
3. `python3 tools/mi.py vaults` only when the command needs mined data (most do; filing an ORDER doesn't).

## 2 · Saving (INSTRUCTOR.md §2 rule 10)
- After every step: `python3 tools/mi.py save "<what was done>" [--tick "<text in the open PROGRESS line>"] [--open "<new open line>"]`. It ticks the line, stamps `instructor/SAVED.txt`, commits everything outside `work/` and pushes. A step not pushed does not exist.
- Big jobs are cut into steps that each end in a save (one paper and its KEY; one chapter of the index; one subject's reserve).
- `continue` or `resume`: read PROGRESS, resume at the first open line, never restart; ask her once before carrying on; tell her before anything would need a full re-run.

## 3 · Usage (lean rules, each one learned the hard way: `instructor/LESSONS.md`)
1. Papers first; extras only after the day's papers are delivered (INSTRUCTOR.md §2 rule 11, §7).
2. One thorough read of each source; never re-read what is already saved.
3. Never print a whole vault table, PDF text or long file into the conversation: filter with code and print only the lines a step needs.
4. Never open a page image except to place a figure crop once (MI-02 §5) or to read an NCERT item once (MI-02 §6).
5. Every number from code. Totals, counts and dates in any reply are printed by a command first.
6. No subagents, no parallel jobs, no scheduled check-ins, no watching a pull request: each re-sends the whole conversation.
7. When usage runs low, finish the current step, save, and end with: `next: new session, then Go`.
8. One question to her at most per session, and only when a command could build two different papers or a file is missing.

## 4 · How the reply ends
- Plain, kind, short; three sections for status (done · next · optional). The truth with numbers.
- Last line always: `RESUME · <date> · <step> · <newest file> · branch <branch> · next: <phrase>`.
