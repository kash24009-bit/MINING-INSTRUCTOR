# Second look at PE and English (lane PE, round two) · where it stands (26 Dec, 2:15 am)

Files here that begin with SECRET say what is in the prediction papers and mocks. Kashvi: don't open them before you have sat the papers. The next session: never print them in the chat.

- Checker: `instructor/tools/check_pe_eng.py` (own code; counts only; details in work/check/, not committed). Needs: vaults (`vaults_pe_eng.py`), the board's PDFs read out of the paper repositories by sha256, `crops_pe.py`, `crops_eng.py`, `scheme_figs_pe.py`. `counts/` holds the scripts that count the lists again.
- Swaps by code: `instructor/tools/mend_pe_eng.py` (`pe`, `pe-bank`, `eng`). The plans in `instructor/predictions/2027/` are mended; never run plan_pe.py or plan_eng.py again.
- [x] PE list: every number again from the vault, two marks were rounded twice (2.1, right is 2.2), mended; pages looked at
- [x] PE, one reading of all 330 questions (488 parts): 71 sets that ask the same, 208 smaller demands inside bigger answers, 43 doubted scheme answers
- [x] PE papers A and B: 36 of 74 places swapped (a demand asked twice with a mock or the other paper: 25 -> 2, both in case studies, no better case exists); bank 56 questions without anything a paper or mock asks
- [ ] PE papers A, B and mocks 1 to 3: fresh reader (new questions, 29 doubts, 22 sheets of pages); then its notes into the KEYs, print again
- [x] PE Packs and Banks built again on the new plan; every number, sourced line and bank question checked by code
- [x] English list: 290 numbers right; Question 6 counted too few reports, Question 11 two pairs twice: mended in eng_core.py, list to be printed again after the English swap
- [x] English mocks printed again with the mended cutter; by code no fault
- [ ] English: one reading of all literature questions (work/check/SECRET groups English.txt, made by groups_eng.py), then `mend_pe_eng.py eng`, papers, bank, list, Packs again, fresh check of papers, mocks, pages
- [x] The old PE Question Bank of 15 December shows all 37 questions of every PE paper there is: no three unseen papers exist, the mocks stay
