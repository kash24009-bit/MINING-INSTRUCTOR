# Maths · Chapter 8 Application of the Integrals · Chapter Bank

*Every usable board question of the chapter, grouped by idea, with its scheme lines word for word (2026-12-22; based on 4 mined years, 2023, 2024, 2025, 2026). Reserved questions are listed by uid only. Text in *[note: …]* inside a scheme line is the miner's reading note (what the scheme drew, how its marks were printed), not the board's words.*


## 1. Area of an ellipse or circle (or part of one) (§8.2)

- **Board 2026 · 65/5/1 · Q34 [5]: Sketch the curve {(x, y) : 100x^2 + 25y^2 = 2500} and find the area of the region enclosed by it, using integration.**
    - Graph *[note: printed with no words beside the 1.5]*: the ellipse, centred at 0, meeting the x-axis at the ticks -5 and 5 and the y-axis at the ticks 10 and -10, interior shaded; axes marked -10, -5, 0, 5 (x) and 10, 5, -5, -10 (y) **[1.5]**
    - Required area = 4 int_0^5 (10/5) sqrt(25 - x^2) dx **[1.5]**
    - = 8 [(x/2) sqrt(25 - x^2) + (25/2) sin^-1 (x/5)]_0^5 **[1]**
    - = 50 pi **[1]**
- **Board 2026 · 65/5/2 · Q34 [5]: Sketch the curve described by {(x, y) : 9x^2 + 16y^2 = 144} and find the area of the region enclosed by it, using integration.**
    - Graph *[note: printed with no words beside the 1.5]*: the ellipse, centred at 0, meeting the x-axis at the ticks -4 and 4 and the y-axis at the ticks 3 and -3, interior shaded; axes marked -5, -4, -3, -2, -1, 0, 1, 2, 3, 4, 5 (x) and 4 (cut off at the top), 3, 2, 1, -1, -2, -3 (y) **[1.5]**
    - Required area = 4 int_0^5 (3/4) sqrt(16 - x^2) dx (sic; upper limit 4: 4 int_0^4 (3/4) sqrt(16 - x^2) dx = 12 pi; sqrt(16 - x^2) is not real on (4, 5]) **[1.5]**
    - = 3[(x/2) sqrt(16 - x^2) + (16/2) sin^-1 (x/4)]_0^4 **[1]**
    - = 12 pi **[1]**
- **Board 2026 · 65/5/3 · Q34 [5]: Sketch the graph defined by {(x, y) : x^2/25 + y^2/25 = 1}. Find the area of the region of minor segment cut off by the line x = 5/2, using integration.**
    - Graph *[note: printed with no words beside the 1.5]*: the circle, centred at 0, meeting the x-axis at the ticks -5 and 5 and the y-axis at the ticks 5 and -5; a vertical line through the tick labelled 5/2 below the x-axis, with points marked where it meets the circle and the x-axis; the minor segment to the right of the line shaded; axes marked -6, -5, -4, -3, -2, -1, 0, 1, 2, 3, 4, 5, 6 (x) and 5, 4, 3, 2, 1, -1, -2, -3, -4, -5 (y) **[1.5]**
    - Required area = 2 int_(5/2)^5 sqrt(25 - x^2) dx **[1.5]**
    - = 2[(x/2) sqrt(25 - x^2) + (25/2) sin^-1 (x/5)]_(5/2)^5 **[1]**
    - = 25(pi/3 - sqrt(3)/4) **[1]**
- **Compartment 2026 · 65/7/1 · Q33B [5]: (b) Using integration, find the area bounded by the curve 9x^2 + 16y^2 = 144 and the lines x = 2, x = -2.** (also in 2 other sets)
    - (b) Graph *[note: printed with its mark '1 (For correct graph)']*: ellipse centred at 0 through the ticks -4 and 4 on the x-axis and 3 and -3 on the y-axis, with vertical lines through the x-ticks -2 and 2; the part of the ellipse between the lines shaded; ticks -4, -2, 0, 2, 4 on the x-axis and 3, 2, -2, -3 on the y-axis **[1]**
    - Required Area = 4 int_0^2 y dx = 4 x (3/4) int_0^2 sqrt(4^2 - x^2) dx **[2]**
    - = 3 x ((x sqrt(4^2 - x^2))/2 + 8 sin^-1 (x/4))_0^2 **[1]**
    - = 3 (2 sqrt(3) + (8 x pi)/6) = (6 sqrt(3) + 4 pi) **[1]**
- **Compartment 2026 · 65/B/7 · Q34 (VI paper) [5]: Using integration, find the area of the region bounded by the ellipse x^2/4 + y^2/3 = 1 and the lines x = -sqrt(2) and x = sqrt(2).**
    - *[note: figure printed above this line with no mark of its own: ellipse centred at the origin cut by the vertical lines labelled x = -sqrt(2) and x = sqrt(2), the part of the ellipse between the lines shaded; its raster tick labels are blurred, -3, -1, 1, 3 on the x-axis and 2, -2 on the y-axis legible]* x^2/4 + y^2/3 = 1 => y = (sqrt(3)/2) sqrt(4 - x^2) = (sqrt(3)/2) sqrt(2^2 - x^2) **[1]**
    - Required Area = 4 int_0^sqrt(2) ((sqrt(3)/2) sqrt(2^2 - x^2)) dx **[1.5]**
    - = 2 sqrt(3) int_0^sqrt(2) sqrt(2^2 - x^2) dx = 2 sqrt(3) [(x/2) sqrt(2^2 - x^2) + (2^2/2) sin^-1 (x/2)]_0^sqrt(2) **[1]**
    - = 2 sqrt(3) [(sqrt(2)/2) sqrt(2^2 - (sqrt(2))^2) + 2 sin^-1 (sqrt(2)/2) - 0] **[1]**
    - = 2 sqrt(3) [1 + 2 sin^-1 (1/sqrt(2))] = sqrt(3)(2 + pi) **[0.5]**
