# Instructor calibration · Physics (042) · vault batch B12 · board years 2022, 2023, 2024, 2025, 2026 · years closed: none · PREVIEW (not every year is closed)
_TOOL OUTPUT - regenerate with mining_instructor.py analyse; never edit by hand_

Weights chosen (backtested on 2024, 2025, 2026): frac 0.5, last 0.5, sqp 0.5, spread 2, fam 0.5
frac = share of eligible earlier years it was asked in; last = asked the year before; sqp = in that session's sample paper; spread = share of that year's board papers carrying it; fam = its skill family's frac.

## Chance by score group (pooled over the backtest years)

| group | patterns | came back | share of marks it held |
|---|---|---|---|
| 1 | 222 | 20% | 3% |
| 2 | 222 | 27% | 4% |
| 3 | 222 | 25% | 5% |
| 4 | 222 | 33% | 6% |
| 5 | 223 | 32% | 4% |
| 6 | 222 | 35% | 7% |
| 7 | 222 | 42% | 9% |
| 8 | 222 | 46% | 10% |
| 9 | 222 | 46% | 10% |
| 10 | 223 | 66% | 20% |

Return groups: 1 (together 3% of the backtest years' marks; the limit is 5%).

## Against the baselines (same number of patterns studied)

Predicting 2024:
| baseline | patterns | baseline covers | instructor covers |
|---|---|---|---|
| last year only | 458 | 57% | 57% |
| sample paper only | 57 | 10% | 14% |
| kit default score | 226 | 31% | 34% |
| random x100 (mean) | 226 | 27% | 34% |

Predicting 2025:
| baseline | patterns | baseline covers | instructor covers |
|---|---|---|---|
| last year only | 459 | 61% | 63% |
| sample paper only | 57 | 9% | 16% |
| kit default score | 304 | 46% | 52% |
| random x100 (mean) | 304 | 33% | 52% |

Predicting 2026:
| baseline | patterns | baseline covers | instructor covers |
|---|---|---|---|
| last year only | 499 | 63% | 64% |
| sample paper only | 59 | 8% | 20% |
| kit default score | 359 | 56% | 54% |
| random x100 (mean) | 359 | 34% | 54% |

Patterns - trust NOT claimed: at least one baseline matched or beat the instructor in a backtest year.

## Skill families against the baselines (same number of families studied)

Predicting 2024:
| baseline | families | baseline covers | instructor covers |
|---|---|---|---|
| last year only | 171 | 95% | 94% |
| sample paper only | 47 | 38% | 42% |
| kit default score | 73 | 64% | 64% |
| random x100 (mean) | 73 | 39% | 64% |

Predicting 2025:
| baseline | families | baseline covers | instructor covers |
|---|---|---|---|
| last year only | 172 | 95% | 95% |
| sample paper only | 48 | 38% | 45% |
| kit default score | 77 | 62% | 63% |
| random x100 (mean) | 77 | 38% | 63% |

Predicting 2026:
| baseline | families | baseline covers | instructor covers |
|---|---|---|---|
| last year only | 176 | 97% | 95% |
| sample paper only | 47 | 29% | 44% |
| kit default score | 80 | 62% | 64% |
| random x100 (mean) | 80 | 40% | 64% |

Families - trust NOT claimed: at least one baseline matched or beat the instructor in a backtest year.

## How often a pattern came back, by how many earlier years it was asked in

| predicting | level | asked in | came back |
|---|---|---|---|
| 2024 | pattern | 1 of 2 years | 173/455 = 38% |
| 2024 | pattern | 2 of 2 years | 46/87 = 53% |
| 2024 | family | 1 of 2 years | 93/117 = 79% |
| 2024 | family | 2 of 2 years | 58/62 = 94% |
| 2025 | pattern | 1 of 3 years | 157/459 = 34% |
| 2025 | pattern | 2 of 3 years | 120/232 = 52% |
| 2025 | pattern | 3 of 3 years | 36/55 = 65% |
| 2025 | family | 1 of 3 years | 16/33 = 48% |
| 2025 | family | 2 of 3 years | 87/100 = 87% |
| 2025 | family | 3 of 3 years | 58/60 = 97% |
| 2026 | pattern | 1 of 4 years | 80/404 = 20% |
| 2026 | pattern | 2 of 4 years | 103/291 = 35% |
| 2026 | pattern | 3 of 4 years | 76/147 = 52% |
| 2026 | pattern | 4 of 4 years | 27/40 = 68% |
| 2026 | family | 1 of 4 years | 7/20 = 35% |
| 2026 | family | 2 of 4 years | 18/29 = 62% |
| 2026 | family | 3 of 4 years | 82/93 = 88% |
| 2026 | family | 4 of 4 years | 53/58 = 91% |

## Asked last year, or not

| predicting | asked in | incl. last year | not last year |
|---|---|---|---|
| 2024 | 1 yrs | 146/371 = 39% | 27/84 = 32% |
| 2024 | 2 yrs | 46/87 = 53% | - |
| 2025 | 1 yrs | 79/204 = 39% | 78/255 = 31% |
| 2025 | 2 yrs | 104/200 = 52% | 16/32 = 50% |
| 2025 | 3 yrs | 36/55 = 65% | - |
| 2026 | 1 yrs | 31/136 = 23% | 49/268 = 18% |
| 2026 | 2 yrs | 74/191 = 39% | 29/100 = 29% |
| 2026 | 3 yrs | 72/132 = 55% | 4/15 = 27% |
| 2026 | 4 yrs | 27/40 = 68% | - |

## The sample paper as a signal

| predicting | sample-paper patterns never on a board paper | asked that year | sample-paper patterns seen before | asked that year |
|---|---|---|---|---|
| 2024 | 23 | 7 (30%) | 34 | 22 (65%) |
| 2025 | 13 | 4 (31%) | 44 | 26 (59%) |
| 2026 | 16 | 1 (6%) | 43 | 18 (42%) |

## What each older year adds (share of the target's marks already seen)

| predicting | earlier years used | patterns seen | families seen |
|---|---|---|---|
| 2024 | 2023 | 57% | 95% |
| 2024 | 2022+2023 | 64% | 95% |
| 2025 | 2024 | 61% | 95% |
| 2025 | 2023+2024 | 78% | 97% |
| 2025 | 2022+2023+2024 | 80% | 97% |
| 2026 | 2025 | 63% | 97% |
| 2026 | 2024+2025 | 76% | 98% |
| 2026 | 2023+2024+2025 | 82% | 100% |
| 2026 | 2022+2023+2024+2025 | 84% | 100% |

## Study efficiency: the top share of patterns, ranked on earlier years only

| predicting | top share | patterns | marks covered |
|---|---|---|---|
| 2024 | 20% | 113 | 21% |
| 2024 | 40% | 226 | 34% |
| 2024 | 60% | 339 | 47% |
| 2024 | 80% | 452 | 57% |
| 2024 | 100% | 565 | 66% |
| 2025 | 20% | 152 | 34% |
| 2025 | 40% | 304 | 52% |
| 2025 | 60% | 455 | 63% |
| 2025 | 80% | 607 | 73% |
| 2025 | 100% | 759 | 81% |
| 2026 | 20% | 180 | 39% |
| 2026 | 40% | 359 | 54% |
| 2026 | 60% | 539 | 66% |
| 2026 | 80% | 718 | 77% |
| 2026 | 100% | 898 | 84% |
