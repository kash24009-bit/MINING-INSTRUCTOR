# Plan patterns (MI-01 §4)

*Computed on 11 Dec 2026 by `instructor/tools/plan_patterns.py` from the vaults that `tools/mi.py` loaded (each vault's own PROGRESS.md, STATE.json and INSTANCES). A vault is a snapshot: mining that ran after it was saved shows up at the next load. Usage: S6 at 40 minutes per 54 rows (measured, 4 Dec 2026); S7 and S8 at about 2 sessions a year (Physics owed 10 to 12 closing sessions for 5 years).*


## Physics

Vault: batch 12, saved 2026-11-22 (`PHY-VAULT-B12-20261122-0422-33897r.json`). Years closed: none. Questions left open in its queue (never blocking): 230.

| Year | Rows | Coded | Papers, schemes and year check | Pattern lines still open |
|---|---|---|---|---|
| 2022 | 757 | 757 | not done: 1 YC line | S7, S8 |
| 2023 | 1501 | 1501 | not done: 1 YC line | S7, S8 |
| 2024 | 1505 | 1505 | done | S7, S8 |
| 2025 | 1723 | 1712 | not done: 1 S5 line, 1 YC line | S5 (no scheme), S7, S8 |
| 2026 | 1421 | 1416 | done (no year-check line in its plan) | S5 (no scheme), S7, S8 |

**Ready for the pattern phase now:** 2024, 2026. **Still mining:** 2022, 2023, 2025.

**`Patterns <year>.` sessions it needs, in order (oldest year first, each year only once its mining is done):**

- `Patterns 2022.`: S7 and S8 (about 2 sessions) · waits until the year's mining is done.
- `Patterns 2023.`: S7 and S8 (about 2 sessions) · waits until the year's mining is done.
- `Patterns 2024.`: S7 and S8 (about 2 sessions).
- `Patterns 2025.`: S5 TRANSFERRED/INFERRED steps for its papers with no scheme; S7 and S8 (about 2 sessions) · waits until the year's mining is done.
- `Patterns 2026.`: S5 TRANSFERRED/INFERRED steps for its papers with no scheme; S7 and S8 (about 2 sessions).

In all: about 0.0 hours of S6 sorting, plus about 10 to 12 sessions of S7 and S8.

**Mining lines still open (the subject's own Go sessions, not the pattern phase):**

- 2025 YC year check: every row checked by script, then a blind re-reading of the suspects, the figure directions and a sample (PHY-08 Y§11)
- 2023 YC year check: every row checked by script, then a blind re-reading of the suspects, the figure directions and a sample (PHY-08 Y§11)
- 2022 YC year check: every row checked by script, then a blind re-reading of the suspects, the figure directions and a sample (PHY-08 Y§11)
- 2025 S5 scheme SQP2425-042 (FL-cab79baad0, the 2024-25 sample-paper scheme; in no repository: waits for her upload)


## Maths

Vault: batch 2, saved 2026-12-07 (`MAT-VAULT-B02-20261207-1303-7213r.json`). Years closed: none. Questions left open in its queue (never blocking): 30.

| Year | Rows | Coded | Papers, schemes and year check | Pattern lines still open |
|---|---|---|---|---|
| 2025 | 325 | 0 | not done: 1 S2b line, 1 S3 line, 8 S4 lines, 23 S5 lines, 1 YC line | S6, S7, S8 |
| 2026 | 1087 | 0 | done | S6, S7, S8 |

**Ready for the pattern phase now:** 2026. **Still mining:** 2025.

**`Patterns <year>.` sessions it needs, in order (oldest year first, each year only once its mining is done):**

- `Patterns 2025.`: S6 for 325 rows (about 4.0 hours; more once the year's remaining papers are mined); S7 and S8 (about 2 sessions) · waits until the year's mining is done.
- `Patterns 2026.`: S6 for 1087 rows (about 13.4 hours); S7 and S8 (about 2 sessions).

In all: about 17.4 hours of S6 sorting, plus about 4 to 5 sessions of S7 and S8.

**Mining lines still open (the subject's own Go sessions, not the pattern phase):**

- 2025 S2b BLUEPRINTS rows: each paper's row is written with it at S3/S4
- 2025 S3 2025C-65S1 ledger (origin of series 65/S, compartment)
- 2025 S4 siblings 65/1: 2025-6512, 2025-6513
- 2025 S4 siblings 65/2: 2025-6522, 2025-6523
- 2025 S4 siblings 65/4: 2025-6542, 2025-6543
- 2025 S4 siblings 65/5: 2025-6552, 2025-6553
- 2025 S4 siblings 65/6: 2025-6562, 2025-6563
- 2025 S4 siblings 65/7: 2025-6572, 2025-6573
- 2025 S4 siblings 65/S: 2025C-65S2, 2025C-65S3
- 2025 S4 visually-impaired papers (compared with every series): 2025-65B, 2025C-65BS
- 2025 S5 scheme 65/1/1 (XII_MS 041_65-1-1 Mathematics 2024-25_.pdf)
- 2025 S5 scheme 65/1/2 (XII_MS 041_65-1-2 Mathematics 2024-25_.pdf)
- 2025 S5 scheme 65/1/3 (XII_MS 041_65-1-3 Mathematics 2024-25_.pdf)
- 2025 S5 scheme 65/2/1 (XII_MS 041_65-2-1 Mathematics 2024-25.pdf)
- 2025 S5 scheme 65/2/2 (XII_MS 041_65-2-2 Mathematics 2024-25.pdf)
- 2025 S5 scheme 65/2/3 (XII_MS 041_65-2-3 Mathematics 2024-25.pdf)
- 2025 S5 scheme 65/4/1 (XII_MS 041_65-4-1 Mathematics 2024-25.pdf)
- 2025 S5 scheme 65/4/2 (XII_MS 041_65-4-2 Mathematics 2024-25.pdf)
- 2025 S5 scheme 65/4/3 (XII_MS 041_65-4-3 Mathematics 2024-25.pdf)
- 2025 S5 scheme 65/5/1 (XII_MS 041_65-5-1 Mathematics 2024-25.pdf.pdf)
- 2025 S5 scheme 65/5/2 (XII_MS 041_65-5-2 Mathematics 2024-25.pdf.pdf)
- 2025 S5 scheme 65/5/3 (XII_MS 041_65-5-3 Mathematics 2024-25.pdf.pdf)
- 2025 S5 scheme 65/6/1 (XII_MS 041_65-6-1 Mathematics 2024-25_.pdf)
- 2025 S5 scheme 65/6/2 (XII_MS 041_65-6-2 Mathematics 2024-25_.pdf)
- 2025 S5 scheme 65/6/3 (XII_MS 041_65-6-3 Mathematics 2024-25_.pdf)
- 2025 S5 scheme 65/7/1 (XII_MS 041_65-7-1 Mathematics 2024-25.pdf)
- 2025 S5 scheme 65/7/2 (XII_MS 041_65-7-2 Mathematics 2024-25.pdf.pdf)
- 2025 S5 scheme 65/7/3 (XII_MS 041_65-7-3 Mathematics 2024-25.pdf.pdf)
- 2025 S5 scheme 65/B (XII_MS 041_65 (B) Mathematics 2024-25.pdf.pdf)
- 2025 S5 scheme 65/B/S (MS 041_65(B)S Mathematics 2024-25.pdf)
- 2025 S5 scheme 65/S/1 (MS 041_65-S-1 Mathematics 2024-25.pdf)
- 2025 S5 scheme 65/S/2 (MS 041_65-S-2 Mathematics 2024-25.pdf)
- 2025 S5 scheme 65/S/3 (MS 041_65-S-3 Mathematics 2024-25.pdf)
- 2025 YC year check: every row checked by script, then a blind re-reading of the suspects, the figure directions and a sample (MAT-08 Y§11)


## Chemistry

Vault: batch 1, saved 2026-12-07 (`CHE-VAULT-B01-20261207-0509-3930r.json`). Years closed: none. Questions left open in its queue (never blocking): 40.

| Year | Rows | Coded | Papers, schemes and year check | Pattern lines still open |
|---|---|---|---|---|
| 2026 | 1550 | 0 | not done: 1 YC line | S6, S7, S8 |

**Ready for the pattern phase now:** no year. **Still mining:** 2026.

**`Patterns <year>.` sessions it needs, in order (oldest year first, each year only once its mining is done):**

- `Patterns 2026.`: S6 for 1550 rows (about 19.1 hours; more once the year's remaining papers are mined); S7 and S8 (about 2 sessions) · waits until the year's mining is done.

In all: about 19.1 hours of S6 sorting, plus about 2 sessions of S7 and S8.

**Mining lines still open (the subject's own Go sessions, not the pattern phase):**

- 2026 YC year check: every row checked by script, then a blind re-reading of the suspects, the figure directions and a sample (CHE-08 Y§11)