- 2025-6541-Q24: reserved for mocks: don't use
- 2025-6563-Q33: reserved for mocks: don't use
- **Compartment 2025 · 65/B/S · Q12 (VI paper) [1]: The area enclosed by the curve y = sqrt(4 - x^2) and the coordinate axes in the first quadrant is : — A) 2pi sq. units | B) pi sq. units | C) pi/2 sq. units | D) 4pi sq. units**
    - (B) **[1]**
- **Compartment 2025 · 65/B/S · Q34 (VI paper) [5]: Using integration, find the area of the region bounded between the lines x = -2, x = 2 and the circle x^2 + y^2 = 16.**
    - Required Area = 4 int_0^2 sqrt(16 - x^2) dx [figure printed beside, with no mark of its own: circle x^2 + y^2 = 16 crossing the x-axis at -4 and 4, vertical lines x = -2 and x = 2, the part of the disc between them hatched, ticks -4, -2, 0, 2, 4] **[2]**
    - = 4[(x/2) sqrt(4^2 - x^2) + (4^2/2) sin^-1 (x/4)]_0^2 **[2]**
    - = 4[(sqrt(12) - 0) + 8(sin^-1 (1/2) - sin^-1 0)] = 4(2sqrt(3) + 8 x pi/6) = (8sqrt(3) + 16pi/3) **[1]**
- 2024-6511-Q34: reserved for mocks: don't use
- 2024-6531-Q34: reserved for mocks: don't use
- 2024-6533-Q35: reserved for mocks: don't use
- 2024-6541-Q32B: reserved for mocks: don't use
- **Board 2024 · 65/5/1 · Q33 [5]: Find the area of the region bounded by the curve 4x^2 + y^2 = 36 using integration.** (also in 2 other sets)
    - The given equation can be written as: x^2/9 + y^2/36 = 1, which is an ellipse. Correct Graph *[note: printed beside the graph]*: the ellipse on axes X, X', Y, Y' with origin O (ticks -7 to 7 on both axes), crossing the x-axis at -3 and 3 and the y-axis at 6 and -6, the part in the first quadrant hatched *[note: the first sentence is printed with no mark of its own]* **[1]**
    - Area of the region bounded by the curve = 4 x (6/3) int_0^3 sqrt(9 - x^2) dx **[1.5]**
    - = 8[(x/2) sqrt(9 - x^2) + (9/2) sin^-1 (x/3)]_0^3 **[1.5]**
    - = 18 pi **[1]**
- **Compartment 2024 · 65/S/1 · Q33A [5]: (a) Using integration, find the area of the region bounded by the curve y = sqrt(4 - x^2), the lines x = -sqrt(2) and x = sqrt(3) and the x-axis.** (also in 2 other sets)
    - Correct Graph *[note: printed beside the graph]*: the semicircle y = sqrt(4 - x^2) on axes X'X and YY' (x ticks -3 to 3 by 0.5, y ticks -0.5 to 3 by 0.5), vertical lines labelled x = -sqrt(2) and x = sqrt(3), the region under the arc between them hatched **[1]**
    - Area of the region bounded by the curve = int_(-sqrt(2))^(sqrt(3)) sqrt(4 - x^2) dx **[1.5]**
    - = [(x/2) sqrt(4 - x^2) + 2 sin^-1 (x/2)]_(-sqrt(2))^(sqrt(3)) **[1.5]**
    - = sqrt(3)/2 + 2 . pi/3 + 1 + 2 . pi/4 = sqrt(3)/2 + 1 + 7pi/6 **[1]**
- **Board 2023 · 65/5/2 · Q29 [3]: Find the area of the minor segment of the circle x^2 + y^2 = 4 cut off by the line x = 1, using integration.**
    - Figure: circle x^2 + y^2 = 4 and line x = 1, B = (0, 2), A = (2, 0), the minor segment between x = 1 and the circle shaded; 1 for correct figure **[1]**
    - Required area = 2 int_1^2 sqrt(4 - x^2) dx **[0.5]**
    - = 2 [(x/2) sqrt(4 - x^2) + (4/2) sin^-1 (x/2)]_1^2 **[0.5]**
    - = 2 [{0 + 2(pi/2)} - {(1/2) sqrt(3) + 2 . pi/6}] **[0.5]**
    - = 2(pi - sqrt(3)/2 - pi/3) = (4pi/3 - sqrt(3)) *[note: the first form printed with no mark of its own]* **[0.5]**
- **Compartment 2023 · 65/B/C · Q33 (VI paper) [5]: Using integration, find the area enclosed by the curve x^2/9 + y^2/4 = 1.**
    - Required area = 4 . (2/3) int_0^3 sqrt(9 - x^2) dx *[note: a graph is printed beside, with no mark of its own: the ellipse x^2/9 + y^2/4 = 1 on a grid, through (-3, 0), (3, 0), (0, 2), (0, -2)]* **[2]**
    - = (8/3)[x sqrt(9 - x^2)/2 + (9/2) sin^-1 (x/3)]_0^3 **[1.5]**
    - = (8/3)[0 + 9 pi/4] = 6 pi **[1.5]**

## 2. Area under a parabola between given lines (§8.2)

- **Compartment 2026 · 65/7/1 · Q33A [5]: (a) Using integration, find the area bounded by the curve y = x^2 and the line y = 2.** (also in 2 other sets)
    - (a) Graph *[note: printed with its mark '1 (For correct graph)']*: parabola *[note: no equation printed]* through 0 and the horizontal line at height 2, meeting at A (left) and B (right), both marked with dots; the region between them shaded; ticks -1, 0, 1 on the x-axis and 1, 2, 3 on the y-axis **[1]**
    - Required Area = 2 int_0^2 x dy = 2 int_0^2 sqrt(y) dy **[2]**
    - = 2 (y^(3/2)/(3/2))_0^2 **[1]**
    - = (4/3)(2 sqrt(2)) = 8 sqrt(2)/3 **[1]**
