# Maths prediction papers and Mock Maths 1, fresh reading (30 December 2026, 9:25 to 10:05 pm)

One fresh reader who built none of it: all 99 typeset questions compared twice with the board's own print, 114 questions worked against their KEY, all 80 answer letters, 102 pages, 76 pasted pictures. **Every answer is right and the marks add up.** What was wrong was print. Places only; nothing here says what a question asks.

| | must be mended | after the reading |
|---|---|---|
| A | 0 (14 small things) | ready |
| B | 2 | not ready |
| C | 1 | not ready |
| Mock 1 | 6 | not ready |

## Mended at the cause
- Mock 1 KEY Q22, Q26, Q32 (b), Q35: the board's times sign was set as the letter x; a derivative by a Greek letter was torn; "at …" under a bracket stood in code words. Three rules of the typesetter (`mathtext.py`), then a search by code over all papers, mocks and the bank (`instructor/tools/timesigns.py`, 3,513 texts): six more places in mocks 7, 8, 9 and 10 that nobody had read yet, mended with it.
- Mock 1 paper Q24 and Q38: the picture was cut too tight at its top; cut again by hand (`crops.py`, BY_HAND). Q11: a stray dot is gone.
- B KEY Q30: a heading torn inside a formula; the same in mocks 2, 6, 9 and 10. Rule mended (`papers.py`).
- B paper Q18: the board's own print instead of our type; so also A Q15, Q17, Q23, B Q21, Q29, Q32, C Q19.
- C KEY Q21 (a): x along i, no longer one Greek letter.
- Mock 1 KEY Q36: words about where a note stands on the scheme's page are gone.
- A KEY Q34: the sides have their names (a) and (b), as on the page.
- Names of sides, question number and marks stand level with the first line, also when it holds a fraction. Corner points of a table stand in columns. "… answer the following:" goes with its first part when a question runs over a page.
- Coloured pictures of the board keep their pale tones (102 pictures; before, everything pale turned white).
- New notes on slips of the board: A Q13 and Q31, C Q38, Mock 1 Q30.

## Left as they are (small, nothing to misread)
- KEY C Q35 line 3, KEY C Q28 (b) line 2, KEY B Q28 (a) line 1, KEY B Q38 (i), KEY C Q28 (a), KEY M1 Q24 and Q38 (i): line breaks and small figures. KEY A Q28 (a), Q34 (a), Q35, Q36 (iii): looks only.
- A Q15 and Q17 have their options as (a) to (d), as the board printed them that year; the KEY says (A) to (D).

## The end of it (30 December, 10:35 pm)
- A second fresh reader looked at all 48 mended places, the eight newly pasted questions and all 75 pages, then once more at the pages that changed after that.
- **A: PASS, B: PASS, C: PASS.** Mock 1: PASS.
- **Cleared: Maths 2027, prediction papers A, B and C.**
