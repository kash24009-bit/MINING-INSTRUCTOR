# Lane P3 · where it stands (saved 25 Dec 2026, before the stop)
Nothing is built or checked yet. Saved: the rules files of Maths Ch 1, 2 and 12, new lines in the rules file of Ch 7, and the NCERT sections
(`instructor/ledgers/incoming/P3-ncert_sections.csv`; put them back into `ncert_sections.csv` if they are missing there). Every question of the four
chapters was read once to write these rules; `python3 instructor/tools/idea_list.py MAT 01 02 12 07 [--full]` shows where each lands.

Next, in this order: newest shared tools (LANES rule 5), then Ch 1, 2, 12, 7, each: `idea_list.py --full` by eye, `pack.py`, gate, read-through,
a fresh helper's check of 15 quotes and 15 numbers, `lane.py save P3`, one message to lane ONE.

To look at while building:
- The section names were not checked against NCERT's own file (its site is blocked from here).
- A question the vault keeps in two halves (`-d1`, `-d2`) counts as two and prints its text twice when both halves land in one idea (Ch 1, Ch 2).
- NCERT ideas the board has not asked in the mined years (empty and universal relation) need their one line; §1.4 of Ch 1 is outside the syllabus.
- Ch 12: the bounded-region idea holds 42 questions; some have their optimum along a whole edge, worth a twist of its own.
- Ch 7: compare the idea list with the saved one (`MAT-CH07-ideas.csv`); the f(a − x) idea also holds the f(a + b − x) questions, so its name should say so.