- 2025-6541-Q17: reserved for mocks: don't use
- 2025-6551-Q32: reserved for mocks: don't use
- 2025-6552-Q32: reserved for mocks: don't use
- 2025-6561-Q17: reserved for mocks: don't use
- **Compartment 2025 · 65/S/1 · Q8 [1]: The area bounded by the parabola x^2 = y and the line y = 1 is : — A) 2/3 sq unit | B) 1/3 sq unit | C) 4/3 sq units | D) 2 sq units**
    - (C) **[1]**
- **Compartment 2025 · 65/S/2 · Q8 [1]: The area bounded by the curve x = y^2, y-axis and the lines y = 3 and y = 4 is : — A) 74/3 sq units | B) 37/3 sq units | C) 74 sq units | D) 37 sq units**
    - (B) **[1]**
- 2024-6521-Q35: reserved for mocks: don't use
- **Board 2024 · 65/5/1 · Q13 [1]: Area of the region bounded by curve y^2 = 4x and the X-axis between x = 0 and x = 1 is : — A) 2/3 | B) 8/3 | C) 3 | D) 4/3**
    - (D) **[1]**
- **Board 2024 · 65/5/2 · Q13 [1]: The area of the region bounded by the curve y^2 = 4x and x = 1 is : — A) 4/3 | B) 8/3 | C) 64/3 | D) 32/3**
    - (B) **[1]**
- **Board 2024 · 65/5/3 · Q13 [1]: The area bounded by the curve y = sqrt(x), Y-axis and between the lines y = 0 and y = 3 is : — A) 2 sqrt(3) | B) 27 | C) 9 | D) 3**
    - (C) **[1]**
- **Board 2024 · 65/B · Q34 (VI paper) [5]: Using integration, find the area of the region bounded by the curve y = x^2, x = -1, x = 1 and the x-axis.**
    - y = x^2, x = 1, x = 0 and x = -1 [figure printed: the parabola y = x^2 with the lines x = -1 and x = 1, the regions between the curve and the x-axis from x = -1 to 0 and from 0 to 1 shaded] *[note: the first line and the figure are printed with no mark of their own]*; Required area = 2 int_0^1 x^2 dx **[2]**
    - = 2[x^3/3]_0^1 **[2]**
    - = 2(1/3) = 2/3 **[1]**
- **Compartment 2024 · 65/S/1 · Q33B [5]: (b) Using integration, evaluate the area of the region bounded by the curve y = x^2, the lines y = 1 and y = 3 and the y-axis.** (also in 2 other sets)
    - Correct Graph *[note: printed beside the graph]*: the parabola y = x^2 with the horizontal lines y = 1 and y = 3 on axes X'X and the y-axis *[note: its upper end labelled Y' as printed; x ticks -6 to 5, y ticks 1 to 5]*, the region between y = 1 and y = 3 from the y-axis to the right branch of the parabola hatched (first quadrant only) **[1]**
    - Area of the region bounded by the curve = int_1^3 sqrt(y) dy **[2]**
    - = [2y^(3/2)/3]_1^3 = (2/3)(3 sqrt(3) - 1) **[2]**
- **Board 2023 · 65/4/1 · Q33 [5]: Using integration, find the area of the region bounded by the parabola y^2 = 4ax and its latus rectum.** (also in 1 other set)
    - Figure *[note: printed: parabola y^2 = 4ax with vertex O, axes X and Y, the vertical line x = a marked "Latus Rectum", the region between the parabola and x = a shaded; one mark beside the figure]* **[1]**
    - Required area = 2 int_0^a 2 sqrt(ax) dx **[1.5]**
    - = 4 sqrt(a) int_0^a sqrt(x) dx **[0.5]**
    - = 4 sqrt(a) | 2x^(3/2)/3 |_0^a **[1]**
    - = (8/3) a sqrt(a) sqrt(a) = (8/3) a^2 *[note: the first line is printed with no mark of its own]* **[1]**

## 3. Area of the region between a curve and a line (§8.2)

- **SQP 2026-27 · Q34A [5]: Using Integration, find the area of the region {(x, y): 0 <= y <= sqrt(4 - x^2), x >= 2 - y}.**
    - 1 mark for correct figure: semicircle y = sqrt(4 - x^2) and line x + y = 2, region between them shaded from (0,2) to (2,0) **[1]**
    - y = sqrt(4 - x^2) is a semi-circle with radius 2 units and centre (0,0); x = 2 - y, which is x + y = 2, is a line with intercepts 2 on each axis; curves meet at (0,2) and (2,0) **[1]**
    - Area = int_0^2 (sqrt(4 - x^2) - (2 - x)) dx **[1]**
    - = [(x/2) sqrt(4 - x^2) + 2 sin^-1(x/2) - 2x + x^2/2]_0^2 **[1]**
    - = pi - 4 + 2 = (pi - 2) sq. units **[1]**
- **SQP 2026-27 · Q34B [5]: Using Integration, find the area of the region bounded by the curve y^2 = 2x and the line x - 2y = 0.**
    - 1 mark for correct figure: parabola y^2 = 2x and line x = 2y, region between them shaded from (0,0) to (8, 4) **[1]**
    - y^2 = 2x represents a parabola, whose points of intersection with the given line x = 2y are (0, 0), (8, 4) **[1]**
    - Area = int_0^8 (sqrt(2x) - x/2) dx **[1]**
    - = [sqrt(2)(2/3) x^(3/2) - x^2/4]_0^8 **[1]**
    - = 64/3 - 16 = 16/3 sq. units **[1]**
