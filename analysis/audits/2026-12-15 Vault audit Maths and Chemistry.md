# Vault audit · Maths and Chemistry · Tue 15 Dec 2026

*The instructor's quality and accuracy test of the newest Maths and Chemistry vaults, at her request. The instructor reads vaults and never writes to them (MI-00 D1): every finding below is for the miner to act on, or for the instructor's own tools. Every number here was printed by code first (`instructor/tools/vault_marks_check.py`, `instructor/tools/vault_accuracy.py`, the vault kit's own `validate`); raw output in `2026-12-15 accuracy raw output.txt`.*

## What was tested
- **Maths:** `MAT-VAULT-B05-20261214-1148-20310r.json` (branch `claude/project-thread-892spc` of `MATHS-MINING-INSTRUCTIONS`): 3384 question rows, 4139 scheme lines, board years 2024, 2025, 2026 and the 2026-27 sample paper.
- **Chemistry:** `CHE-VAULT-B05-20261214-1121-17382r.json` (branch `claude/duet-chemistry-2024-up4486` of `CHEMISTRY-MINING-INSTRUCTIONS`): 4906 question rows, 3745 scheme lines, the same years.
- **2023 is not in either vault.** No vault on any branch of either mining repository holds a 2023 paper (checked every branch on 15 Dec). Her 2023 papers are uploaded (`MATHS-PYQ-2023`, `MATHS-PYQ-2023-2-AND-MS`, `MATHS-2023--2-MS`, `CHEM-2023-MS`, `CHEM-PHYSICS-2023-PYQS`) but not mined yet.

## 1 · The vault's own checks
Both vaults pass all 16 of the kit's checks (`pyqkit.py validate`): headers, unique ids, every row tied to a file and a page, marks equal to the blueprint on every paper (63 Maths, 64 Chemistry), continuous question numbers, OR pairs, relations, scheme provenance, pattern codes all VERIFIED, topic ids in the syllabus, no duplicate files. Quarantined papers: none.

## 2 · The instructor's own structural checks
| Check | Maths | Chemistry |
|---|---|---|
| Scheme lines on every non-VI origin row | 2024 main 444/444, compt 80/80; 2025 main 530/530, compt 133/133; 2026 main 453/454, compt 129/129 | every year and exam: all rows (2024 main 660/660 … 2026 compt 191/191) |
| Scheme provenance | PRINTED only (no TRANSFERRED or INFERRED lines) | PRINTED only |
| Scheme marks = printed marks, per question (OR once per side) | all but 2 questions | all but 20 questions |
| Shuffle rows whose text differs from their origin | 0 | 0 |
| Rows per set-1 main paper (2024 · 2025 · 2026) | 52.2 · 54.2 · 54.4 | 75.4 · 76.8 · 77.6 |
| Scheme lines per set-1 main paper (2024 · 2025 · 2026) | 118.8 · 118.3 · 119.6 | 104.0 · 109.2 · 111.6 |
| Rows needing a figure that have no FIGURES row | 0 of 505 | 0 of 295 |

**Every exception is explained, and none is a mining error:**
- Maths `2025-6563-Q23`: the board's scheme awards 1 + 1 + 1 = 3 on a 2-mark question; the miner recorded it as printed and noted it.
- Maths `2024-6523-Q20`: the board printed the assertion–reason answer (D) with no mark beside it; recorded as printed, noted.
- Maths `2026-6533-Q33-d2`: the one 2026 origin row with no scheme line of its own (the second demand of a question whose lines sit on its first demand).
- Chemistry, 20 questions, all 2024: the 2024 papers' "Answer any three of the four" (3 marks) and "Answer any five of the seven" (5 marks) questions; every part has its own 1-mark line, so the lines total 4 and 7. A real board format, noted on every row.
- Repeated text inside one paper (Maths 2, Chemistry 28): every case is one question with two demands ("define … ; state …") stored as two linked rows (`-d1`, `-d2`) by design.
- **The depth of mining is the same in every year:** the rows and scheme lines per paper above differ by less than 8% between 2024, 2025 and 2026, so the 2024 and 2025 work matches the 2026 work.
- **Chapter tags:** every Maths Ch 7 and Ch 8 and Chemistry Ch 8 and Ch 9 row (all years) was screened by keyword; every row the screen flagged was read and is in its right chapter.

## 3 · Accuracy against the board's own PDFs (word for word)
Each vault row of a paper was compared with the text of the page it names (± 1 page), from the PDF's text layer, or by OCR (tesseract) where the paper is a scan. Maths notation (sqrt, vec, ∫, ∴), chemical formulas and the miner's own notes are left out of the comparison; for the schemes, letters are matched with spaces ignored, because the scheme PDFs often lose the spaces between words.

| Paper | Source file sha256 = vault's FILES row | Items | Word match |
|---|---|---|---|
| Chemistry 2024 · 56/1/1 question paper | yes | 78 | 97.1% |
| Chemistry 2024 · 56/4/1 question paper (scan, OCR) | yes | 63 | 100.0% |
| Chemistry 2025 · 56/1/1 question paper (scan, OCR) | yes | 74 | 99.6% |
| Chemistry 2025 · 56/6/2 question paper | yes | 78 | 99.1% |
| Maths 2024 · 65/1/1 question paper | yes | 37 | 99.2% |
| Maths 2024 · 65/4/1 question paper | yes | 40 | 99.4% |
| Maths 2025 · 65/1/1 question paper (scan, OCR) | yes | 45 | 98.6% |
| Chemistry 2024 · 56/S/1 marking scheme | yes | 45 | 88.0% |
| Chemistry 2025 · 56/6/1 marking scheme | yes | 46 | 90.7% |
| Maths 2025 · 65/1/1 marking scheme | yes | 33 | 91.8% |
| Maths 2025 · 65/4/1 marking scheme | yes | 31 | 86.1% |

415 question rows and 155 scheme lines in all (items of 3 or more words), 11 source files, every sha256 matching. **The missing words of every item under 85% were checked, and the ones that were not plainly notation or a note were compared line by line with the PDF: none is a misreading.** The question-paper gaps are a lead-in the board prints once and the vault repeats on each part ("Answer any five questions"), or notation (⊥, ∠). The scheme gaps are drawn structures and graphs that the vault describes in words, "∴" written as "therefore", and the miner's own notes inside the line ("printed after …", "name not printed", "(sic)").

## 4 · Verdict
Both vaults are clean: complete scheme coverage, marks that add up, text that matches the board's papers word for word, the same depth in 2024 and 2025 as in 2026. They are safe to build Packs, papers and mocks from.

## 5 · Improvements (for the miner, or for the instructor's tools)
1. **Mine 2023** (her order: Chemistry 2024 → Maths 2024 → older; 2024 is now done in both). The papers are uploaded; nothing of 2023 is in a vault yet.
2. **Miner's notes sit inside the scheme text.** `STEP-AWARDS.step_text` mixes the board's words with the miner's notes in brackets ("(printed 1x5 in one cell …)", "(drawn)", "(sic)", "373.34 K takes the boiling point of water as 373 K"). The Banks print them as if they were scheme words. Best fix (miner): a separate `note` column. Until then, the instructor's Pack and Bank tool sets these notes apart (see `instructor/LESSONS.md`).
3. **"Any k of n" questions have no field.** The 2024 Chemistry "any three of four" and "any five of seven" rule lives only in each row's note, so a Pack's chapter weight counts 4 or 7 marks for a 3- or 5-mark question. Fix (miner): a choice-rule value on these rows; meanwhile the instructor reads it from the note.
4. **Part marks are often blank.** Multi-part questions without `marks_part` (40 in Maths, most 2024 Chemistry "any" parts) leave the Pack to infer a part's marks from its scheme lines. It works, but a printed part mark is safer.
5. **One Maths 2024 file is not mined:** the VI compartment scheme `MARKING SCHEME 65(B) 2024 Comptt.pdf` (the miner's own open PROGRESS line).
6. **No year is closed** (S8 deferred to the instructor's pattern phase for 2024, 2025 and 2026 in both subjects; MI-00 D2). Until then every analysis is a preview.
7. **The Maths and Chemistry Packs still place questions mostly by keyword rules,** not by the vault's VERIFIED pattern families as Physics does. Done on 15 Dec: Maths Ch 7 and Chemistry Ch 9 place their main codes by code, and "Other …" catch-all rows join their code's idea (LESSONS L-34). Still to do: Maths Ch 8 and Chemistry Ch 8 (open PROGRESS line).
