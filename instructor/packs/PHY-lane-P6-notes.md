# Lane P6: where it stands (25 Dec 2026, 11:30 am)
Order: Physics Ch 5, 6, 7, then the update of Ch 1. Nothing is built yet: stopped at lane ONE's word (usage); it wakes this lane tonight after 9:35 pm.
- **Ch 5:** every open question read; `PHY-CH05-rules.csv` places every code; sections written. Next: newest `pack.py`, build, gate, read-through, fresh check.
- **Ch 6:** every open question read; `PHY-CH06-rules.csv` splits Faraday's law and self-inductance, the other codes keep their family; sections written. Next: the same.
- **Ch 7:** sections by topic only, questions not read, no rules yet. FAM-07-02 needs 7.4 (PH-07-027) and 7.5 (PH-07-028) split off; FAM-07-07 and FAM-07-08 mix 7.4 and 7.5; the AC generator (T-07-07) is NCERT 6.8 but the syllabus and the vault file it under Ch 7: say so in both Packs.
- **Ch 1:** not started.
- `python3 instructor/tools/list_questions.py . 07` lists a chapter's open questions with code, idea and source; reserved ones are only counted.
- Section names and numbers follow the rationalised printing from general knowledge, not from an NCERT file (none is held, MI-00 D12): the Professor's own PDF wins.
- Parallel builds need a copy of the repository each: `pack.py` rewrites `pack_used.csv`.
- **First step when work goes on** (before any build, and before adding a section line): put this lane's section lines back into the table on disk, because `lane.py save` never commits that table and would otherwise overwrite the 42 lines waiting in `incoming/` with only the new ones:
  `python3 -c "import sys; sys.path.insert(0,'instructor/tools'); import lane; print(lane.apply('P6'))"` (tested: gives back exactly the lines saved at 11:25).