- 2025-6571-Q33: reserved for mocks: don't use
- **Compartment 2025 · 65/S/1 · Q34 [5]: Using integration, find the area of the region {(x, y): 0 <= y <= x^2, 0 <= y <= x, 0 <= x <= 3}.** (also in 2 other sets)
    - 1 mark for correct figure *[note: printed in the marks cell]*: parabola y = x^2 and line x = y meeting at the origin and above x = 1, vertical lines at x = 1 and x = 3, ticks 0, 1, 3 on the x-axis; region under y = x^2 from 0 to 1 and under y = x from 1 to 3 hatched **[1]**
    - Required Area = int_0^1 x^2 dx + int_1^3 x dx *[note: printed 1+1 in one cell; this row int_0^1 x^2 dx]* **[1]**
    - Required Area = int_0^1 x^2 dx + int_1^3 x dx *[note: printed 1+1 in one cell; this row int_1^3 x dx]* **[1]**
    - = [x^3/3]_0^1 + [x^2/2]_1^3 **[1]**
    - = 1/3 + 4 = 13/3 **[1]**
- **Board 2023 · 65/1/1 · Q35 [5]: Find the area of the region bounded by the curves x^2 = y, y = x + 2 and x-axis, using integration.**
    - Correct Graph: parabola x^2 = y and line y = x + 2 on axes x (ticks -2, -1, 0, 1, 2) and y (ticks 1, 2, 3, 4), meeting at x = -1 and x = 2; the region above the x-axis from x = -2 to x = 0, under the line up to x = -1 and under the parabola from x = -1 to 0, shaded, with a vertical segment at x = -1 **[1.5]**
    - x coordinates of point of intersection are -1, 2 **[0.5]**
    - Required area = int_(-2)^(-1) (x + 2) dx + int_(-1)^0 x^2 dx **[1.5]**
    - = [(x + 2)^2/2]_(-2)^(-1) + [x^3/3]_(-1)^0 **[1]**
    - = 1/2 + 1/3 = 5/6 **[0.5]**
- **Board 2023 · 65/1/2 · Q33 [5]: Find the area of the region {(x, y) : x^2 + y^2 <= 1 <= x + y}, using integration.**
    - Correct figure: circle with centre O and radius 1 and the line through (0, 1) and (1, 0) *[note: no equations printed on the figure]*, meeting at (0, 1) and (1, 0); axes with ticks at -0.5 and 0.5 on both axes; the segment between the chord and the arc in the first quadrant shaded **[1.5]**
    - x coordinates of point of intersection are 1, 0 **[0.5]**
    - Required area = int_0^1 sqrt(1 - x^2) dx - int_0^1 (1 - x) dx **[1.5]**
    - = [(x/2) sqrt(1 - x^2) + (1/2) sin^-1 x] |_0^1 + [(1 - x)^2/2] |_0^1 **[1]**
    - = pi/4 - 1/2 **[0.5]**
- **Board 2023 · 65/2/1 · Q34 [5]: Using integration, find the area of region bounded by line y = sqrt(3) x, the curve y = sqrt(4 - x^2) and y-axis in first quadrant.**
    - Correct Figure (printed: the arc y = sqrt(4 - x^2) for x from -2 to 2, the line y = sqrt(3) x, points O, A(1, sqrt(3)), B on the y-axis and C on the x-axis below A) **[1]**
    - Shaded region *[note: printed: region OAB between the y-axis, the line y = sqrt(3) x and the arc]* **[0.5]**
    - Point of intersection at x = 1 **[0.5]**
    - ar(OAB) = int_0^1 sqrt(4 - x^2) dx - int_0^1 sqrt(3) x dx **[1.5]**
    - = ((x sqrt(4 - x^2))/2 + 2 sin^-1(x/2))]_0^1 - (sqrt(3)/2) x^2]_0^1 **[1]**
    - = sqrt(3)/2 + 2 x pi/6 - sqrt(3)/2 = pi/3 **[0.5]**
- **Board 2023 · 65/2/3 · Q35 [5]: Find the area of the smaller region bounded by the curves x^2/25 + y^2/16 = 1 and x/5 + y/4 = 1, using integration.**
    - Correct Figure *[note: printed: the ellipse x^2/25 + y^2/16 = 1 and the line x/5 + y/4 = 1 through (0, 4) and (5, 0), the region between the line and the arc in the first quadrant shaded; axes ticked every 1, x from -7 to 7 and y from -4 to 5]* **[1.5]**
    - Required Area = (4/5) int_0^5 sqrt(25 - x^2) dx - (4/5) int_0^5 (5 - x) dx **[1.5]**
    - = (4/5)((x/2) sqrt(25 - x^2) + (25/2) sin^-1(x/5))]_0^5 + (2/5)(5 - x)^2]_0^5 *[note: printed 1 + ½ in one cell; this row 1]* **[1]**
    - = (4/5)((x/2) sqrt(25 - x^2) + (25/2) sin^-1(x/5))]_0^5 + (2/5)(5 - x)^2]_0^5 *[note: printed 1 + ½ in one cell; this row ½]* **[0.5]**
    - = (4/5)(25pi/4) - 10 = 5pi - 10 **[0.5]**
- **Board 2023 · 65/4/2 · Q32 [5]: Using integration, find the area of the region bounded by the circle x^2 + y^2 = 16, line y = x and y-axis, but lying in the 1st quadrant.**
    - Figure (printed: circle x^2 + y^2 = 16 and line x = y, points (0, 4), (0, 2 sqrt(2)), (2 sqrt(2), 2 sqrt(2)), (0, 0), (4, 0), 2 sqrt(2) marked on the x-axis, the region between the y-axis, the line and the circle in the first quadrant shaded) **[1]**
    - Required area = int_0^(2 sqrt(2)) y dy + int_(2 sqrt(2))^4 sqrt(16 - y^2) dy **[1]**
    - = |y^2/2|_0^(2 sqrt(2)) + |(y/2) sqrt(16 - y^2) + (16/2) sin^-1 (y/4)|_(2 sqrt(2))^4 **[1.5]**
    - = 4 + {8 sin^-1 (1) - sqrt(2) . sqrt(8) - 8 sin^-1 (1/sqrt(2))} **[0.5]**
    - = 4 + 8(pi/2) - 4 - 8(pi/4) = 8(pi/4) or 2pi *[note: the first line is printed with no mark of its own]* **[1]**
