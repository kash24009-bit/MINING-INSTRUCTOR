# Lane P4 · where it stopped (Fri 25 Dec 2026, 11:25 am)

Chemistry Ch 1, 2, 3, then the update of Ch 8. **No Pack or Bank is built yet.** The 5-hour usage ran out at 11:11 am, right after the reading; three helpers (Ch 2, 3, 8) were started and died before they wrote anything.

**On disk now:** the section lines of Ch 1, 2, 3 (one per syllabus topic) in `ncert_sections.csv`, and `instructor/tools/show_ideas.py`, which lists a chapter's pattern codes, or every idea with its questions as the rules place them. It never prints a reserved question's text, only its code and type.
- `python3 instructor/tools/show_ideas.py . 01 codes`
- `python3 instructor/tools/show_ideas.py . 01 ideas`

**Not checked:** the section numbers of Ch 1 to 3 are the rationalised printing's as known, not compared with a page (the web search had no usage left). Compare them once before the Packs go out.

**Next, in this order**
1. `CHE-CH01-rules.csv`, `CHE-CH02-rules.csv`, `CHE-CH03-rules.csv`: `code:` rules first; subsection lines (`idea:<name>`) for 1.3.1, 1.3.2, 1.4.x, 1.6.1 to 1.6.5, 2.2.1, 2.3.1, 2.4.1, 2.5.1, 2.6.1, 2.6.2, 3.2.2 to 3.2.4, 3.3.1 to 3.3.3, 3.4.1. Read every idea's questions once by eye (L-43).
2. Newest `pack.py` from the first session's branch (it prints the page "Priorities"), then build, gate, read through, a fresh helper's 15 quotes and 15 numbers, save, one chapter at a time.
3. Ch 8: `code:` rules in place of the keyword-only file, the 2023 papers, the L-43 filter; compare the idea list with the saved one.

Several helpers must not run `pack.py` in one folder: each run rewrites `pack_used.csv`. One copy of the repository per chapter (`tools instructor packs work`) keeps them apart.

**First command tonight, after the boot:** the 25 section lines stand only in `instructor/ledgers/incoming/P4-ncert_sections.csv` until the first session merges them. Load them into the table on disk before adding more, or the next `lane.py save` writes the incoming file without them:
`python3 -c "import sys; sys.path.insert(0,'instructor/tools'); import lane; print(lane.apply('P4'))"`
