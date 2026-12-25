# Maths · Chapter 8 Application of the Integrals · Chapter Pack

*Built by the Mining Instructor on 2026-12-22; every number computed by `instructor/tools/pack.py` from the Maths vault. Based on 4 mined board years (2023, 2024, 2025, 2026), 75 board papers (main and compartment sets), plus the sample papers. Question text and scheme lines are the vault's, word for word; the vault writes maths in one line (x^2, sqrt(3), vec(E), 3e7 = 3 × 10^7). Text in *[note: …]* inside a scheme line is the miner's reading note (what the scheme drew, how its marks were printed), not the board's words. Point 9 (NCERT star lines) comes when the NCERT PDF is in a repository; ideas with fewer than 4 forms list them all, others list 3 here and the rest in the Bank.*

**How to read the counts.** A question is counted once however many sets printed it; a visually-impaired paper's own questions are counted apart; deleted-syllabus questions are left out of the teaching items.

## The chapter at a glance

**Weight** (average marks per main paper; OR = marks on the two sides of an internal choice, of which she answers one):

| Year | Papers | Compulsory | OR side A | OR side B |
|---|---|---|---|---|
| 2023 | 15 | 5.0 | 0.0 | 0.0 |
| 2024 | 15 | 4.2 | 1.0 | 1.0 |
| 2025 | 18 | 5.0 | 0.0 | 0.0 |
| 2026 | 15 | 4.0 | 1.2 | 1.2 |

**In all:** asked 73 times in 4 of 4 mined years (2023, 2024, 2025, 2026), in 75 of 75 papers, 245 marks in all (each question counted once). Visually-impaired papers only: 9 more.

**Most-asked question types:** numerical 54, MCQ 17, application 1, graph 1.

**Most-asked ideas:** Area of an ellipse or circle (or part of one) (13); Area under a parabola between given lines (13); Case questions: area from a real-life layout (11); Area of the region between a curve and a line (8); Area under a modulus curve: y = |x − a| or y = x|x| (8); Area under a straight line (5).

**Not asked in the mined years:** every syllabus topic of the chapter has been asked.

**NCERT star lines and case-passage sources:** the NCERT PDF is not in a repository yet, so points 9 and 10 below list only what the board papers themselves show (MI-00 D12).

**Value points:** point 3 gives each idea's value-point skeletons from the mining registry (the pattern phase's VERIFIED codes: what the schemes mark, mark by mark); point 7 prints a model question's scheme lines word for word for the most-asked ideas; the Bank holds every scheme line.

**Reserved for mocks: don't use:** 22 questions of this chapter (printed 48 times across the sets) in 2024 65/1, 2024 65/2, 2024 65/3, 2024 65/4, 2025 65/1, 2025 65/2, 2025 65/4, 2025 65/5, 2025 65/6, 2025 65/7 (every set of those series); the Bank lists each by uid.


## §8.2 Area under Simple Curves

### 1. Area of an ellipse or circle (or part of one)