- **Board 2023 · 65/5/1 · Q29 [3]: Find the area of the following region using integration : {(x, y) : y^2 <= 2x and y >= x - 4}**
    - Figure: parabola y^2 = 2x and line y = x - 4 meeting at A(2, -2) and (8, 4), C = (4, 0), O = (0, 0), region between them shaded; 1 mark for correct figure **[1]**
    - Solving y^2 = 2x and y = x - 4, we get y = 4 or -2 **[0.5]**
    - Required area = int_(-2)^4 [(y + 4) - y^2/2] dy **[1]**
    - = |y^2/2 + 4y - (1/6) y^3|_(-2)^4 = 18 **[0.5]**
- **Board 2023 · 65/B · Q34 (VI paper) [5]: Find the area of the region bounded by the curve y = sqrt(x), the line x = 2y + 3 and the x-axis, using integration.**
    - Given curves are y = sqrt(x) and x = 2y + 3; Point of intersection is (9, 3). *[note: the first equation of this line is printed with no mark of its own; a graph is printed beside: the region between y = sqrt(x), the line x = 2y + 3 and the x-axis shaded, the point (9, 3) marked]* **[1]**
    - Required Area = int_0^9 sqrt(x) dx - int_3^9 ((x - 3)/2) dx **[2]**
    - = (2/3)[x^(3/2)]_0^9 - (1/4)[(x - 3)^2]_3^9 **[1]**
    - = 9 **[1]**

## 4. Case questions: area from a real-life layout (§8.2)

- **Board 2026 · 65/1/1 · Q38(i) [1]: (i) Represent the given equations C_1 and C_2 with the help of a diagram. *(figure in the paper: ask the instructor)*** (also in 2 other sets)
    - Diagram: circles C_1 and C_2 centred at the origin O, axes labelled -X, X, Y, Y'; C_1 crosses both axes at the ticks 8 and -8, C_2 at the ticks 2 and -2 **[1]**
- **Board 2026 · 65/1/1 · Q38(ii) [1]: (ii) Express y as a function of x, (y = f(x)), for both C_1 an (sic) C_2. *(figure in the paper: ask the instructor)*** (also in 2 other sets)
    - Circle C_1: y = sqrt(64 - x^2) or y = -sqrt(64 - x^2) **[0.5]**
    - Circle C_2: y = sqrt(4 - x^2) or y = -sqrt(4 - x^2) **[0.5]**
- **Board 2026 · 65/1/1 · Q38A(iii) [2]: (a) Using integration find the area of region covered by the roundabout. *(figure in the paper: ask the instructor)*** (also in 2 other sets)
    - Required area = 4 * int_0^8 sqrt(64 - x^2) dx **[1]**
    - = 2[x sqrt(64 - x^2) + 64 sin^-1(x/8)]_0^8 = 64 pi **[1]**
- **Board 2026 · 65/1/1 · Q38B(iii) [2]: (b) Using integration, find the area of region covered by circular pond. *(figure in the paper: ask the instructor)*** (also in 2 other sets)
    - Required area = 4 * int_0^2 sqrt(4 - x^2) dx **[1]**
    - = 2[x sqrt(4 - x^2) + 4 sin^-1(x/2)]_0^2 = 4 pi **[1]**
- **Board 2026 · 65/2/1 · Q37(i) [1]: (i) Express y as a function of x from the given equation of ellipse. *(figure in the paper: ask the instructor)*** (also in 2 other sets)
    - (i) 9x^2 + 16y^2 = 144 => y = (3/4) sqrt(16 - x^2) **[1]**
- **Board 2026 · 65/2/1 · Q37A(iii) [2]: (iii) (a) Find the area of the region enclosed within the elliptical ground excluding the track using integration. *(figure in the paper: ask the instructor)*** (also in 2 other sets)
    - (iii)(a) Required Area = 4 * int_0^4 (3/4) sqrt(16 - x^2) dx **[1]**
    - = 3[(x/2) sqrt(16 - x^2) + 8 sin^-1(x/4)]_0^4 = 3(8 sin^-1 1 - 0) = 24 * pi/2 = 12 pi **[1]**
- **Board 2026 · 65/2/1 · Q37B(iii) [2]: (iii) (b) Write the co-ordinates of the points P and Q where the outer edge of the track cuts x axis and y axis in first quadrant and find the area of the triangle formed by points P, O, Q using integration. *(figure in the paper: ask the instructor)*** (also in 2 other sets)
    - (iii)(b) The track has a width of 3 m. Clearly P(7, 0) and Q(0, 6) **[1]**
    - The equation of line passing through P(7, 0) and Q(0, 6) is x/7 + y/6 = 1; Here, y = (6/7)(7 - x); Required area = int_0^7 y dx = int_0^7 (6/7)(7 - x) dx **[0.5]**
    - = (6/7)[(7 - x)^2/(-2)]_0^7 = 21 **[0.5]**
- **Board 2026 · 65/3/1 · Q38(i) [1]: (i) Write the equation of the boundary line AB of the park. *(figure in the paper: ask the instructor)*** (also in 2 other sets)
    - (i) Equation of the boundary line AB is 2x - y + 4 = 0 **[1]**
- **Board 2026 · 65/3/1 · Q38(ii) [1]: (ii) Write the equation of the boundary line AC of the park. *(figure in the paper: ask the instructor)*** (also in 2 other sets)
    - (ii) Equation of the boundary line AC is 4x + 3y = 12 **[1]**
- **Board 2026 · 65/3/1 · Q38A(iii) [2]: (iii) (a) Using integration, find the area of region OAC, in which children are allowed to play cricket, football. *(figure in the paper: ask the instructor)*** (also in 2 other sets)
    - (iii)(a) Area of region OAC = int_0^3 (12 - 4x)/3 dx **[1]**
    - = (1/3)[12x - 2x^2]_0^3 = 6 **[1]**
