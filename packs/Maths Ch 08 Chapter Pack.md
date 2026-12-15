# Maths · Chapter 8 Application of the Integrals · Chapter Pack

*Built by the Mining Instructor on 2026-12-15; every number computed by `instructor/tools/pack.py` from the Maths vault. Based on 3 mined board years (2024, 2025, 2026), 57 board papers (main and compartment sets), plus the sample papers. Question text and scheme lines are the vault's, word for word; the vault writes maths in one line (x^2, sqrt(3), vec(E), 3e7 = 3 × 10^7). Text in *[note: …]* inside a scheme line is the miner's reading note (what the scheme drew, how its marks were printed), not the board's words.*

**How to read the counts.** A question is counted once however many sets printed it; a visually-impaired paper's own questions are counted apart; deleted-syllabus questions are left out of the teaching items.

## The chapter at a glance

**Weight** (average marks per main paper; OR = marks on the two sides of an internal choice, of which she answers one):

| Year | Papers | Compulsory | OR side A | OR side B |
|---|---|---|---|---|
| 2024 | 15 | 4.2 | 1.0 | 1.0 |
| 2025 | 18 | 5.0 | 0.0 | 0.0 |
| 2026 | 15 | 4.0 | 1.2 | 1.2 |

**In all:** asked 57 times in 3 of 3 mined years (2024, 2025, 2026), in 57 of 57 papers, 174 marks in all (each question counted once). Visually-impaired papers only: 7 more.

**Most-asked question types:** numerical 38, MCQ 17, application 1, graph 1.

**Most-asked ideas:** Area between a parabola and a line (15); Case questions: area from a real-life layout (14); Area of an ellipse or circle (or part of one) (13); Area under a modulus curve: y = |x − a| or y = x|x| (8); Area under a straight line (7).

**Not asked in the mined years:** every syllabus topic of the chapter has been asked.

**NCERT star lines and case-passage sources:** the NCERT PDF is not in a repository yet, so points 9 and 10 below list only what the board papers themselves show (MI-00 D12).

**Value points:** point 3 gives each idea's value-point skeletons from the mining registry (the pattern phase's VERIFIED codes: what the schemes mark, mark by mark); point 7 prints a model question's scheme lines word for word for the most-asked ideas; the Bank holds every scheme line.

**Reserved for mocks: don't use:** 48 questions of this chapter in 2024 65/1, 2024 65/2, 2024 65/3, 2024 65/4, 2025 65/1, 2025 65/2, 2025 65/4, 2025 65/5, 2025 65/6, 2025 65/7 (every set of those series); the Bank lists each by uid.


## §8.2 Area under Simple Curves

### 1. Area between a parabola and a line

