# Second look at PE and English (lane PE, round two) · where it stands

**Paused at Kashvi's word, 26 December, 12:15 pm.** First open item when she says resume: number 1 below.

Files here that begin with SECRET say what is in the prediction papers and mocks. Kashvi: don't open them before you have sat the papers. The next session: never print them in the chat.

## Open, in this order
1. English: print again with the last mends (`build_eng_2027.py papers`, `build_eng_2027.py bank`, `build_pe_eng_mocks.py english`): doubled words out of the writing KEYs, whole advertisement boxes (one mock, four bank pictures). Then `check_pe_eng.py paper ...` and `bank ENG`.
2. English papers A and B and mocks 1 to 3: the fresh reader was cut off at 7:44 after part 1 (questions 1 to 6; its findings are in SECRET-findings-English.csv). Still to do: part 2 (19 swapped questions), part 3 (6 doubts, into SECRET-notes-English.csv), part 4 (34 sheets of pages, after number 1). Its texts lie in the .tgz here (spoilers inside, like a KEY); `counts/engtext.py` makes them again. Then mend, print, check again. KEY notes for English are not wired into build_eng_2027.py yet.
3. PE papers A and B and mocks 1 to 3: a fresh look at the 77 pages printed after the last mends (KEY layout, scheme pictures, shortest layout). The 36 swapped questions are worked (36 right), 20 notes stand in the KEYs.
4. Tell lane ONE: papers, lists, banks, mocks of both subjects checked and saved. Then the last look at the English Packs for reading and writing.

## Done
- [x] Lists: PE every number again from the vault (17 HIGH of 52 held 54%, 33 held 76%, at random 38%), two marks were rounded twice, mended. English 290 table numbers right; Question 6 counted 41 reports, right is 45, mended; Question 11 now 111.
- [x] PE: one reading of all 330 questions; papers A and B: 36 of 74 places swapped (a demand asked twice with a mock or the other paper: 25 -> 2, both in case studies, no better case exists); bank 56 questions, nothing in it that a paper or mock asks.
- [x] English: one reading of all 505 literature questions; papers A and B: 19 of 58 places swapped (3 the same, 20 one inside the other -> 0); bank 240 questions; two bank pictures had lost their last line, cutter mended.
- [x] PE Packs and Banks (10 units) and English Packs and Banks (19 chapters, reading, writing) built on the new plans: every table number, every sourced line and every bank question checked by code; no kept question in them.
- [x] By code, all ten papers and their KEYs: fronts, blueprint, marks, every picture against the vault's words, every scheme line, source lines.
- [x] The old PE Question Bank of 15 December shows all 37 questions of every PE paper there is: no three unseen papers exist, the mocks stay.

## Tools
Checker `instructor/tools/check_pe_eng.py`; swaps `instructor/tools/mend_pe_eng.py` (never run plan_pe.py or plan_eng.py again); `counts/` holds the scripts that count again. A fresh container needs: `vaults_pe_eng.py`, the board's PDFs read out of the paper repositories by sha256, `crops_pe.py`, `crops_eng.py`, `scheme_figs_pe.py`.