- **Board 2026 · 65/3/1 · Q38B(iii) [2]: (iii) (b) Using integration, find the area of region AOB. *(figure in the paper: ask the instructor)*** (also in 2 other sets)
    - (iii)(b) Area of region AOB = int_(-2)^0 (2x + 4) dx **[1]**
    - = [x^2 + 4x]_(-2)^0 = 4 **[1]**

## 5. Area under a modulus curve: y = |x − a| or y = x|x| (§8.2)

- **Board 2026 · 65/1/1 · Q10 [1]: The area bounded by the curve y = x|x|, x-axis and the ordinates x = -1 and x = 1 is given by — A) 0 | B) 1/3 | C) 2/3 | D) 4/3** (also in 2 other sets)
    - (C) **[1]**
- **Board 2026 · 65/4/1 · Q33 [5]: Using integration, find the area of the region enclosed by the curve y = |x - 6|, the x-axis, and between x = 4 and x = 8.**
    - For correct graph *[note: printed in the marks cell with the 1]*: graph of the lines y = 6 - x and y = x - 6 (labelled) with vertical lines through (4, 0) and (8, 0), region between them above the x-axis down to (6, 0) shaded **[1]**
    - Required Area = int_4^8 y dx = int_4^8 |x - 6| dx **[1]**
    - Area = -int_4^6 (x - 6) dx + int_6^8 (x - 6) dx **[1]**
    - Area = -((x - 6)^2/2)_4^6 + ((x - 6)^2/2)_6^8 = 2 + 2 = 4 or 4 sq. units **[2]**
- **Board 2026 · 65/4/2 · Q33 [5]: Using integration, find the area of the region bounded by the curve y = x|x|, x-axis, x = -2 and x = 2.**
    - For correct graph *[note: printed in the marks cell with the 1]*: graph of the curve *[note: no equation printed on it]* with the vertical lines labelled x = -2 and x = 2, points (-2, 0), (0, 0) and (2, 0) marked by dots, regions between the curve and the x-axis from x = -2 to 0 and from 0 to 2 shaded **[1]**
    - Required Area = -int_(-2)^0 x|x| dx + int_0^2 x|x| dx **[1]**
    - Area = int_(-2)^0 -x^2 dx + int_0^2 x^2 dx *[note: sic; -int_(-2)^0 x|x| dx = -int_(-2)^0 (-x^2) dx = int_(-2)^0 x^2 dx = 8/3, so the first term should be int_(-2)^0 x^2 dx; as printed it equals -8/3]* **[1]**
    - Area = -(x^3/3)_(-2)^0 + (x^3/3)_0^2 = 8/3 + 8/3 = 16/3 or 16/3 sq. units (sic; -(x^3/3)_(-2)^0 = -(0 - (-8/3)) = -8/3, so the first term should read (x^3/3)_(-2)^0 = 8/3; the total 16/3 sq. units is right) **[2]**
- 2025-6511-Q31: reserved for mocks: don't use
- 2025-6551-Q13: reserved for mocks: don't use
- 2025-6553-Q32: reserved for mocks: don't use
- 2025-6561-Q33: reserved for mocks: don't use
- 2024-6541-Q32A: reserved for mocks: don't use

## 6. Area under a straight line (§8.2)

- **Board 2026 · 65/4/1 · Q11 [1]: The area of the region bounded by the curve y = x and x-axis, between x = 0 and x = 2 is : — A) 2 sq. units | B) 1/2 sq. unit | C) 1 sq. unit | D) 4 sq. units** (also in 2 other sets)
    - (A) **[1]**
- **Board 2025 · 65/B · Q13 (VI paper) [1]: The area of the region bounded by the lines y = x + 1, x = 1, x = 3 and x-axis is — A) 6 sq units | B) 8 sq units | C) 7.5 sq units | D) 2 sq units**
    - (A) **[1]**
- **Compartment 2025 · 65/S/3 · Q9 [1]: The area bounded by the line y = x, y-axis and the lines y = 0 and y = 4 is : — A) 16 sq units | B) 8 sq units | C) 4 sq units | D) 2 sq units**
    - (B) **[1]**
- **Compartment 2024 · 65/S/1 · Q13 [1]: The area (in sq. units) of the region bounded by the curve y = x, x-axis, x = 0 and x = 2 is : — A) 3/2 | B) (1/2) log 2 | C) 2 | D) 4** (also in 2 other sets)
    - (C) **[1]**
- **Board 2023 · 65/5/1 · Q23 [2]: Sketch the region bounded by the lines 2x + y = 8, y = 2, y = 4 and the y-axis. Hence, obtain its area using integration.** (also in 2 other sets)
    - Sketch: lines 2x + y = 8, y = 4, y = 2 and the y-axis, region B(0, 4), F, E, C(0, 2) shaded (A = (0, 8), D = (4, 0) marked); ½ for correct figure **[0.5]**
    - Required area = int_2^4 (1/2)(8 - y) dy **[0.5]**
    - = (1/2) |8y - y^2/2|_2^4 **[0.5]**
    - = 5 **[0.5]**
- **Board 2023 · 65/5/3 · Q27 [3]: Using integration, find the area of the region bounded by y = mx (m > 0), x = 1, x = 2 and the x-axis.**
    - Figure: line y = mx through O, lines x = 1 and x = 2 and the x-axis; the region under y = mx between x = 1 and x = 2 shaded; 1 mark for correct figure **[1]**
    - Required area = int_1^2 (mx) dx **[1]**
    - = m [x^2/2]_1^2 **[0.5]**
    - = (3/2) m **[0.5]**

## 7. Area with part of the region below the x-axis (§8.2)