1. **Weight:** asked 15 times in 3 of 3 mined years (2024, 2025, 2026), in 29 of 57 papers, 35 marks in all; VI papers only: 2; sample papers: 1.
2. **The board's words:** "the area bounded by ... is" (2), "area of the region bounded by ... and ... between ... and ..." (1), "the area of the region bounded by ... and ... is" (1), "the area bounded by ..., ... and between the lines ... and ..." (1).
3. **Value points** (what the scheme marks, from the mining registry's skeletons):
    - Find the area under a curve between given limits (MCQ): correct option from the key (1); no working is marked
    - Find the area under a curve between given limits: correct figure of the region, when the scheme credits one (1/2 to 2); curve identified and the region between the curve, the axis and the given lines described (0 to 1/2); area written as the ...
4. **Twists** (each form, simplest first, one real example):
    - MCQ (10): Board 2026 · 65/2/1 · Q10 [1]: Which of the following expressions will give the area of region ...
    - numerical (6): SQP 2026-27 · Q34B [5]: Using Integration, find the area of the region bounded by the curve ...
5. **Traps:** Accepted (2025 main 65/5/1 Q32, printed note): the area found in the second quadrant may be considered.
6. **Not asked in:** asked in every mined year.
7. **Model question:** Compartment 2026 · 65/7/1 · Q33A [5]: (a) Using integration, find the area bounded by the curve y = x^2 and the line y = 2.
    - (a) Graph *[note: printed with its mark '1 (For correct graph)']*: parabola *[note: no equation printed]* through 0 and the horizontal line at height 2, meeting at A (left) and B (right), both marked with dots; the region between them shaded; ticks -1, 0, 1 on the x-axis and 1, 2, 3 on the y-axis **[1]**
    - Required Area = 2 int_0^2 x dy = 2 int_0^2 sqrt(y) dy **[2]**
    - = 2 (y^(3/2)/(3/2))_0^2 **[1]**
    - = (4/3)(2 sqrt(2)) = 8 sqrt(2)/3 **[1]**
8. **2027 watch:** high (asked in 3 of 3 years, including 2025, 2026).
9. **Star lines:** NCERT not held yet.
11. **Twin lineup:** Compartment 2026 · 65/7/1 · Q33A (the model question) | Board 2026 · 65/2/1 · Q10: curve y = x^2; line y = 16 | Compartment 2025 · 65/S/1 · Q34: region {(x, y): 0 <= y <= x^2, 0 <= y <= x, 0 <= x <= 3}

### 2. Area of an ellipse or circle (or part of one)

1. **Weight:** asked 13 times in 3 of 3 mined years (2024, 2025, 2026), in 27 of 57 papers, 58 marks in all; VI papers only: 2; sample papers: 1.
2. **The board's words:** "using integration, find the area of" (4), "using integration, find the area bounded by" (2), "find the area of the region bounded by ... using integration" (1), "using integration, find the area of the region bounded by" (1).
3. **Value points** (what the scheme marks, from the mining registry's skeletons):
    - Find the area enclosed by a circle, parabola or ellipse: correct sketch of the curve, when the scheme credits one (1/2 to 1 1/2); equation in standard form and y written as a function of x (0 to 1); area written by symmetry as a multiple of the integral ...
    - Choose the integral that gives the area of a region (MCQ): correct option from the key (1); no working is marked
4. **Twists** (each form, simplest first, one real example):
    - MCQ (1): Board 2026 · 65/3/1 · Q12 [1]: The area of the shaded region of the circle given below is equal to ... *(figure in the paper: ask the instructor)*
    - numerical (13): SQP 2026-27 · Q34A [5]: Using Integration, find the area of the region {(x, y): 0 <= y <= ...
5. **Traps:** (sic) 2026 main 65/5/2 Q34: the printed upper limit is 5 where 4 is meant, while the answer 12 pi stands.
6. **Not asked in:** asked in every mined year.
7. **Model question:** Board 2026 · 65/5/1 · Q34 [5]: Sketch the curve {(x, y) : 100x^2 + 25y^2 = 2500} and find the area of the region enclosed by it, using integration.
    - Graph *[note: printed with no words beside the 1.5]*: the ellipse, centred at 0, meeting the x-axis at the ticks -5 and 5 and the y-axis at the ticks 10 and -10, interior shaded; axes marked -10, -5, 0, 5 (x) and 10, 5, -5, -10 (y) **[1.5]**
    - Required area = 4 int_0^5 (10/5) sqrt(25 - x^2) dx **[1.5]**
    - = 8 [(x/2) sqrt(25 - x^2) + (25/2) sin^-1 (x/5)]_0^5 **[1]**
    - = 50 pi **[1]**
8. **2027 watch:** high (asked in 3 of 3 years, including 2025, 2026).
9. **Star lines:** NCERT not held yet.
11. **Twin lineup:** Board 2026 · 65/5/1 · Q34 (the model question) | Board 2026 · 65/5/2 · Q34: curve {(x, y) : 9x^2 + 16y^2 = 144} | Board 2026 · 65/5/3 · Q34: graph {(x, y) : x^2/25 + y^2/25 = 1} (a circle of radius 5 centred at ...

### 3. Case questions: area from a real-life layout

1. **Weight:** asked 14 times in 3 of 3 mined years (2024, 2025, 2026), in 18 of 57 papers, 28 marks in all; VI papers only: 1.
2. **The board's words:** "using integration, find the area of" (3), "write the equation of" (2), "if ... and ..., find" (1), "find the area of the region enclosed by ..., using ..." (1).
3. **Value points** (what the scheme marks, from the mining registry's skeletons):
    - Find the area under a curve between given limits: correct figure of the region, when the scheme credits one (1/2 to 2); curve identified and the region between the curve, the axis and the given lines described (0 to 1/2); area written as the ...
    - Find the area enclosed by a circle, parabola or ellipse: correct sketch of the curve, when the scheme credits one (1/2 to 1 1/2); equation in standard form and y written as a function of x (0 to 1); area written by symmetry as a multiple of the integral ...
4. **Twists** (each form, simplest first, one real example):
    - numerical (11): Board 2026 · 65/1/1 · Q38(ii) [1]: (ii) Express y as a function of x, (y = f(x)), for both C_1 an (sic) ... *(figure in the paper: ask the instructor)*
    - graph (1): Board 2026 · 65/1/1 · Q38(i) [1]: (i) Represent the given equations C_1 and C_2 with the help of a ... *(figure in the paper: ask the instructor)*
    - MCQ (1): Board 2026 · 65/5/1 · Q12 [1]: An ant is observed crawling on a sheet of paper along a straight line ...
    - application (1): all reserved for mocks
5. **Traps:** Accepted (2025 main 65/5/1 Q32, printed note): the area found in the second quadrant may be considered · (sic) 2026 main 65/5/2 Q34: the printed upper limit is 5 where 4 is meant, while the answer 12 pi stands.
6. **Not asked in:** asked in every mined year.
7. **Model question:** Board 2026 · 65/5/1 · Q12 [1]: An ant is observed crawling on a sheet of paper along a straight line given by equation y = 2x - 4. Area of the surface covered by the ant bounded by y-axis, x-axis and x = 1 is : — A) 1 sq. unit | B) 3 sq. units | C) 2 sq. units | D) 4 sq. units
    - (B) **[1]**
8. **2027 watch:** high (asked in 3 of 3 years, including 2025, 2026).
9. **Star lines:** NCERT not held yet. 10. **Case passages on it:** Board 2026 · 65/1/1 · Q38(i); Board 2026 · 65/1/1 · Q38(ii); Board 2026 · 65/1/1 · Q38A(iii); Board 2026 · 65/1/1 · Q38B(iii).

### 4. Area under a straight line

1. **Weight:** asked 7 times in 3 of 3 mined years (2024, 2025, 2026), in 12 of 57 papers, 23 marks in all; VI papers only: 2.
2. **The board's words:** "using integration, find the area of the region bounded by" (2), "find the area of the region bounded by ..., using ..." (1), "the area (in sq. units) of the region bounded by ... is" (1), "use integration to find the area of the region enclosed by ..." (1).
3. **Value points** (what the scheme marks, from the mining registry's skeletons):
    - Find an area where part of the region lies below the x-axis: correct graph with the region shaded (1 to 2); area split at the point where the curve meets the x-axis, the part below the axis taken with a minus sign or a modulus (1 to 2); each part integrated ...
    - Find the area under a curve between given limits (MCQ): correct option from the key (1); no working is marked
4. **Twists** (each form, simplest first, one real example):
    - MCQ (3): Board 2026 · 65/4/1 · Q11 [1]: The area of the region bounded by the curve y = x and x-axis, between ...
    - numerical (4): Board 2026 · 65/4/3 · Q33 [5]: Using integration, find the area of the region bounded by y = 5x + 4, ...
5. **Traps:** (sic) 2026 main 65/4/2 Q33: the printed working drops a sign in the part below the axis while its answer 16/3 stands; accepted alternative (same paper, printed box): twice the integral from 0 to 2 by symmetry; (sic) ....
6. **Not asked in:** asked in every mined year.
7. **Model question:** Board 2026 · 65/4/3 · Q33 [5]: Using integration, find the area of the region bounded by y = 5x + 4, y = 0, x = -1 and x = 1.
    - For correct graph *[note: printed in the marks cell with the 1]*: graph of the line *[note: no equation printed on it]* and two vertical lines *[note: no equation printed on them]*, the right one meeting the x-axis at the dot labelled (1, 0); dots on the x-axis where the left vertical line meets it and where the line meets it (labelled A); axes marked -2, 0, 2 (x) and 5, 10 (y); the region between the line and the x-axis shaded, a small part below the x-axis left of A and the rest above it from A to (1, 0) **[1]**
    - Required Area = |int_(-1)^(-4/5) y dx| + int_(-4/5)^1 y dx **[1]**
    - Area = -int_(-1)^(-4/5) (5x + 4) dx + int_(-4/5)^1 (5x + 4) dx **[1]**
    - Area = -((5x + 4)^2/10)_(-1)^(-4/5) + ((5x + 4)^2/10)_(-4/5)^1 = 1/10 + 81/10 = 41/5 or 41/5 sq. units **[2]**
8. **2027 watch:** high (asked in 3 of 3 years, including 2025, 2026).
9. **Star lines:** NCERT not held yet.
11. **Twin lineup:** Board 2026 · 65/4/3 · Q33 (the model question) | Board 2026 · 65/4/1 · Q11: curve y = x; x-axis; between x = 0 and x = 2 | Compartment 2025 · 65/S/3 · Q9: line y = x; y-axis; lines y = 0 and y = 4

### 5. Area under a modulus curve: y = |x − a| or y = x|x|

1. **Weight:** asked 8 times in 3 of 3 mined years (2024, 2025, 2026), in 15 of 57 papers, 30 marks in all.
2. **The board's words:** "sketch the graph of ... and hence find the area bounded by ..." (1), "sketch the graph of ... and find the area of" (1), "the area of the region enclosed between ... is" (1), "in a rough sketch, mark the region bounded by ... using ..." (1).
3. **Value points** (what the scheme marks, from the mining registry's skeletons):
    - Find the area under a modulus function between given lines: correct graph of the modulus function with the region shaded (1 to 2); modulus opened on each side of its corner and the area written as a sum of integrals, or twice one by symmetry (1/2 to 2); each ...
    - Find an area where part of the region lies below the x-axis: correct graph with the region shaded (1 to 2); area split at the point where the curve meets the x-axis, the part below the axis taken with a minus sign or a modulus (1 to 2); each part integrated ...
4. **Twists** (each form, simplest first, one real example):
    - MCQ (2): Board 2026 · 65/1/1 · Q10 [1]: The area bounded by the curve y = x|x|, x-axis and the ordinates x = ...
    - numerical (6): Board 2026 · 65/4/1 · Q33 [5]: Using integration, find the area of the region enclosed by the curve ...
5. **Traps:** (sic) 2026 main 65/4/2 Q33: the printed working drops a sign in the part below the axis while its answer 16/3 stands; accepted alternative (same paper, printed box): twice the integral from 0 to 2 by symmetry; (sic) ....
6. **Not asked in:** asked in every mined year.
7. **Model question:** Board 2026 · 65/4/1 · Q33 [5]: Using integration, find the area of the region enclosed by the curve y = |x - 6|, the x-axis, and between x = 4 and x = 8.
    - For correct graph *[note: printed in the marks cell with the 1]*: graph of the lines y = 6 - x and y = x - 6 (labelled) with vertical lines through (4, 0) and (8, 0), region between them above the x-axis down to (6, 0) shaded **[1]**
    - Required Area = int_4^8 y dx = int_4^8 |x - 6| dx **[1]**
    - Area = -int_4^6 (x - 6) dx + int_6^8 (x - 6) dx **[1]**
    - Area = -((x - 6)^2/2)_4^6 + ((x - 6)^2/2)_6^8 = 2 + 2 = 4 or 4 sq. units **[2]**
8. **2027 watch:** high (asked in 3 of 3 years, including 2025, 2026).
9. **Star lines:** NCERT not held yet.
11. **Twin lineup:** Board 2026 · 65/4/1 · Q33 (the model question) | Board 2026 · 65/4/2 · Q33: curve y = x|x|; x-axis; x = -2 and x = 2 | Board 2026 · 65/1/1 · Q10: y = x|x|; x-axis; ordinates x = -1 and x = 1


## Practice sets by section
*Board twins per question type, unreserved, simplest first; NCERT exercises come when the NCERT PDF is in a repository.*

- **§8.2** MCQ: Board 2026 · 65/2/1 · Q10; numerical: Compartment 2026 · 65/7/1 · Q33A.

## The lock list (ranked by how often the board asked it)

- Case questions: area from a real-life layout · graph · 1×

## MCQ and assertion-reason patterns

- MCQs asked: 17; assertion-reason: 0 with keys none recorded.

## Derivations and their syllabus limits

- Applications in finding the area under simple curves, especially lines, circles/parabolas/ellipses: 0 derivation questions; syllabus: in standard form only.

## Question types and their marks

| Type | Asked | By marks |
|---|---|---|
| numerical | 38 | 1 m × 4, 2 m × 7, 3 m × 1, 5 m × 26 |
| MCQ | 17 | 1 m × 17 |
| application | 1 | 5 m × 1 |
| graph | 1 | 1 m × 1 |
