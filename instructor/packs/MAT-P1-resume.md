# Lane P1 · where it stopped (Fri 25 Dec 2026, 11:11 am IST: the 5-hour usage ran out)

**No Pack, Bank or rules file exists yet for Maths Ch 9, 10, 11 or 5.** The three helpers (Ch 10, 11, 5) stopped before they wrote anything.

Saved:
- `instructor/ledgers/incoming/P1-ncert_sections.csv`: the 21 topic rows of the four chapters. They come from knowledge of the rationalised printing, not from a PDF (NCERT's site is blocked here); the Professor's own PDF wins (MI-00 D12).
- `instructor/tools/p1_dump.py`: `python3 instructor/tools/p1_dump.py . 09 list` prints every question of a chapter; `ideas` in place of `list` groups them under the idea the rules give.
- `instructor/packs/MAT-P1-helper-brief.md`: the brief for a helper that builds one chapter's idea map.

Next, in this order:
1. `git checkout claude/lane-p1`, boot, load the vault, take the newest shared tools. If lane ONE has not merged the section rows, put them back into `instructor/packs/ncert_sections.csv` on this disk.
2. Rules files for Ch 9, 10, 11, then 5 (every question of these chapters has a VERIFIED pattern code, so `code:` rules can place them all; T-10-02 and T-10-03 span several sections and need `idea:` rows).
3. Before the first build: check that the newest `pack.py` also leaves out the questions of `held-2027.csv` (LANES rule 7); on 25 Dec at 11:09 neither that file nor the front page was on lane ONE's branch.
4. Build, gate, read through, a fresh helper's check of 15 quotes and 15 numbers, save, one message to lane ONE per chapter.