- **Board 2026 · 65/4/3 · Q33 [5]: Using integration, find the area of the region bounded by y = 5x + 4, y = 0, x = -1 and x = 1.**
    - For correct graph *[note: printed in the marks cell with the 1]*: graph of the line *[note: no equation printed on it]* and two vertical lines *[note: no equation printed on them]*, the right one meeting the x-axis at the dot labelled (1, 0); dots on the x-axis where the left vertical line meets it and where the line meets it (labelled A); axes marked -2, 0, 2 (x) and 5, 10 (y); the region between the line and the x-axis shaded, a small part below the x-axis left of A and the rest above it from A to (1, 0) **[1]**
    - Required Area = |int_(-1)^(-4/5) y dx| + int_(-4/5)^1 y dx **[1]**
    - Area = -int_(-1)^(-4/5) (5x + 4) dx + int_(-4/5)^1 (5x + 4) dx **[1]**
    - Area = -((5x + 4)^2/10)_(-1)^(-4/5) + ((5x + 4)^2/10)_(-4/5)^1 = 1/10 + 81/10 = 41/5 or 41/5 sq. units **[2]**
- **Board 2026 · 65/5/1 · Q12 [1]: An ant is observed crawling on a sheet of paper along a straight line given by equation y = 2x - 4. Area of the surface covered by the ant bounded by y-axis, x-axis and x = 1 is : — A) 1 sq. unit | B) 3 sq. units | C) 2 sq. units | D) 4 sq. units** (also in 2 other sets)
    - (B) **[1]**
- **Board 2026 · 65/B · Q34 (VI paper) [5]: Find the area of the region bounded by the line y = 3x + 2, the x-axis and the ordinates x = -1 and x = 1.**
    - A = -int_(-1)^(-2/3) (3x + 2) dx + int_(-2/3)^1 (3x + 2) dx (graph beside lines I-II: the line y = 3x + 2 crossing the x-axis left of the origin 0, two vertical lines (unlabelled) on either side of the y-axis, y-axis tick 5, the parts between the line and the x-axis shaded) **[2]**
    - A = -((3x + 2)^2/6)_(-1)^(-2/3) + ((3x + 2)^2/6)_(-2/3)^1 **[2]**
    - therefore Required Area = 1/6 + 25/6 = 13/3 **[1]**
- 2025-6521-Q32: reserved for mocks: don't use
- 2025-6562-Q33: reserved for mocks: don't use
- 2024-6532-Q33: reserved for mocks: don't use

## 8. Area of a triangle using integration (§8.2)

- **Board 2023 · 65/1/3 · Q34 [5]: Find the area of the region bounded by the lines y = 4x + 5, x + y = 5 and 4y = x + 5, using integration.**
    - Correct Figure: three lines *[note: no equations printed on the figure]* on axes with x ticks -2, -1, 0, 1, 2, ..., 12 and y ticks 1 to 9; vertices A, B, C labelled with no coordinates; the triangle ABC shaded **[1]**
    - Vertices are A(0, 5), B(-1, 1), C(3, 2) **[1.5]**
    - Required area = int_(-1)^0 (4x + 5) dx + int_0^3 (5 - x) dx - int_(-1)^3 (x + 5)/4 dx **[1]**
    - = (4x + 5)^2/8 |_(-1)^0 + (5 - x)^2/(-2) |_0^3 - (x + 5)^2/8 |_(-1)^3 **[1]**
    - = 3 + 21/2 - 6 = 15/2 **[0.5]**
- **Board 2023 · 65/2/2 · Q33 [5]: Using Integration, find the area of triangle whose vertices are (-1, 1), (0, 5) and (3, 2).**
    - Correct Figure *[note: printed: the shaded triangle A(-1, 1), B(0, 5), C(3, 2), with perpendiculars from A and C to the x-axis at P and Q and the origin O; axes ticked every 0.5, x from -3 to 4 and y from -1 to 5.5]* **[1]**
    - Equation of the lines AB, BC and AC are: y = 4x + 5; y = 5 - x; y = x/4 + 5/4 respectively, *[note: the heading is printed with no mark of its own]* **[1.5]**
    - ar(Delta ABC) = int_(-1)^0 (4x + 5) dx + int_0^3 (5 - x) dx - (1/4) int_(-1)^3 (5 + x) dx **[1]**
    - = (1/8)(4x + 5)^2]_(-1)^0 - (1/2)(5 - x)^2]_0^3 - (1/8)(5 + x)^2]_(-1)^3 **[1]**
    - = 3 + 21/2 - 6 = 15/2 **[0.5]**
- **Compartment 2023 · 65/C/1 · Q34 [5]: Find the area of the triangle ABC bounded by the lines represented by the equations 5x - 2y - 10 = 0, x - y - 9 = 0 and 3x - 4y - 6 = 0, using integration method.**
    - Correct figure 1 mark: lines 5x - 2y - 10 = 0, x - y - 9 = 0 and 3x - 4y - 6 = 0 on squared axes x and y, vertices A(2, 0), B(30, 21) and C(-8/3, -35/3) labelled, the triangle ABC shaded (parts labelled a, b, c) **[1]**
    - solving the given equations, the vertices of triangle are A(2, 0), B(30, 21) and C(-8/3, -35/3) **[3]**
    - ar(triangle ABC) = (3/4) int_2^30 (x - 2) dx - int_9^30 (x - 9) dx + |int_(-8/3)^9 (x - 9) dx| - |(5/2) int_(-8/3)^2 (x - 2) dx| = (3/8)(x - 2)^2]_2^30 - (1/2)(x - 9)^2]_9^30 + |(1/2)(x - 9)^2]_(-8/3)^9| - |(5/4)(x - 2)^2]_(-8/3)^2| = 294 - 441/2 + 1225/18 - 245/9 = 343/3 (one bracket for the three lines) **[1]**