1. **Weight:** asked 13 times in 4 of 4 mined years (2023, 2024, 2025, 2026), in 25 of 75 papers, 60 marks in all; VI papers only: 4.
2. **The board's words:** "using integration, find the area of" (4), "using integration, find the area bounded by" (2), "find the area of ... using integration" (1), "find the area of the region bounded by ... using integration" (1).
3. **Value points** (what the scheme marks, from the mining registry's skeletons):
    - Find the area enclosed by a circle, parabola or ellipse: correct sketch of the curve, when the scheme credits one (1/2 to 1 1/2); equation in standard form and y written as a function of x (0 to 1); area written by symmetry as a multiple of the integral ...
    - Find the area of a circle or ellipse or part (MCQ): correct option from the key (1); no working is marked
4. **Twists** (each form, simplest first, one real example):
    - numerical (13): Board 2023 · 65/5/2 · Q29 [3]: Find the area of the minor segment of the circle x^2 + y^2 = 4 cut ...
5. **Traps:** (sic) 2026 main 65/5/2 Q34: the printed upper limit is 5 where 4 is meant, while the answer 12 pi stands.
6. **Not asked in:** asked in every mined year.
7. **Model question:** Board 2026 · 65/5/1 · Q34 [5]: Sketch the curve {(x, y) : 100x^2 + 25y^2 = 2500} and find the area of the region enclosed by it, using integration.
    - Graph *[note: printed with no words beside the 1.5]*: the ellipse, centred at 0, meeting the x-axis at the ticks -5 and 5 and the y-axis at the ticks 10 and -10, interior shaded; axes marked -10, -5, 0, 5 (x) and 10, 5, -5, -10 (y) **[1.5]**
    - Required area = 4 int_0^5 (10/5) sqrt(25 - x^2) dx **[1.5]**
    - = 8 [(x/2) sqrt(25 - x^2) + (25/2) sin^-1 (x/5)]_0^5 **[1]**
    - = 50 pi **[1]**
8. **2027 watch:** high (asked in 4 of 4 years, including 2025, 2026).
11. **Twin lineup:** Board 2026 · 65/5/1 · Q34 (the model question) | Board 2026 · 65/5/2 · Q34: curve {(x, y) : 9x^2 + 16y^2 = 144} | Board 2026 · 65/5/3 · Q34: graph {(x, y) : x^2/25 + y^2/25 = 1} (a circle of radius 5 centred at ...

### 2. Area under a parabola between given lines

1. **Weight:** asked 13 times in 4 of 4 mined years (2023, 2024, 2025, 2026), in 24 of 75 papers, 37 marks in all; VI papers only: 1.
2. **The board's words:** "the area bounded by ... is" (2), "using integration, find the area of the region bounded by" (1), "if ... and ..., find" (1), "area of the region bounded by ... and ... between ... and ..." (1).
3. **Value points** (what the scheme marks, from the mining registry's skeletons):
    - Find the area under a curve between given limits (MCQ): correct option from the key (1); no working is marked
    - Find the area under a curve between given limits: correct figure of the region, when the scheme credits one (1/2 to 2); curve identified and the region between the curve, the axis and the given lines described (0 to 1/2); area written as the ...
4. **Twists** (each form, simplest first, one real example):
    - MCQ (7): Compartment 2025 · 65/S/1 · Q8 [1]: The area bounded by the parabola x^2 = y and the line y = 1 is :
    - numerical (6): Compartment 2026 · 65/7/1 · Q33A [5]: (a) Using integration, find the area bounded by the curve y = x^2 and ...
5. **Traps:** none in the schemes yet.
6. **Not asked in:** asked in every mined year.
7. **Model question:** Compartment 2026 · 65/7/1 · Q33A [5]: (a) Using integration, find the area bounded by the curve y = x^2 and the line y = 2.
    - (a) Graph *[note: printed with its mark '1 (For correct graph)']*: parabola *[note: no equation printed]* through 0 and the horizontal line at height 2, meeting at A (left) and B (right), both marked with dots; the region between them shaded; ticks -1, 0, 1 on the x-axis and 1, 2, 3 on the y-axis **[1]**
    - Required Area = 2 int_0^2 x dy = 2 int_0^2 sqrt(y) dy **[2]**
    - = 2 (y^(3/2)/(3/2))_0^2 **[1]**
    - = (4/3)(2 sqrt(2)) = 8 sqrt(2)/3 **[1]**
8. **2027 watch:** high (asked in 4 of 4 years, including 2025, 2026).
11. **Twin lineup:** Compartment 2026 · 65/7/1 · Q33A (the model question) | Compartment 2025 · 65/S/1 · Q8: parabola x^2 = y; line y = 1 | Compartment 2025 · 65/S/2 · Q8: curve x = y^2; y-axis; lines y = 3 and y = 4

### 3. Area of the region between a curve and a line

1. **Weight:** asked 8 times in 2 of 4 mined years (2023, 2025), in 12 of 75 papers, 38 marks in all; VI papers only: 1; sample papers: 2.
2. **The board's words:** "using integration, find the area" (2), "find the area of the region bounded by ... using integration" (1), "find the area of the region ... using integration" (1), "using integration, find the area of" (1).
3. **Value points** (what the scheme marks, from the mining registry's skeletons):
    - Find the area of the region between a curve and a line: correct figure of the curve and the line with the region between them shaded (1); curve and line identified and their points of intersection found (1); area written as the integral of the upper ...
    - Find an area whose upper boundary changes where two curves meet: correct graph (1); equations of the curves written and their meeting point found (0 to 1 1/2); area written as a sum of integrals split at the meeting point, each under its own curve (1 to 2); ...
4. **Twists** (each form, simplest first, one real example):
    - numerical (9): Board 2023 · 65/5/1 · Q29 [3]: Find the area of the following region using integration : {(x, y) : ...
    - application (1): all reserved for mocks
5. **Traps:** none in the schemes yet.
6. **Not asked in:** 2024, 2026.
7. **Model question:** Compartment 2025 · 65/S/1 · Q34 [5]: Using integration, find the area of the region {(x, y): 0 <= y <= x^2, 0 <= y <= x, 0 <= x <= 3}.
    - 1 mark for correct figure *[note: printed in the marks cell]*: parabola y = x^2 and line x = y meeting at the origin and above x = 1, vertical lines at x = 1 and x = 3, ticks 0, 1, 3 on the x-axis; region under y = x^2 from 0 to 1 and under y = x from 1 to 3 hatched **[1]**
    - Required Area = int_0^1 x^2 dx + int_1^3 x dx *[note: printed 1+1 in one cell; this row int_0^1 x^2 dx]* **[1]**
    - Required Area = int_0^1 x^2 dx + int_1^3 x dx *[note: printed 1+1 in one cell; this row int_1^3 x dx]* **[1]**
    - = [x^3/3]_0^1 + [x^2/2]_1^3 **[1]**
    - = 1/3 + 4 = 13/3 **[1]**
8. **2027 watch:** medium (asked in 2 of 4 years, 8 questions).
11. **Twin lineup:** Compartment 2025 · 65/S/1 · Q34 (the model question) | Board 2023 · 65/1/1 · Q35: curves x^2 = y, y = x + 2 and the x-axis | Board 2023 · 65/1/2 · Q33: region {(x, y) : x^2 + y^2 <= 1 <= x + y}

### 4. Case questions: area from a real-life layout

1. **Weight:** asked 11 times in 1 of 4 mined years (2026), in 9 of 75 papers, 17 marks in all.
2. **The board's words:** "using integration, find the area of" (3), "write the equation of" (2), "represent ... with the help of a diagram" (1), "express ... as a function of" (1).
3. **Value points** (what the scheme marks, from the mining registry's skeletons):
    - Find the area enclosed by a circle, parabola or ellipse: correct sketch of the curve, when the scheme credits one (1/2 to 1 1/2); equation in standard form and y written as a function of x (0 to 1); area written by symmetry as a multiple of the integral ...
    - Write y as a function of x from a circle or ellipse: y written in terms of x, with the positive root or both roots, for each curve (1 for one curve; 1/2 for each of two)
4. **Twists** (each form, simplest first, one real example):
    - graph (1): Board 2026 · 65/1/1 · Q38(i) [1]: (i) Represent the given equations C_1 and C_2 with the help of a ... *(figure in the paper: ask the instructor)*
    - numerical (10): Board 2026 · 65/1/1 · Q38(ii) [1]: (ii) Express y as a function of x, (y = f(x)), for both C_1 an (sic) ... *(figure in the paper: ask the instructor)*
5. **Traps:** none in the schemes yet.
6. **Not asked in:** 2023, 2024, 2025.
7. **Model question:** none usable yet (every board question on it is reserved, figure-bound or has no scheme).
8. **2027 watch:** medium (asked in 1 of 4 years, 11 questions).
10. **Case passages on it:** Board 2026 · 65/1/1 · Q38(i); Board 2026 · 65/1/1 · Q38(ii); Board 2026 · 65/1/1 · Q38A(iii); Board 2026 · 65/1/1 · Q38B(iii).

### 5. Area under a modulus curve: y = |x − a| or y = x|x|

1. **Weight:** asked 8 times in 3 of 4 mined years (2024, 2025, 2026), in 15 of 75 papers, 30 marks in all.
2. **The board's words:** "sketch the graph of ... and hence find the area bounded by ..." (1), "sketch the graph of ... and find the area of" (1), "the area of the region enclosed between ... is" (1), "in a rough sketch, mark the region bounded by ... using ..." (1).
3. **Value points** (what the scheme marks, from the mining registry's skeletons):
    - Find the area under a modulus function between given lines: correct graph of the modulus function with the region shaded (1 to 2); modulus opened on each side of its corner and the area written as a sum of integrals, or twice one by symmetry (1/2 to 2); each ...
    - Find an area where part of the region lies below the x-axis: correct graph with the region shaded (1 to 2); area split at the point where the curve meets the x-axis, the part below the axis taken with a minus sign or a modulus (1 to 2); each part integrated ...
4. **Twists** (each form, simplest first, one real example):
    - MCQ (2): Board 2026 · 65/1/1 · Q10 [1]: The area bounded by the curve y = x|x|, x-axis and the ordinates x = ...
    - numerical (6): Board 2026 · 65/4/1 · Q33 [5]: Using integration, find the area of the region enclosed by the curve ...
5. **Traps:** (sic) 2026 main 65/4/2 Q33: the printed working drops a sign in the part below the axis while its answer 16/3 stands; accepted alternative (same paper, printed box): twice the integral from 0 to 2 by symmetry.
6. **Not asked in:** 2023.
7. **Model question:** Board 2026 · 65/4/1 · Q33 [5]: Using integration, find the area of the region enclosed by the curve y = |x - 6|, the x-axis, and between x = 4 and x = 8.
    - For correct graph *[note: printed in the marks cell with the 1]*: graph of the lines y = 6 - x and y = x - 6 (labelled) with vertical lines through (4, 0) and (8, 0), region between them above the x-axis down to (6, 0) shaded **[1]**
    - Required Area = int_4^8 y dx = int_4^8 |x - 6| dx **[1]**
    - Area = -int_4^6 (x - 6) dx + int_6^8 (x - 6) dx **[1]**
    - Area = -((x - 6)^2/2)_4^6 + ((x - 6)^2/2)_6^8 = 2 + 2 = 4 or 4 sq. units **[2]**
8. **2027 watch:** high (asked in 3 of 4 years, including 2025, 2026).
11. **Twin lineup:** Board 2026 · 65/4/1 · Q33 (the model question) | Board 2026 · 65/4/2 · Q33: curve y = x|x|; x-axis; x = -2 and x = 2 | Board 2026 · 65/1/1 · Q10: y = x|x|; x-axis; ordinates x = -1 and x = 1

### 6. Area under a straight line

1. **Weight:** asked 5 times in 4 of 4 mined years (2023, 2024, 2025, 2026), in 10 of 75 papers, 8 marks in all; VI papers only: 1.
2. **The board's words:** "sketch the region bounded by ... hence, obtain its area ..." (1), "using integration, find the area of the region bounded by" (1), "the area (in sq. units) of the region bounded by ... is" (1), "the area bounded by ... is" (1).
3. **Value points** (what the scheme marks, from the mining registry's skeletons):
    - Find the area under a curve between given limits (MCQ): correct option from the key (1); no working is marked
    - Find the area under a curve between given limits: correct figure of the region, when the scheme credits one (1/2 to 2); curve identified and the region between the curve, the axis and the given lines described (0 to 1/2); area written as the ...
4. **Twists** (each form, simplest first, one real example):
    - MCQ (3): Board 2026 · 65/4/1 · Q11 [1]: The area of the region bounded by the curve y = x and x-axis, between ...
    - numerical (2): Board 2023 · 65/5/1 · Q23 [2]: Sketch the region bounded by the lines 2x + y = 8, y = 2, y = 4 and ...
5. **Traps:** none in the schemes yet.
6. **Not asked in:** asked in every mined year.
7. **Model question:** Board 2023 · 65/5/3 · Q27 [3]: Using integration, find the area of the region bounded by y = mx (m > 0), x = 1, x = 2 and the x-axis.
    - Figure: line y = mx through O, lines x = 1 and x = 2 and the x-axis; the region under y = mx between x = 1 and x = 2 shaded; 1 mark for correct figure **[1]**
    - Required area = int_1^2 (mx) dx **[1]**
    - = m [x^2/2]_1^2 **[0.5]**
    - = (3/2) m **[0.5]**
8. **2027 watch:** high (asked in 4 of 4 years, including 2025, 2026).
11. **Twin lineup:** Board 2026 · 65/4/1 · Q11: curve y = x; x-axis; between x = 0 and x = 2 | Compartment 2025 · 65/S/3 · Q9: line y = x; y-axis; lines y = 0 and y = 4 | Compartment 2024 · 65/S/1 · Q13: y = x; x-axis; x = 0; x = 2

### 7. Area with part of the region below the x-axis

1. **Weight:** asked 5 times in 3 of 4 mined years (2024, 2025, 2026), in 9 of 75 papers, 21 marks in all; VI papers only: 1.
2. **The board's words:** "using integration, find the area of the region bounded by" (2), "find the area of the region bounded by ..., using ..." (1).
3. **Value points** (what the scheme marks, from the mining registry's skeletons):
    - Find an area where part of the region lies below the x-axis: correct graph with the region shaded (1 to 2); area split at the point where the curve meets the x-axis, the ...
4. **Twists** (each form, simplest first, one real example):
    - MCQ (1): Board 2026 · 65/5/1 · Q12
    - numerical (4): Board 2026 · 65/4/3 · Q33
5. **Traps:** accepted alternative (same paper, printed box): twice the integral from 0 to 2 by symmetry.
6. **Not asked in:** 2023.
7. **Model question:** Board 2026 · 65/4/3 · Q33 [5]: Using integration, find the area of the region bounded by y = 5x + 4, y = 0, x = -1 and x = 1. (scheme lines in the Bank)
8. **2027 watch:** high (asked in 3 of 4 years, including 2025, 2026).
11. **Twin lineup:** Board 2026 · 65/4/3 · Q33 (the model question) | Board 2026 · 65/5/1 · Q12: ant crawling along the line y = 2x - 4; region bounded ...

### 8. Area of a triangle using integration

1. **Weight:** asked 5 times in 1 of 4 mined years (2023), in 5 of 75 papers, 25 marks in all.
2. **The board's words:** "using integration, find the area of the region bounded by ..." (2), "find the area of the region bounded by ... using integration" (1).
3. **Value points** (what the scheme marks, from the mining registry's skeletons):
    - Find the area of a triangle using integration: correct figure of the triangle (1); vertices found by solving the side equations, or side equations written ...
4. **Twists** (each form, simplest first, one real example):
    - numerical (5): Board 2023 · 65/1/3 · Q34
5. **Traps:** none in the schemes yet.
6. **Not asked in:** 2024, 2025, 2026.
7. **Model question:** Board 2023 · 65/1/3 · Q34 [5]: Find the area of the region bounded by the lines y = 4x + 5, x + y = 5 and 4y = x + 5, using integration. (scheme lines in the Bank)
8. **2027 watch:** low (asked 5 times, only in 2023).
11. **Twin lineup:** Board 2023 · 65/1/3 · Q34 (the model question) | Board 2023 · 65/2/2 · Q33: triangle with vertices (-1, 1), (0, 5), (3, 2)

### 9. Choose the integral that gives the area

1. **Weight:** asked 4 times in 2 of 4 mined years (2025, 2026), in 12 of 75 papers, 4 marks in all.
2. **The board's words:** "the area of the shaded region ... is given by" (1), "the area of the shaded region (figure) represented by ... ..." (1).
3. **Value points** (what the scheme marks, from the mining registry's skeletons):
    - Choose the integral that gives the area of a region (MCQ): correct option from the key (1); no working is marked
4. **Twists** (each form, simplest first, one real example):
    - MCQ (4): Board 2026 · 65/2/1 · Q10
5. **Traps:** none in the schemes yet.
6. **Not asked in:** 2023, 2024.
7. **Model question:** Board 2026 · 65/2/1 · Q10 [1]: Which of the following expressions will give the area of region bounded by the curve y = x^2 and line y = 16 ? (scheme lines in the Bank)
8. **2027 watch:** medium (asked in 2 of 4 years, 4 questions).

### 10. Find an unknown from a given area (or a line that halves it)

1. **Weight:** asked 1 time in 1 of 4 mined years (2023), in 3 of 75 papers, 5 marks in all; VI papers only: 1.
2. **The board's words:** "... using integration, find the value of" (1).
3. **Value points** (what the scheme marks, from the mining registry's skeletons):
    - Find the line that divides a region into two equal areas: figure of the region with the dividing line, with no mark of its own, and the two areas written as integrals ...
4. **Twists** (each form, simplest first, one real example):
    - numerical (1): Board 2023 · 65/3/1 · Q33
5. **Traps:** none in the schemes yet.
6. **Not asked in:** 2024, 2025, 2026.
7. **Model question:** Board 2023 · 65/3/1 · Q33 [5]: The area of the region bounded by the line y = mx (m > 0), the curve x^2 + y^2 = 4 and the x-axis in the first quadrant ... (scheme lines in the Bank)
8. **2027 watch:** low (asked 1 time, only in 2023).


## Practice sets by section
*Board twins per question type, unreserved, simplest first; NCERT exercises come when the NCERT PDF is in a repository.*

- **§8.2** MCQ: Board 2026 · 65/1/1 · Q10; numerical: Board 2023 · 65/5/1 · Q23.

## The lock list (ranked by how often the board asked it)

- Case questions: area from a real-life layout · graph · 1×

## MCQ and assertion-reason patterns

- MCQs asked: 17; assertion-reason: 0 with keys none recorded.

## Derivations and their syllabus limits

- Applications in finding the area under simple curves, especially lines, circles/parabolas/ellipses: 0 derivation questions; syllabus: in standard form only.

## Question types and their marks

| Type | Asked | By marks |
|---|---|---|
| numerical | 54 | 1 m × 4, 2 m × 8, 3 m × 4, 5 m × 38 |
| MCQ | 17 | 1 m × 17 |
| application | 1 | 5 m × 1 |
| graph | 1 | 1 m × 1 |