- **Compartment 2023 · 65/C/2 · Q35 [5]: Using integration, find the area of the region bounded by the triangle ABC when its sides are given by the lines 4x - y + 5 = 0, x + y - 5 = 0 and x - 4y + 5 = 0.**
    - Correct figure 1 mark: lines 4x - y + 5 = 0, x + y - 5 = 0 and x - 4y + 5 = 0 on squared axes x (-3 to 4) and y (0 to 5), vertices A(0, 5), B(-1, 1) and C(3, 2) labelled, the triangle ABC shaded, ordinates drawn from B to (-1, 0) and from C to (3, 0) **[1]**
    - solving the given equations, the vertices of triangle are A(0, 5), B(-1, 1) and C(3, 2) **[1]**
    - ar(triangle ABC) = int_(-1)^0 (4x + 5) dx + int_0^3 (-x + 5) dx - int_(-1)^3 (5 + x)/4 dx **[2]**
    - = [4x^2/2 + 5x]_(-1)^0 + [-x^2/2 + 5x]_0^3 - [5x/4 + x^2/8]_(-1)^3 **[0.5]**
    - = 15/2 **[0.5]**
- **Compartment 2023 · 65/C/3 · Q32 [5]: Using integration, find the area of the region bounded by the triangle whose vertices are (-1, 2), (1, 5) and (3, 4).**
    - Correct figure 1 mark: triangle with vertices A(-1, 2), B(1, 5) and C(3, 4) labelled on squared axes x (-2 to 4) and y (0 to 5), the triangle ABC shaded, ordinates drawn from A to (-1, 0), from B to (1, 0) and from C to (3, 0) **[1]**
    - ar(ABC) = int_(-1)^1 y_AB dx + int_1^3 y_BC dx - int_(-1)^3 y_AC dx **[1]**
    - = int_(-1)^1 ((7 + 3x)/2) dx + int_1^3 ((11 - x)/2) dx - int_(-1)^3 ((5 + x)/2) dx **[1]**
    - = (1/2) x (7x + 3x^2/2)]_(-1)^1 + (1/2) x (11x - x^2/2)]_1^3 - (1/2) x (5x + x^2/2)]_(-1)^3 **[1]**
    - = 7 + 9 - 12 = 4 **[1]**

## 9. Choose the integral that gives the area (§8.2)

- **Board 2026 · 65/2/1 · Q10 [1]: Which of the following expressions will give the area of region bounded by the curve y = x^2 and line y = 16 ? — A) int_0^4 x^2 dx | B) 2 int_0^4 x^2 dx | C) int_0^16 sqrt(y) dy | D) 2 int_0^16 sqrt(y) dy** (also in 2 other sets)
    - (D) **[1]**
- **Board 2026 · 65/3/1 · Q12 [1]: The area of the shaded region of the circle given below is equal to [figure] — A) int_1^3 sqrt(9 - y^2) dy | B) 2 int_1^3 sqrt(9 - y^2) dy | C) int_0^3 sqrt(9 - x^2) dx | D) 2 int_0^3 sqrt(9 - x^2) dx *(figure in the paper: ask the instructor)*** (also in 2 other sets)
    - (B) **[1]**
- 2025-6511-Q17: reserved for mocks: don't use
- 2025-6521-Q15: reserved for mocks: don't use

## 10. Find an unknown from a given area (or a line that halves it) (§8.2)

- **Board 2025 · 65/B · Q34 (VI paper) [5]: The region enclosed between x = y^2 and x = 4 is divided into two equal parts by the line x = a. Find the value of a.**
    - [graph printed above the lines, with no mark of its own: the parabola labelled y^2 = x and the vertical lines labelled x = a and x = 4 on a grid, x-axis numbered -1 to 7, y-axis -3 to 5] 2 int_0^a sqrt(x) dx = int_0^4 sqrt(x) dx **[2]**
    - => 2 x (2/3)[x^(3/2)]_0^a = (2/3)[x^(3/2)]_0^4 **[2]**
    - => (4/3)[a^(3/2)] = (2/3)[8] => a^(3/2) = 4 => a = 4^(2/3) **[1]**
- **Board 2023 · 65/3/1 · Q33 [5]: The area of the region bounded by the line y = mx (m > 0), the curve x^2 + y^2 = 4 and the x-axis in the first quadrant is pi/2 units. Using integration, find the value of m.** (also in 2 other sets)
    - 1 for correct figure *[note: printed: circle x^2 + y^2 = 4 and line y = mx through the origin, the first-quadrant region between the x-axis, the line and the circle shaded, a vertical segment from their meeting point to the x-axis at the point marked 2/sqrt(1 + m^2); axis ticks -2, -1, 0, 1, 2]* **[1]**
    - x^2 + y^2 = 4 and y = mx => x^2 + m^2 x^2 = 4 => x = 2/sqrt(1 + m^2); x- coordinate of the required point of intersection is 2/sqrt(1 + m^2). *[note: the first lines are printed with no mark of their own]* **[1]**
    - According to question, int_0^(2/sqrt(1 + m^2)) mx dx + int_(2/sqrt(1 + m^2))^2 sqrt(4 - x^2) dx = pi/2 (printed 1+1 in one cell; this row int_0^(2/sqrt(1 + m^2)) mx dx) **[1]**
    - According to question, int_0^(2/sqrt(1 + m^2)) mx dx + int_(2/sqrt(1 + m^2))^2 sqrt(4 - x^2) dx = pi/2 (printed 1+1 in one cell; this row int_(2/sqrt(1 + m^2))^2 sqrt(4 - x^2) dx) **[1]**
    - => m [x^2/2]_0^(2/sqrt(1 + m^2)) + [(x/2) sqrt(4 - x^2) + 2 sin^-1 (x/2)]_(2/sqrt(1 + m^2))^2 = pi/2 **[0.5]**
    - => 2m/(1 + m^2) + pi - 2m/(1 + m^2) - 2 sin^-1 (1/sqrt(1 + m^2)) = pi/2 => pi/4 = sin^-1 (1/sqrt(1 + m^2)) => 1/sqrt(2) = 1/sqrt(1 + m^2) => m^2 + 1 = 2 => m = 1 (as m > 0) *[note: the first lines are printed with no mark of their own, the first at the foot of p14; the ½ is printed beside the last line on p15]* **[0.5]**
