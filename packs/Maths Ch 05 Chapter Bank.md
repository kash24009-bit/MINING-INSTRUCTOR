# Maths · Chapter 5 Continuity and Differentiability · Chapter Bank

*Every usable board question of the chapter, grouped by idea, with its scheme lines word for word (2026-12-25; based on 4 mined years, 2023, 2024, 2025, 2026). Reserved questions are listed by uid only, at the end; single questions held back for her own papers are left out. Text in *[note: …]* inside a scheme line is the miner's reading note (what the scheme drew, how its marks were printed), not the board's words.*


## 1. Is it continuous at x = a? Left limit = right limit = f(a) (§5.2)

- **Board 2026 · 65/1/1 · Q21A [2]: Check whether function f(x) defined as f(x) = {|x - 3|/(2(x - 3)), x < 3; (x - 6)/6, x >= 3} is continuous at x = 3 or not ?** (also in 2 other sets)
    - f(x) = {-(x - 3)/(2(x - 3)), x < 3; (x - 6)/6, x >= 3} => f(x) = {-1/2, x < 3; (x - 6)/6, x >= 3}; f(3) = -1/2; LHL = lim(x->3^-) f(x) = lim(x->3^-) (-1/2) = -1/2 **[1]**
    - RHL = lim(x->3^+) f(x) = lim(x->3^+) (x - 6)/6 = -1/2 **[0.5]**
    - LHL = RHL = f(3), hence the function f(x) is continuous at x = 3 **[0.5]**
- **Board 2026 · 65/2/1 · Q38A(iii) [2]: (iii) (a) Test for continuity of f(x) at x = 3. *[note: given above this part in the paper: f(x) = x^4 - 4x^2 + 4 for 0 <= x < 3; x^2 + 40 for x >= 3 (equation of a racing track)]* *(figure in the paper: ask the instructor)*** (also in 2 other sets)
    - (iii)(a) Here f(3) = 49; LHL : lim(x->3^-) (x^4 - 4x^2 + 4) = 49; RHL : lim(x->3^+) (x^2 + 40) = 49 **[1.5]**
    - Since lim(x->3^-) f(x) = lim(x->3^+) f(x) = f(3), so f(x) is continuous at x = 3. **[0.5]**
- **Board 2026 · 65/4/1 · Q22A [2]: (a) Show that the function f(x) = {(cos x)/(-x + pi/2), x != pi/2; 1, x = pi/2} is continuous at x = pi/2.** (also in 2 other sets)
    - For showing: lim(x->pi/2) f(x) = 1 **[1]**
    - For showing: f(pi/2) = 1 **[0.5]**
    - Therefore f(x) is continuous at x = pi/2. **[0.5]**
- **Board 2024 · 65/5/1 · Q22A [2]: (a) Verify whether the function f defined by f(x) = {x sin(1/x), x != 0; 0, x = 0} is continuous at x = 0 or not.** (also in 2 other sets)
    - (a) lim(x->0) f(x) = lim(x->0) x.sin (1/x) = 0 x Finite value in [-1,1] = 0 = f(0) **[1.5]**
    - therefore f is a continuous function. **[0.5]**

## 2. Find the value that makes it continuous: work out the limit first (§5.2)

- **Board 2026 · 65/3/1 · Q7 [1]: The value of k for which the function f(x) = {x^2 sin (1/x), x != 0; k(x + 1), x = 0} is a continuous function, is — A) 1/4 | B) 2 | C) 1/2 | D) 0** (also in 2 other sets)
    - (D) **[1]**
- **Board 2026 · 65/4/1 · Q7 [1]: If f(x) = {(sin x)/x + cos x, x != 0; k, x = 0} is continuous at x = 0, then the value of k is : — A) 0 | B) -2 | C) -1 | D) 2** (also in 2 other sets)
    - (D) **[1]**
- **Board 2026 · 65/5/1 · Q6 [1]: If f(x) = {(x^2 - 4x - 5)/(x + 1), x != -1; k, x = -1} is continuous at x = -1, then the value of k is : — A) Any real value | B) 6 | C) -1 | D) -6** (also in 2 other sets)
    - (D) **[1]**
- **Board 2026 · 65/B · Q6 (VI paper) [1]: The value of k for which f(x) = {(sin 7x)/(5x), x != 0; k, x = 0} is continuous at x = 0 is : — A) 5/7 | B) 7/5 | C) 0 | D) 1/5**
    - (B) **[1]**
- **Compartment 2025 · 65/B/S · Q22A (VI paper) [2]: (a) Find the value of k, so that f(x) = {(k cos x)/(pi - 2x), if x != pi/2; 3, if x = pi/2} is continuous at x = pi/2.**
    - f(x) is continuous at x = pi/2 => lim_(x->pi/2^-) f(x) = lim_(x->pi/2^+) f(x) = f(pi/2) => lim_(h->0) (k cos(pi/2 - h))/(pi - 2(pi/2 - h)) = 3 **[1]**
    - => (k/2) lim_(h->0) (sin h)/h = 3 **[0.5]**
    - => k/2 = 3 => k = 6 **[0.5]**
- **Board 2024 · 65/B · Q5 (VI paper) [1]: The value of k, for which f(x) = {(sqrt(3) cos x + sin x)/(3x + pi/2) (sic), x != -pi/3; k, x = -pi/3} is continuous at x = -pi/3, is : — A) 2/3 | B) -2/3 | C) 3/2 | D) 6**
    - Since correct answer is not in the options given So, 1 mark may be given to all who attempted this question **[1]**
- **Board 2023 · 65/5/1 · Q22B [2]: (b) Find the value(s) of 'lambda', if the function f(x) = {sin^2 lambda x/x^2, if x != 0; 1, if x = 0} is continuous at x = 0.** (also in 1 other set)
    - lim(x->0) f(x) = lim(x->0) (sin^2 lambda x/x^2) = lim(x->0) [sin^2 lambda x/(lambda x)^2 . lambda^2] = lambda^2 **[1]**
    - Since f(x) is continuous at x = 0, lim(x->0) f(x) = f(0) **[0.5]**
    - => lambda^2 = 1 => lambda = +/-1 **[0.5]**
- **Board 2023 · 65/5/3 · Q21A [2]: (a) Find the value of k for which the function f given as f(x) = {(1 - cos x)/(2x^2), if x != 0; k, if x = 0} is continuous at x = 0.**
    - Here, f(x) = (1 - cos x)/(2x^2) = (2 sin^2 (x/2))/(2x^2) = ((sin (x/2))/(2 (x/2)))^2 **[1]**
    - => lim(x->0) f(x) = lim(x->0) (1/4) ((sin (x/2))/(x/2)) = 1/4 *[note: sic; (1/4) ((sin (x/2))/(x/2))^2: the square of the line above is dropped; the limit 1/4 is right]* **[0.5]**
    - So, if f is continuous at x = 0, then f(0) = lim(x->0) f(x) => k = 1/4 *[note: the condition line is printed with no mark of its own; the 1/2 is beside k = 1/4]* **[0.5]**
- **Board 2023 · 65/B · Q7 (VI paper) [1]: The value of k for which the function f given by f(x) = {k cos x/(pi - 2x), if x != pi/2; 5, if x = pi/2} is continuous at x = pi/2, is : — A) 6 | B) 5 | C) 5/2 | D) 10**
    - (d) **[1]**

## 3. Find the constants that join the pieces of a function (§5.2)

- **Compartment 2026 · 65/7/1 · Q22A [2]: (a) Determine a and b if f(x) is a continuous function, where f(x) = {2, x <= 3; ax + b, 3 < x < 5; 5, x >= 5}** (also in 2 other sets)
    - (a) For getting 3a + b = 2 **[0.5]**
    - For getting 5a + b = 5 **[0.5]**
    - Thus, a = 3/2 and b = -5/2 *[note: printed ½ + ½ in one cell; this row a = 3/2]* **[0.5]**
    - Thus, a = 3/2 and b = -5/2 *[note: printed ½ + ½ in one cell; this row b = -5/2]* **[0.5]**
- **Board 2023 · 65/1/1 · Q13 [1]: The value of k for which f(x) = {3x + 5, x >= 2; kx^2, x < 2} is a continuous function, is : — A) -11/4 | B) 4/11 | C) 11 | D) 11/4**
    - (d) **[1]**
- **Board 2023 · 65/1/2 · Q9 [1]: For what value of k may the function f(x) = {k(3x^2 - 5x), x <= 0; cos x, x > 0} become continuous ? — A) 0 | B) 1 | C) -1/2 | D) No value**
    - (d) **[1]**
- **Compartment 2023 · 65/B/C · Q8 (VI paper) [1]: The value of k for which the function f, given by f(x) = {kx + 1, if x <= pi; cos x, if x > pi} is continuous at x = pi, is : — A) 2/pi | B) -pi/2 | C) -2/pi | D) pi/2**
    - (c) **[1]**
- **Compartment 2023 · 65/C/1 · Q23 [2]: Function f is defined as f(x) = {2x + 2, if x < 2; k, if x = 2; 3x, if x > 2}. Find the value of k for which the function f is continuous at x = 2.**
    - As f is continuous at x = 2 => lim(x->2+) f(x) = lim(x->2-) f(x) = f(2); lim(x->2+) 3x = lim(x->2-) (2x + 2) = k **[1]**
    - => k = 6 **[1]**
- **Compartment 2023 · 65/C/3 · Q23 [2]: The function f(x) = {3ax + b, if x > 1; 11, if x = 1; 5ax - 2b, if x < 1} is continuous at x = 1. Find the values of a and b.**
    - As f is continuous at x = 1 => lim(x->1+) f(x) = lim(x->1-) f(x) = f(1); lim(x->1+) (3ax + b) = lim(x->1-) (5ax - 2b) = 11 **[1]**
    - => 3a + b = 11 and 5a - 2b = 11 **[0.5]**
    - solving, we get a = 3, b = 2 **[0.5]**

## 4. Where is a function not continuous? Zero denominators, [x], |x|/x and joints (§5.2)

- **Compartment 2026 · 65/7/1 · Q5 [1]: If f(x) = {|x|/x, x != 0; 0, x = 0}, then which of the following statements is not correct ? — A) f is continuous for every x < 0. | B) f is continuous for every x in R. | C) f is continuous for every x > 0. | D) f is continuous for each point except x = 0.** (also in 2 other sets)
    - (B) **[1]**
- **Compartment 2026 · 65/B/7 · Q4 (VI paper) [1]: The function f(x) = (3 - x)/(3x^2 - x^3) is : — A) discontinuous at only one point | B) discontinuous at exactly two points | C) discontinuous at exactly three points | D) continuous at every point**
    - (B) **[1]**
- **Compartment 2024 · 65/S/1 · Q4 [1]: The number of discontinuities of the function f given by f(x) = {x + 2, if x < 0; e^x, if 0 <= x <= 1; 2 - x, if x > 1} is : — A) 0 | B) 1 | C) 2 | D) 3** (also in 2 other sets)
    - (C) **[1]**
- **Board 2023 · 65/5/1 · Q7 [1]: The function f(x) = [x], where [x] denotes the greatest integer less than or equal to x, is continuous at — A) x = 1 | B) x = 1.5 | C) x = -2 | D) x = 4** (also in 2 other sets)
    - (b) **[1]**
- **Compartment 2023 · 65/C/2 · Q22 [2]: Find the points at which the function f(x) = (4 + x^2)/(4x - x^3) is discontinuous.**
    - f(x) = (4 + x^2)/(x(2 - x)(2 + x)) **[0.5]**
    - clearly f is not continuous when x(2 - x)(2 + x) = 0 **[0.5]**
    - => x = 0, 2, -2 **[1]**

## 5. Is it differentiable at x = a? Left derivative = right derivative (§5.3)

- **Board 2026 · 65/2/1 · Q38B(iii) [2]: (iii) (b) Test for differentiability of f(x) at x = 3. *[note: given above this part in the paper: f(x) = x^4 - 4x^2 + 4 for 0 <= x < 3; x^2 + 40 for x >= 3 (equation of a racing track)]* *(figure in the paper: ask the instructor)*** (also in 2 other sets)
    - (iii)(b) Here f(3) = 49; getting LHD = 84; getting RHD = 6 **[1.5]**
    - Since LHD != RHD at x = 3, so f(x) is not differentiable at x = 3. **[0.5]**
- **Board 2026 · 65/4/1 · Q22B [2]: (b) Find whether the function f(x) = {x - 1, x < 2; 2x - 3, x >= 2} at x = 2 is differentiable or not.** (also in 2 other sets)
    - Getting LHD = 1 **[1]**
    - Getting RHD = 2 **[0.5]**
    - Therefore LHD != RHD, so f(x) is not differentiable at x = 2. **[0.5]**
- **Board 2025 · 65/B · Q22A (VI paper) [2]: (a) Show that the function f(x) = (x - 1)^(1/3) is not differentiable at x = 1.**
    - (a) f'(x) = (1/3)(x - 1)^(-2/3) **[1]**
    - f'(1) is not defined **[1]**
- **Board 2024 · 65/5/1 · Q22B [2]: (b) Check for differentiability of the function f defined by f(x) = |x - 5|, at the point x = 5.** (also in 2 other sets)
    - (b) LHD = lim(x->5^-) (|x - 5| - 0)/(x - 5) = lim(x->5^-) (-(x - 5))/(x - 5) = -1 **[1]**
    - RHD = lim(x->5^+) (|x - 5| - 0)/(x - 5) = lim(x->5^+) (x - 5)/(x - 5) = 1 **[0.5]**
    - LHD != RHD, therefore f is not differentiable at x = 5 **[0.5]**
- **Board 2023 · 65/4/1 · Q36(i) [1]: (i) What is R.H.D. of f(x) at x = 1 ? *[note: given above this part in the paper: Lf'(a) = lim(h->0) (f(a - h) - f(a))/(-h); Rf'(a) = lim(h->0) (f(a + h) - f(a))/h; f(x) = {|x - 3|, x >= 1; x^2/4 - 3x/2 + 13/4, x < 1}]*** (also in 2 other sets)
    - (i) R.H.D. of f(x) at x = 1 = lim(h->0) (f(1 + h) - f(1))/h = lim(h->0) (|1 + h - 3| - |-2|)/h = lim(h->0) (2 - h - 2)/h = -1 **[1]**
- **Board 2023 · 65/4/1 · Q36(ii) [1]: (ii) What is L.H.D. of f(x) at x = 1 ? *[note: given above this part in the paper: Lf'(a) = lim(h->0) (f(a - h) - f(a))/(-h); Rf'(a) = lim(h->0) (f(a + h) - f(a))/h; f(x) = {|x - 3|, x >= 1; x^2/4 - 3x/2 + 13/4, x < 1}]*** (also in 2 other sets)
    - (ii) L.H.D. of f(x) at x = 1 = lim(h->0) (f(1 - h) - f(1))/(-h) = lim(h->0) [(1 - h)^2/4 - 3(1 - h)/2 + 13/4 - 2]/(-h) = lim(h->0) [(h^2 - 2h + 1 - 6 + 6h + 13 - 8)/(-4h)] = lim(h->0) [(h^2 + 4h)/(-4h)] = -1. **[1]**
- **Board 2023 · 65/4/1 · Q36A(iii) [2]: (iii) (a) Check if the function f(x) is differentiable at x = 1. *[note: given above this part in the paper: Lf'(a) = lim(h->0) (f(a - h) - f(a))/(-h); Rf'(a) = lim(h->0) (f(a + h) - f(a))/h; f(x) = {|x - 3|, x >= 1; x^2/4 - 3x/2 + 13/4, x < 1}]*** (also in 2 other sets)
    - (iii) (a) Since L.H.D. of f(x) at x = 1 is same as R.H.D. of f(x) at x = 1, f(x) is differentiable at x = 1. **[2]**
- **Board 2023 · 65/5/1 · Q22A [2]: (a) If f(x) = {x^2, if x >= 1; x, if x < 1}, then show that f is not differentiable at x = 1.** (also in 1 other set)
    - Here RHD = lim(h->0) (f(1 + h) - f(1))/h = 2; LHD = lim(h->0) [(f(1 - h) - f(1))/(-h)] = 1 *[note: one brace over both lines, printed 1½]* **[1.5]**
    - Since RHD != LHD, therefore f is not differentiable at x = 1 **[0.5]**

## 6. Continuous but not differentiable: |x|, [x] and x|x| (§5.3)

- **Board 2026 · 65/4/1 · Q8 [1]: The greatest integer function, f(x) = [x], 0 < x < 3 is not differentiable at how many points ? — A) At only one point | B) At only two points | C) At no point | D) At three points** (also in 2 other sets)
    - (B) **[1]**
- **Compartment 2025 · 65/B/S · Q8 (VI paper) [1]: If f(x) = |x - 1|, then f'(1) : — A) is -1 | B) is +1 | C) is 0 | D) does not exist**
    - (D) **[1]**
- **Compartment 2025 · 65/S/1 · Q20 [1]: Assertion (A): f(x) = [x], x in R, the greatest integer function is not differentiable at x = 2. Reason (R): The greatest integer function is not continuous at any integral value.** (also in 2 other sets)
    - (A) **[1]**
- **Compartment 2024 · 65/S/2 · Q8 [1]: The function f(x) = |x| - x where x in R is : — A) continuous and differentiable at x = 0 | B) continuous but not differentiable at x = 0 | C) not continuous but differentiable at x = 0 | D) neither continuous nor differentiable at x = 0**
    - (B) **[1]**
- **Board 2023 · 65/1/3 · Q4 [1]: The function f(x) = |x| - x is : — A) continuous but not differentiable at x = 0. | B) continuous and differentiable at x = 0. | C) neither continuous nor differentiable at x = 0. | D) differentiable but not continuous at x = 0.**
    - (a) **[1]**
- **Board 2023 · 65/2/1 · Q15 [1]: The function f(x) = x|x| is — A) continuous and differentiable at x = 0. | B) continuous but not differentiable at x = 0. | C) differentiable but not continuous at x = 0. | D) neither differentiable nor continuous at x = 0.** (also in 2 other sets)
    - (A) **[1]**
- **Board 2023 · 65/4/3 · Q3 [1]: If f(x) = 2|x| + 3|sin x| + 6, then the right hand derivative of f(x) at x = 0 is : — A) 6 | B) 5 | C) 3 | D) 2**
    - (b) **[1]**
- **Board 2023 · 65/5/2 · Q9 [1]: The function f(x) = x | x |, x in R is differentiable — A) only at x = 0 | B) only at x = 1 | C) in R | D) in R - {0}**
    - (c) **[1]**

## 7. Find the constants that make a piecewise function differentiable (§5.3)

- **SQP 2026-27 · Q8 [1]: If a, b, c are arbitrary constants such that the function defined by f(x) = {ax^2 + b, b != 0, x <= 1; bx^2 + ax + c, x > 1} is differentiable at x = 1, then which of the following could be a triplet for (a,b,c)? — A) (3,2,0) | B) (0,0,3) | C) (3/2,2,0) | D) (3,3/2,0)**
    - (D) **[1]**
- **Board 2024 · 65/5/2 · Q27 [3]: Find the values of a and b so that the following function is differentiable for all values of x : f(x) = {ax + b, x > -1; bx^2 - 3, x <= -1}**
    - Since Differentiability => Continuity; f(x) is continuous at x = -1 => lim(x->-1^-) (bx^2 - 3) = lim(x->-1^+) (ax + b) *[note: the first sentence is printed with no mark of its own]* **[1]**
    - => b - 3 = -a + b, therefore a = 3 **[0.5]**
    - f(x) is differentiable at x = -1 => lim(x->-1^-) ((bx^2 - 3) - (b - 3))/(x + 1) = lim(x->-1^+) ((ax + b) - (b - 3))/(x + 1) **[1]**
    - => lim(x->-1^-) b(x - 1) = lim(x->-1^+) 3(x + 1)/(x + 1), therefore b = -3/2 **[0.5]**
- **Board 2023 · 65/2/1 · Q25B [2]: (b) If f(x) = {ax + b ; 0 < x <= 1, 2x^2 - x ; 1 < x < 2} is a differentiable function in (0, 2), then find the values of a and b.** (also in 2 other sets)
    - (b) f(x) is differentiable in (0, 2) => f(x) is continuous on (0, 2) **[0.5]**
    - => f(x) is continuous at x = 1 therefore lim(x->1^-)(ax + b) = lim(x->1^+)(2x^2 - x) => a + b = 1 **[0.5]**
    - Also, f(x) is differentiable at x = 1, therefore L.H.D.(x = 1) = R.H.D.(x = 1) => a = 4(1) - 1 therefore a = 3 & b = 1 - a = -2 *[note: the first line is printed with no mark of its own; printed ½ + ½ in one cell; this row a = 3]* **[0.5]**
    - Also, f(x) is differentiable at x = 1, therefore L.H.D.(x = 1) = R.H.D.(x = 1) => a = 4(1) - 1 therefore a = 3 & b = 1 - a = -2 *[note: the first line is printed with no mark of its own; printed ½ + ½ in one cell; this row b = -2]* **[0.5]**

## 8. Derivative straight from the rules: powers, and the piece that holds at that x (§5.3)

- **SQP 2026-27 · Q10 [1]: The values of x for which the derivative of the function y = x^4 is greater than the value of the function are — A) 0 < x < 4 | B) 0 < x <= 4 | C) x < 0 or x > 4 | D) x < 0 or x >= 4**
    - (A) **[1]**
- **Board 2026 · 65/2/1 · Q38(i) [1]: (i) Find f'(x) for 0 < x < 3. *[note: given above this part in the paper: f(x) = x^4 - 4x^2 + 4 for 0 <= x < 3; x^2 + 40 for x >= 3 (equation of a racing track)]* *(figure in the paper: ask the instructor)*** (also in 2 other sets)
    - (i) For 0 < x < 3, f(x) = x^4 - 4x^2 + 4; Therefore f'(x) = 4x^3 - 8x **[1]**
- **Board 2026 · 65/2/1 · Q38(ii) [1]: (ii) Find f'(4) *[note: given above this part in the paper: f(x) = x^4 - 4x^2 + 4 for 0 <= x < 3; x^2 + 40 for x >= 3 (equation of a racing track)]* *(figure in the paper: ask the instructor)*** (also in 2 other sets)
    - (ii) For x >= 3, f(x) = x^2 + 40; Therefore f'(x) = 2x; Hence, f'(4) = 2 * 4 = 8 **[1]**
- **Board 2024 · 65/5/3 · Q7 [1]: Let f(x) = det[[x^2, sin x], [p, -1]], where p is a constant. The value of p for which f'(0) = 1 is : — A) R | B) 1 | C) 0 | D) -1**
    - (D) **[1]**
- **Board 2023 · 65/4/1 · Q36B(iii) [2]: (iii) (b) Find f'(2) and f'(-1). *[note: given above this part in the paper: Lf'(a) = lim(h->0) (f(a - h) - f(a))/(-h); Rf'(a) = lim(h->0) (f(a + h) - f(a))/h; f(x) = {|x - 3|, x >= 1; x^2/4 - 3x/2 + 13/4, x < 1}]*** (also in 1 other set)
    - Or: (iii) (b) f(x) = {x - 3, x >= 3; 3 - x, 1 <= x < 3; x^2/4 - 3x/2 + 13/4, x < 1}; [f'(x)]_(x=2) = 0 - 1 = -1 *[note: the first line is printed with no mark of its own]* **[1]**
    - [f'(x)]_(x=-1) = 2(-1)/4 - 3/2 = -2 **[1]**
- **Board 2023 · 65/4/3 · Q37B(iii) [2]: (iii) (b) Find the f'(2) and f'(-1). *[note: given above this part in the paper: Lf'(a) = lim(h->0) (f(a - h) - f(a))/(-h); Rf'(a) = lim(h->0) (f(a + h) - f(a))/h; f(x) = {|x - 3|, x >= 1; x^2/4 - 3x/2 + 13/4, x < 1}]***
    - Or: (iii) (b) f(x) = {x - 3, x >= 3; 3 - x, 1 <= x < 3; x^2/4 - 3x/2 + 13/4, x < 1}; [f'(x)]_(x=2) = 0 - 1 = -1 *[note: the first line is printed with no mark of its own]* **[1]**
    - [f'(x)]_(x=-1) = 2(-1)/4 - 3/2 = -2 **[1]**

## 9. Chain rule: dy/dx = (dy/du) · (du/dx) (§5.3.1)

- **Board 2026 · 65/3/1 · Q36(ii) [1]: (ii) Find p'(x). *[note: given above this part in the paper: light poles of 22 m and 16 m stand on opposite sides of a 20 m wide road; ladders of lengths l_1 and l_2 reach them from one point R of the road, x m from the smaller pole; p(x) = l_1 + l_2]* *(figure in the paper: ask the instructor)*** (also in 2 other sets)
    - (ii) p'(x) = (x - 20)/sqrt(x^2 - 40x + 884) + x/sqrt(x^2 + 256) **[1]**
- **Compartment 2026 · 65/7/2 · Q27 [3]: If y = {x + sqrt(x^2 - a^2)}^n, then prove that dy/dx = ny/sqrt(x^2 - a^2).**
    - dy/dx = n(x + sqrt(x^2 - a^2))^(n-1) x d/dx (x + sqrt(x^2 - a^2)) **[1]**
    - dy/dx = n(x + sqrt(x^2 - a^2))^(n-1) x (1 + x/sqrt(x^2 - a^2)) **[1]**
    - dy/dx = n(x + sqrt(x^2 - a^2))^n/sqrt(x^2 - a^2) = ny/sqrt(x^2 - a^2) **[1]**
- **Compartment 2024 · 65/S/1 · Q5 [1]: Let y = f(1/x) and f'(x) = x^3. What is the value of dy/dx at x = 1/2 ? — A) -1/64 | B) -1/32 | C) -32 | D) -64** (also in 2 other sets)
    - (C) **[1]**
- **Board 2023 · 65/3/1 · Q16 [1]: If y = (cos x - sin x)/(cos x + sin x), then dy/dx is : — A) -sec^2(pi/4 - x) | B) sec^2(pi/4 - x) | C) log |sec(pi/4 - x)| | D) -log |sec(pi/4 - x)|** (also in 2 other sets)
    - (a) **[1]**
- **Board 2023 · 65/4/1 · Q7 [1]: If y = sin^2 (x^3), then dy/dx is equal to : — A) 2 sin x^3 cos x^3 | B) 3x^3 sin x^3 cos x^3 | C) 6x^2 sin x^3 cos x^3 | D) 2x^2 sin^2 (x^3)** (also in 1 other set)
    - (c) **[1]**

## 10. Implicit functions: differentiate both sides, then solve for dy/dx (§5.3.2)

- **SQP 2026-27 · Q22 [2]: If y = sin(x + y) and dy/dx = 0, then prove that y = +/-1.**
    - y = sin(x + y) => sin^-1 y = x + y => 1/sqrt(1 - y^2) = dx/dy + 1 => dx/dy = (1 - sqrt(1 - y^2))/sqrt(1 - y^2) **[1]**
    - => dy/dx = sqrt(1 - y^2)/(1 - sqrt(1 - y^2)); so, dy/dx = 0 => y = +/-1 **[1]**
- **Board 2026 · 65/1/1 · Q21B [2]: If sqrt(3)(x^2 + y^2) = 4xy, then find dy/dx at (1/2, sqrt(3)/2).** (also in 2 other sets)
    - Differentiating both sides w.r.to x, we get sqrt(3)(2x + 2y dy/dx) = 4(x dy/dx + y) **[1]**
    - => dy/dx = (2y - sqrt(3)x)/(sqrt(3)y - 2x) **[0.5]**
    - => (dy/dx) at (1/2, sqrt(3)/2) = sqrt(3) **[0.5]**
- **Board 2026 · 65/2/1 · Q7 [1]: If e^-x + e^-y = 2, then dy/dx is — A) e^(x - y) | B) e^(y - x) | C) -e^(x - y) | D) -e^(y - x)**
    - (D) **[1]**
- **Board 2026 · 65/2/2 · Q18 [1]: If e^(x + y) = 3x, then dy/dx is — A) 3/e^(x + y) | B) 1/e^(x + y) | C) (1 - e^(x + y))/e^(x + y) | D) (3 - e^(x + y))/e^(x + y)**
    - (D) **[1]**
- **Board 2026 · 65/2/3 · Q11 [1]: If x + y = xy, then dy/dx is — A) y/(x - 1) | B) 1/(x - 1) | C) (y - 1)/(x - 1) | D) (1 - y)/(x - 1)**
    - (D) **[1]**
- **Board 2026 · 65/4/1 · Q28A [3]: (a) If xy = e^(x - y), then find dy/dx.** (also in 2 other sets)
    - xy = e^(x - y) => x dy/dx + y = e^(x - y) (1 - dy/dx) **[1.5]**
    - => (x + e^(x - y)) dy/dx = e^(x - y) - y => dy/dx = (e^(x - y) - y)/(x + e^(x - y)) or (y(x - 1))/(x(y + 1)) **[1.5]**
- **Board 2026 · 65/5/1 · Q33A [5]: (a) If y sqrt(x^2 + 1) = log sqrt(x^2 + 1) - x (sic), show that (x^2 + 1) dy/dx + xy + 1 = 0.** (also in 2 other sets)
    - (a) Differentiating both sides with respect to x, we get sqrt(x^2 + 1) dy/dx + y.x/sqrt(x^2 + 1) = (1/sqrt(x^2 + 1)).(x/sqrt(x^2 + 1)) - 1 *[note: printed 2 + 2 in one cell; this row the first 2]* **[2]**
    - (a) Differentiating both sides with respect to x, we get sqrt(x^2 + 1) dy/dx + y.x/sqrt(x^2 + 1) = (1/sqrt(x^2 + 1)).(x/sqrt(x^2 + 1)) - 1 *[note: printed 2 + 2 in one cell; this row the second 2]* **[2]**
    - (x^2 + 1) dy/dx + y.x = x/sqrt(x^2 + 1) - sqrt(x^2 + 1) **[1]**
- **Compartment 2026 · 65/7/2 · Q14 [1]: If y = sqrt(y + cos x), then dy/dx is equal to : — A) 1/(2 sqrt(y + cos x)) | B) cos x/(2y - 1) | C) -sin x/(2 sqrt(y + cos x)) | D) sin x/(1 - 2y)**
    - (D) **[1]**
- **Board 2025 · 65/B · Q8 (VI paper) [1]: If sqrt(x) + sqrt(y) = sqrt(a), then dy/dx is — A) (-sqrt(x))/(sqrt(y)) | B) -(1/2) (sqrt(y))/(sqrt(x)) | C) -(sqrt(y))/(sqrt(x)) | D) (-2 sqrt(y))/(sqrt(x))**
    - (C) **[1]**
- **Compartment 2025 · 65/S/1 · Q22 [2]: If e^y (x + 1) = 1, prove that dy/dx = -e^y.** (also in 1 other set)
    - e^y (x + 1) = 1 => e^y = 1/(x + 1) => y = -log (x + 1) **[0.5]**
    - => dy/dx = -1/(x + 1) **[1]**
    - = -e^y [since 1/(x + 1) = e^y] **[0.5]**
- **Compartment 2025 · 65/S/2 · Q21 [2]: For the curve sqrt(x) + sqrt(y) = 1, find the value of dy/dx at the point (1/9, 1/9) (sic).**
    - Differentiating both sides w.r.t. x, we get 1/(2sqrt(x)) + (1/(2sqrt(y))) dy/dx = 0 **[1]**
    - dy/dx = -sqrt(y)/sqrt(x) **[0.5]**
    - dy/dx at (1/9, 1/9) = -1 *[note: printed without comment on the point, which is not on the curve: Q-045]* **[0.5]**
- **Board 2024 · 65/5/1 · Q7 [1]: If x e^y = 1, then the value of dy/dx at x = 1 is : — A) -1 | B) 1 | C) -e | D) -1/e**
    - (A) **[1]**
- **Board 2024 · 65/5/2 · Q7 [1]: If sin(xy) = 1, then dy/dx is equal to : — A) x/y | B) -x/y | C) y/x | D) -y/x**
    - (D) **[1]**
- **Board 2023 · 65/2/1 · Q16 [1]: If tan((x + y)/(x - y)) = k, then dy/dx is equal to — A) -y/x | B) y/x | C) sec^2(y/x) | D) -sec^2(y/x)** (also in 2 other sets)
    - (B) **[1]**
- **Board 2023 · 65/4/1 · Q22 [2]: If (x^2 + y^2)^2 = xy, then find dy/dx.** (also in 1 other set)
    - (x^2 + y^2)^2 = xy gives 2(x^2 + y^2) [2x + 2y dy/dx] = x dy/dx + y *[note: the first line is printed with no mark of its own]* **[1]**
    - => [4y(x^2 + y^2) - x] dy/dx = y - 4x(x^2 + y^2) **[0.5]**
    - => dy/dx = (y - 4x(x^2 + y^2))/(4y(x^2 + y^2) - x). **[0.5]**
- **Board 2023 · 65/4/3 · Q21 [2]: If xy = e^(x - y), then show that dy/dx = y(x - 1)/(x(y + 1)).**
    - Given xy = e^(x - y), gives x - y = log x + log y **[0.5]**
    - => 1 - dy/dx = 1/x + (1/y) dy/dx **[1]**
    - => (1/y + 1) dy/dx = 1 - 1/x => dy/dx = (x - 1)/x x y/(1 + y) = y(x - 1)/(x(1 + y)) *[note: the first line is printed with no mark of its own; the ½ is printed between the two lines, nearer the second]* **[0.5]**

## 11. Implicit proofs that need a step first: solve for one variable, or substitute (§5.3.2)

- **Board 2023 · 65/B · Q22 (VI paper) [2]: If cos y = x cos (a + y), and cos a != +/-1, prove that dy/dx = cos^2 (a + y)/sin a.**
    - x = cos y/cos (a + y) **[0.5]**
    - => dx/dy = (cos (a + y).(-sin y) - cos y.[-sin (a + y)])/cos^2 (a + y) **[1]**
    - => dx/dy = sin (a + y - y)/cos^2 (a + y) => dy/dx = cos^2 (a + y)/sin a *[note: the first equation of this line is printed with no mark of its own]* **[0.5]**

## 12. Inverse trigonometric functions: the standard derivatives, with the chain rule (§5.3.3)

- **Board 2026 · 65/3/1 · Q8 [1]: If sin^-1 x = y, then dy/dx is — A) cos^-1 x | B) cos y | C) 1/(1 - x^2) | D) sec y**
    - (D) **[1]**
- **Board 2026 · 65/3/2 · Q1 [1]: If tan^-1 x = y, then dy/dx is equal to — A) (sec^-1 x)^2 | B) sec^2 y | C) 1/sqrt(1 + x^2) | D) cos^2 y**
    - (D) **[1]**
- **Board 2026 · 65/3/3 · Q12 [1]: If 2 cos^-1 x = y, then dy/dx is — A) -2 sin^-1 x | B) -(1/2) sin (y/2) | C) -1/sqrt(1 - 2x^2) | D) -2 cosec (y/2)**
    - (D) **[1]**
- **Compartment 2026 · 65/7/1 · Q10 [1]: Differential of cos^-1 (e^x) with respect to x is : — A) e^x/sqrt(1 - e^(2x)) | B) -e^x/sqrt(1 + e^x) | C) -e^x/sqrt(1 - e^(2x)) | D) e^x/sqrt(1 + e^(2x))** (also in 2 other sets)
    - (C) **[1]**
- **Board 2023 · 65/B · Q6 (VI paper) [1]: If y = sec (tan^-1 x), then dy/dx at x = 1 is equal to : — A) sqrt(2) | B) 1/sqrt(2) | C) 1 | D) 1/2**
    - (b) **[1]**

## 13. Inverse trigonometric functions: simplify by a substitution or an identity, then differentiate (§5.3.3)

- **Board 2026 · 65/5/1 · Q8 [1]: Derivative of cos^-1 ((sin x + cos x)/sqrt(2)), -pi/4 < x < pi/4 with respect to x is : — A) -1 | B) 1 | C) pi/4 | D) -pi/4** (also in 2 other sets)
    - (A) **[1]**
- **Board 2026 · 65/B · Q7 (VI paper) [1]: If y = tan^-1 ((1 - cos x)/sin x), then dy/dx is equal to : — A) 1 | B) 2 | C) 1/2 | D) -1/2**
    - (C) **[1]**
- **Board 2025 · 65/B · Q9 (VI paper) [1]: If y = tan^-1 ((1 - cos x)/(sin x)), then dy/dx is — A) 1 | B) 1/2 | C) -1/2 | D) -1**
    - (B) **[1]**
- **Compartment 2025 · 65/B/S · Q22B (VI paper) [2]: (b) Find dy/dx, if y = tan^-1 ((1 + sin x)/(cos x)).**
    - y = tan^-1 ((1 + sin x)/(cos x)) = tan^-1 (tan (pi/4 + x/2)) **[1]**
    - = pi/4 + x/2 **[0.5]**
    - => dy/dx = 1/2 **[0.5]**
- **Compartment 2025 · 65/B/S · Q33A (VI paper) [5]: (a) If y = tan^-1 [(sqrt(1 + x^2) + sqrt(1 - x^2))/(sqrt(1 + x^2) - sqrt(1 - x^2))], x^2 <= 1, then find dy/dx.**
    - y = tan^-1 [(sqrt(1 + x^2) + sqrt(1 - x^2))/(sqrt(1 + x^2) - sqrt(1 - x^2))]; Let x^2 = cos theta **[0.5]**
    - Then y = tan^-1 [(sqrt(2) cos(theta/2) + sqrt(2) sin(theta/2))/(sqrt(2) cos(theta/2) - sqrt(2) sin(theta/2))] **[1]**
    - = tan^-1 [(1 + tan(theta/2))/(1 - tan(theta/2))] = tan^-1 [tan (pi/4 + theta/2)] = pi/4 + theta/2 **[2]**
    - = pi/4 + (1/2) cos^-1 (x^2) **[0.5]**
    - => dy/dx = (1/2)(-1/sqrt(1 - x^4)) 2x = -x/sqrt(1 - x^4) **[1]**
- **Board 2024 · 65/B · Q22A (VI paper) [2]: (a) Differentiate cot^-1 (sqrt(1 + x^2) + x) w.r.t. x.**
    - y = cot^-1(sqrt(1 + x^2) + x), (Put x = cot theta) **[0.5]**
    - = cot^-1(cosec theta + cot theta) = cot^-1((1 + cos theta)/sin theta) **[0.5]**
    - = cot^-1(cot (theta/2)) = (1/2) cot^-1 x **[0.5]**
    - dy/dx = -1/(2(1 + x^2)) **[0.5]**
- **Compartment 2024 · 65/S/2 · Q27A [3]: (a) If y = cos^-1 ((1 - x^2)/(1 + x^2)), 0 < x < 1, then find dy/dx.**
    - (a) y = cos^-1 ((1 - x^2)/(1 + x^2)), Put x = tan theta => theta = tan^-1 x **[1]**
    - => y = cos^-1 (cos 2theta) = 2theta = 2 tan^-1 x, therefore dy/dx = 2/(1 + x^2) **[2]**
- **Compartment 2023 · 65/B/C · Q9 (VI paper) [1]: If y = sin^-1(2x sqrt(1 - x^2)), -1/sqrt(2) < x < 1/sqrt(2), then dy/dx is : — A) 2 | B) 2/sqrt(1 - x^2) | C) -2/sqrt(1 - x^2) | D) sqrt(1 - x^2)**
    - (b) **[1]**

## 14. Chain rule with eˣ, aˣ and log x: use the log laws first (§5.4)

- **Board 2026 · 65/4/1 · Q5 [1]: Differential of e^(e^x) with respect to x is : — A) log x | B) e^(e^x) | C) e^x e^(e^x) | D) (e^x)^2** (also in 2 other sets)
    - (C) **[1]**
- **Compartment 2026 · 65/7/1 · Q14 [1]: If y = log sqrt(tan x), then the value of dy/dx at x = pi/4 is : — A) 1/sqrt(2) | B) 0 | C) 1 | D) 1/2**
    - (C) **[1]**
- **Compartment 2026 · 65/7/1 · Q27 [3]: Differentiate y = e^(cos^-1 sqrt(1 - x^2)) with respect to x and hence show that dy/dx = y/sqrt(1 - x^2).**
    - y = e^(cos^-1 sqrt(1 - x^2)); dy/dx = e^(cos^-1 sqrt(1 - x^2)) x (-1)/sqrt(1 - (sqrt(1 - x^2))^2) x 1/(2 sqrt(1 - x^2)) x (-2x) **[1.5]**
    - => dy/dx = e^(cos^-1 sqrt(1 - x^2)) x 1/sqrt(1 - x^2) *[note: no interval printed: sqrt(1 - (sqrt(1 - x^2))^2) = |x| is taken as x, so this holds for 0 < x < 1; for -1 < x < 0 the chain rule gives -e^(cos^-1 sqrt(1 - x^2))/sqrt(1 - x^2)]* **[1]**
    - => dy/dx = y/sqrt(1 - x^2) **[0.5]**
- **Compartment 2026 · 65/7/3 · Q27 [3]: If y = sqrt(log {sin ((x^2)/3 + 1)}), then show that dy/dx = (x cot ((x^2)/3 + 1))/(3y).**
    - (a) dy/dx = 1/(2 sqrt(log {sin(x^2/3 + 1)})) . d/dx log {sin(x^2/3 + 1)} *[note: the label (a) is printed although Q27 has no parts]* **[1]**
    - = 1/(2 sqrt(log {sin(x^2/3 + 1)})) . 1/sin(x^2/3 + 1) . d/dx sin(x^2/3 + 1) **[1]**
    - = 1/(2 sqrt(log {sin(x^2/3 + 1)})) . 1/sin(x^2/3 + 1) . cos(x^2/3 + 1) . 2x/3 **[0.5]**
    - = x cot(x^2/3 + 1)/(3y) *[note: no domain printed; as log {sin(x^2/3 + 1)} <= 0, y is real only where sin(x^2/3 + 1) = 1, where y = 0 and the result, which divides by 3y, is undefined; the scheme differentiates formally]* **[0.5]**
- **Compartment 2026 · 65/B/7 · Q5 (VI paper) [1]: If y = e^(sin sqrt(x)), then dy/dx is equal to : — A) e^(sin sqrt(x)) . 1/(2 sqrt(x)) | B) e^(cos sqrt(x)) | C) e^(sin sqrt(x)) . (cos sqrt(x))/(2 sqrt(x)) | D) e^(cos sqrt(x))/(2 sqrt(x))**
    - (C) **[1]**
- **Board 2025 · 65/B · Q22B (VI paper) [2]: (b) Differentiate y = log (x + sqrt(x^2 + a^2)) w.r.t. x.**
    - (b) y = log(x + sqrt(x^2 + a^2)); dy/dx = (1 + x/sqrt(x^2 + a^2))/(x + sqrt(x^2 + a^2)) **[1]**
    - = 1/sqrt(x^2 + a^2) **[1]**
- **Compartment 2025 · 65/B/S · Q7 (VI paper) [1]: If y = log cos^2 sqrt(x), then dy/dx is : — A) (tan sqrt(x))/(sqrt(x)) | B) 2 tan sqrt(x) | C) (-tan sqrt(x))/(sqrt(x)) | D) (-sqrt(x))/(tan sqrt(x))**
    - (C) **[1]**
- **Compartment 2024 · 65/S/1 · Q6 [1]: If y = log sqrt(sec sqrt(x)), then the value of dy/dx at x = pi^2/16 is : — A) 1/pi | B) pi | C) 1/2 | D) 1/4** (also in 2 other sets)
    - (A) **[1]**
- **Board 2023 · 65/4/2 · Q7 [1]: If y = log (sin e^x), then dy/dx is : — A) cot e^x | B) cosec e^x | C) e^x cot e^x | D) e^x cosec e^x**
    - (c) **[1]**
- **Compartment 2023 · 65/B/C · Q6 (VI paper) [1]: If y = 3 log sqrt(sin x), then dy/dx at x = pi/4 is : — A) 3 | B) 2/3 | C) 3/2 | D) -3/2**
    - (c) **[1]**
- **Compartment 2023 · 65/C/3 · Q15 [1]: If y = log [tan (pi/4 + x/2)], then dy/dx is : — A) sec x | B) cosec x | C) tan x | D) sec x tan x**
    - (a) **[1]**

## 15. Logarithmic differentiation: a function raised to a function, and sums of such terms (§5.5)

- **SQP 2026-27 · Q28B [3]: If y = x^(log x) + (log x)^x; x > 1, then evaluate dy/dx**
    - Let y = x^(log x) + (log x)^x = u + v where u = x^(log x) and v = (log x)^x; log u = (log x)^2 and log v = x.log(log x); (1/u) du/dx = 2(log x).(1/x) and (1/v) dv/dx = log(log x) + 1/(log x) **[1]**
    - du/dx = x^(log x)(2(log x).(1/x)) and dv/dx = (log x)^x (log(log x) + 1/(log x)) **[1]**
    - dy/dx = du/dx + dv/dx => dy/dx = (2/x) x^(log x) log x + (log x)^x (log(log x) + 1/(log x)) **[1]**
- **Board 2026 · 65/5/1 · Q33B [5]: (b) Find the differential of x^(cot x) + (2x^2 - 3)/(2x^2 - x + 2) with respect to x.** (also in 2 other sets)
    - (b) Let u = x^(cot x) and v = (2x^2 - 3)/(2x^2 - x + 2) **[0.5]**
    - log u = cot x.log x **[0.5]**
    - (1/u) du/dx = cot x/x + log x(-cosec^2 x) **[1]**
    - du/dx = x^(cot x) (cot x/x - cosec^2 x.log x) **[0.5]**
    - dv/dx = ((2x^2 - x + 2)(4x) - (2x^2 - 3)(4x - 1))/(2x^2 - x + 2)^2 **[1]**
    - = (-2x^2 + 20x - 3)/(2x^2 - x + 2)^2 **[1]**
    - Required derivative = x^(cot x) (cot x/x - cosec^2 x.log x) + (-2x^2 + 20x - 3)/(2x^2 - x + 2)^2 **[0.5]**
- **Board 2025 · 65/B · Q33A (VI paper) [5]: (a) Differentiate x^(sin x) + (sin x)^x w.r.t. x.**
    - (a) Let y = x^(sin x) + (sin x)^x = u + v => dy/dx = du/dx + dv/dx **[1]**
    - u = x^(sin x) => log u = sin x log x => du/dx = x^(sin x) [(sin x)/x + cos x log x] **[2]**
    - v = (sin x)^x => log v = x log(sin x) => dv/dx = (sin x)^x [x cot x + log(sin x)] **[1.5]**
    - => dy/dx = x^(sin x) [(sin x)/x + cos x log x] + (sin x)^x [x cot x + log(sin x)] **[0.5]**
- **Compartment 2025 · 65/S/1 · Q33A [5]: (a) If y = cos x^2 + cos^2 x + cos^2 (x^2) + cos (x^x), find dy/dx.** (also in 2 other sets)
    - y = cos x^2 + cos^2 x + cos^2 (x^2) + cos (x^x); d/dx (cos x^2) = -2x sin x^2 **[1]**
    - d/dx (cos^2 x) = 2 cos x (-sin x) = -2sinxcosx **[1]**
    - d/dx (cos^2 (x^2)) = 2 cos (x^2) (-sin (x^2))(2x) = -4x sin x^2 cos x^2 **[1]**
    - d/dx (cos (x^x)) = -sin (x^x) [x^x (1 + log x)] **[1.5]**
    - dy/dx = -2x sin x^2 - 2sinxcosx - 4x sin x^2 cos x^2 - sin (x^x) [x^x (1 + log x)] **[0.5]**
- **Compartment 2024 · 65/S/3 · Q7 [1]: If f(x) = x^x, then f'(e) is equal to : — A) 0 | B) 2 | C) e^e | D) 2e^e**
    - (D) **[1]**
- **Compartment 2024 · 65/S/3 · Q27B [3]: (b) Find dy/dx, if y = x^(cos x) - 2^(sin x).**
    - (b) Let y = u - v => dy/dx = du/dx - dv/dx, where u = x^(cos x), v = 2^(sin x) *[note: no mark of its own]*; log u = cos x log x => du/dx = x^(cos x) [cos x/x - sin x log x], dv/dx = 2^(sin x) cos x log 2 *[note: printed 1½ + 1 in one cell]* **[1.5 + 1]**
    - dy/dx = x^(cos x) [cos x/x - sin x log x] - 2^(sin x) cos x log 2 **[0.5]**
- **Board 2023 · 65/3/1 · Q25A [2]: (a) If y = x^(1/x), then find dy/dx at x = 1.** (also in 2 other sets)
    - (a) y = x^(1/x) => log y = (1/x) log x *[note: the first line is printed with no mark of its own]* **[0.5]**
    - => (1/y) dy/dx = -(log x)/x^2 + 1/x^2 => dy/dx = x^(1/x) (1 - log x)/x^2 **[1]**
    - => (dy/dx)_(x=1) = 1 **[0.5]**
- **Board 2023 · 65/5/1 · Q6 [1]: The derivative of x^(2x) w.r.t. x is — A) x^(2x - 1) | B) 2x^(2x) log x | C) 2x^(2x)(1 + log x) | D) 2x^(2x)(1 - log x)** (also in 1 other set)
    - (c) **[1]**

## 16. Equations with powers in both x and y: take logs of both sides, then differentiate (§5.5)

- **Board 2026 · 65/3/1 · Q30 [3]: If (sin x)^y = y^(cos x), then find dy/dx.** (also in 2 other sets)
    - (sin x)^y = y^(cos x) => y log sin x = cos x log y **[1]**
    - On diff. wrt x both sides, we get (y cos x)/(sin x) + log sin x (dy/dx) = (cos x/y)(dy/dx) - log y . sin x **[1.5]**
    - => dy/dx = y(y cos x + log y . sin^2 x)/(sin x (cos x - y log sin x)) or ((y cot x + sin x . log y)y)/(cos x - y log sin x) **[0.5]**
- **Board 2024 · 65/5/1 · Q26A [3]: (a) Find dy/dx, if (cos x)^y = (cos y)^x.** (also in 2 other sets)
    - (a) Taking 'log' on both sides of (cos x)^y = (cos y)^x, we get y log cos x = x log cos y **[1]**
    - => (dy/dx) log cos x + y(-tan x) = log cos y + x(-tan y) dy/dx **[1.5]**
    - => dy/dx = (log cos y + y tan x)/(log cos x + x tan y) **[0.5]**
- **Board 2024 · 65/B · Q22B (VI paper) [2]: (b) If (cos x)^y = (cos y)^x, find dy/dx.**
    - (cos x)^y = (cos y)^x => y log cos x = x log cos y **[0.5]**
    - Differentiating, (dy/dx) log cos x + y (-tan x) = log cos y + x (-tan y) dy/dx **[1]**
    - dy/dx = (y tan x + log cos y)/(x tan y + log cos x) **[0.5]**
- **Compartment 2024 · 65/S/2 · Q27B [3]: (b) If x^y = e^(x - y), prove that dy/dx = log x/{log (xe)}^2.**
    - (b) x^y = e^(x - y) => y log x = x - y => y = x/(log x + 1). **[1]**
    - => dy/dx = log x/(log x + 1)^2 = log x/{log (xe)}^2 **[2]**
- **Compartment 2023 · 65/C/1 · Q14 [1]: If (cos x)^y = (cos y)^x, then dy/dx is equal to : — A) (y tan x + log (cos y))/(x tan y - log (cos x)) | B) (x tan y + log (cos x))/(y tan x + log (cos y)) | C) (y tan x - log (cos y))/(x tan y - log (cos x)) | D) (y tan x + log (cos y))/(x tan y + log (cos x))**
    - (d) **[1]**

## 17. Parametric form: dy/dx = (dy/dt) ÷ (dx/dt) (§5.6)

- **Board 2026 · 65/2/1 · Q22 [2]: If x = a sin^3 t, y = b cos^3 t, then find dy/dx at t = pi/4.**
    - dx/dt = 3a sin^2 t cos t, dy/dt = -3b cos^2 t sin t **[1]**
    - dy/dx = -(b/a) cot t **[0.5]**
    - (dy/dx)_(t = pi/4) = -b/a **[0.5]**
- **Board 2026 · 65/2/2 · Q25 [2]: If x = sin t - cos t, y = sin t cos t, find dy/dx at t = pi/4.**
    - x = sin t - cos t => dx/dt = cos t + sin t **[0.5]**
    - y = sin t cos t => dy/dt = -sin^2 t + cos^2 t **[0.5]**
    - dy/dx = (-sin^2 t + cos^2 t)/(cos t + sin t) or cos t - sin t **[0.5]**
    - Therefore (dy/dx)_(t = pi/4) = 0 **[0.5]**
- **Board 2026 · 65/2/3 · Q23 [2]: If x = e^(sin^-1 t), y = e^(cos^-1 t), find dy/dx at t = 1/sqrt(2)**
    - x = e^(sin^-1 t) => dx/dt = e^(sin^-1 t) * 1/sqrt(1 - t^2); y = e^(cos^-1 t) => dy/dt = e^(cos^-1 t) * (-1)/sqrt(1 - t^2) **[1]**
    - Now, dy/dx = -e^(cos^-1 t)/e^(sin^-1 t) or -e^(cos^-1 t - sin^-1 t) **[0.5]**
    - (dy/dx)_(t = 1/sqrt(2)) = -1 **[0.5]**
- **Board 2026 · 65/3/1 · Q21 [2]: If x = t + 1/t and y = t - 1/t, find dy/dx at t = 2.**
    - x = t + 1/t => dx/dt = 1 - 1/t^2 **[0.5]**
    - y = t - 1/t => dy/dt = 1 + 1/t^2 **[0.5]**
    - dy/dx = (t^2 + 1)/(t^2 - 1) **[0.5]**
    - (dy/dx)_(t = 2) = 5/3 **[0.5]**
- **Board 2026 · 65/3/2 · Q24 [2]: If x = e^(t + 1/t) and y = e^(t - 1/t), then find dy/dx at t = -2.**
    - x = e^(t + 1/t) => dx/dt = (1 - 1/t^2) e^(t + 1/t) **[0.5]**
    - y = e^(t - 1/t) => dy/dt = (1 + 1/t^2) e^(t - 1/t) **[0.5]**
    - dy/dx = ((t^2 + 1)/(t^2 - 1)) . e^(t - 1/t)/e^(t + 1/t) **[0.5]**
    - [dy/dx]_(t = -2) = 5e/3 **[0.5]**
- **Board 2026 · 65/3/3 · Q22 [2]: If x = e^(sin^-1 t) and y = e^(cos^-1 t), then find dy/dx at t = 1/sqrt(2).**
    - x = e^(sin^-1 t) => dx/dt = (1/sqrt(1 - t^2)) e^(sin^-1 t) **[0.5]**
    - y = e^(cos^-1 t) => dy/dt = -(1/sqrt(1 - t^2)) e^(cos^-1 t) **[0.5]**
    - dy/dx = -e^(cos^-1 t)/e^(sin^-1 t) **[0.5]**
    - [dy/dx]_(t = 1/sqrt(2)) = -1 **[0.5]**
- **Board 2026 · 65/B · Q37(i) (VI paper) [1]: (i) If x = at^3, y = at^5, then find dy/dx.**
    - (i) dx/dt = 3at^2, dy/dt = 5at^4 => dy/dx = (5/3) t^2 **[1]**
- **Board 2026 · 65/B · Q37(ii) (VI paper) [1]: (ii) If x = t + 1/t and y = t - 1/t, then find dy/dx.**
    - (ii) dx/dt = 1 - 1/t^2, dy/dt = 1 + 1/t^2 => dy/dx = (t^2 + 1)/(t^2 - 1) **[1]**
- **Board 2026 · 65/B · Q37A(iii) (VI paper) [2]: (iii) (a) If x = 2 sin t + sin 2t and y = 2 cos t + cos 2t, then find dy/dx at t = pi/6.**
    - (iii)(a) dx/dt = 2 cos t + 2 cos 2t, dy/dt = -2 sin t - 2 sin 2t => dy/dx = -(sin 2t + sin t)/(cos t + cos 2t) **[1]**
    - (dy/dx)_(t = pi/6) = (sin (pi/3) + sin (pi/6))/(cos (pi/6) + cos (pi/3)) *[note: sic; the minus sign is missing: -(sin (pi/3) + sin (pi/6))/(cos (pi/6) + cos (pi/3))]* => dy/dx = -(sqrt(3)/2 + 1/2)/(sqrt(3)/2 + 1/2) = -1 **[1]**
- **Board 2026 · 65/B · Q37B(iii) (VI paper) [2]: (iii) (b) If x = a (cos t + log tan (t/2)), y = a sin t, then find dy/dx.**
    - (iii)(b) dx/dt = a(-sin t + (sec^2 (t/2))/(tan (t/2)) . (1/2)) = a(-sin t + 1/sin t) = a (cos^2 t)/(sin t) **[1]**
    - dy/dt = a cos t; dy/dx = sin t/cos t = tan t **[1]**
- **Compartment 2024 · 65/S/1 · Q7 [1]: If x = 3 cos theta and y = 5 sin theta, then dy/dx is equal to : — A) -(3/5) tan theta | B) -(5/3) cot theta | C) -(5/3) tan theta | D) -(3/5) cot theta**
    - (B) **[1]**
- **Compartment 2024 · 65/S/2 · Q7 [1]: If x = at^2 and y = 2at, then dy/dx is equal to : — A) 2at | B) 1/t | C) -1/t^2 | D) -1/(2at^3)**
    - (B) **[1]**
- **Board 2023 · 65/3/1 · Q25B [2]: (b) If x = a sin 2t, y = a(cos 2t + log tan t), then find dy/dx.** (also in 2 other sets)
    - Or: (b) dx/dt = 2a cos 2t **[0.5]**
    - dy/dt = 2a(-sin 2t + (sec^2 t)/(2 tan t)) = 2a (cos^2 2t)/(sin 2t) **[1]**
    - dy/dx = cot 2t **[0.5]**

## 18. Derivative of one function with respect to another: (du/dx) ÷ (dv/dx) (§5.6)

- **SQP 2026-27 · Q7 [1]: The derivative of cos^-1(2x^2 - 1) with respect to cos^-1(x) is — A) 2 | B) +/-1 | C) 1/2 | D) -3**
    - (A) **[1]**
- **Board 2026 · 65/4/1 · Q28B [3]: (b) Differentiate tan^-1 ((sqrt(1 + x^2) - sqrt(1 - x^2))/(sqrt(1 + x^2) + sqrt(1 - x^2))) with respect to cos^-1 x^2.** (also in 2 other sets)
    - Let y = tan^-1 ((sqrt(1 + x^2) - sqrt(1 - x^2))/(sqrt(1 + x^2) + sqrt(1 - x^2))) & put x^2 = cos theta; y = tan^-1 ((sqrt(1 + cos theta) - sqrt(1 - cos theta))/(sqrt(1 + cos theta) + sqrt(1 - cos theta))) **[0.5]**
    - y = tan^-1 ((cos (theta/2) - sin (theta/2))/(cos (theta/2) + sin (theta/2))) = tan^-1 (tan (pi/4 - theta/2)) **[1.5]**
    - Thus, y = (pi/4 - theta/2) => dy/dtheta = -1/2 **[1]**
- **Board 2026 · 65/5/1 · Q22A [2]: (a) Differentiate x^x with respect to x log x.** (also in 2 other sets)
    - (a) Let u = x^x and v = x log x **[0.5]**
    - du/dx = x^x (1 + log x) **[0.5]**
    - dv/dx = 1 + log x **[0.5]**
    - Therefore du/dv = x^x **[0.5]**
- **Compartment 2026 · 65/7/3 · Q14 [1]: Differential of log sin x with respect to sqrt(cos x) is : — A) -2 sqrt(cos x) . cot x . cosec x | B) sqrt(cos x) . cot x . cosec x | C) (2 sqrt(cos x))/(sin x) | D) 1/(sin x sqrt(cos x))**
    - (A) **[1]**
- **Compartment 2025 · 65/S/2 · Q6 [1]: The derivative of sin^-1 (2x^2 - 1) with respect to sin^-1 x is : — A) 2/x | B) 2 | C) sqrt(1 - x^2)/sqrt(1 - 4x^2) | D) 1 - x^2**
    - (B) **[1]**
- **Board 2024 · 65/5/1 · Q8 [1]: Derivative of e^(sin^2 x) with respect to cos x is : — A) sin x e^(sin^2 x) | B) cos x e^(sin^2 x) | C) -2 cos x e^(sin^2 x) | D) -2 sin^2 x cos x e^(sin^2 x)** (also in 2 other sets)
    - (C) **[1]**
- **Compartment 2023 · 65/C/2 · Q1 [1]: Derivative of tan^-1 (x/sqrt(1 - x^2)) with respect to sin^-1 (2x sqrt(1 - x^2)) is : — A) -1/4 | B) 1/2 | C) 2 | D) -1/2**
    - (b) **[1]**

## 19. Second derivative: its value, or a relation shown by substituting (§5.7)

- **Board 2026 · 65/5/1 · Q22B [2]: (b) If y = P cos ux + Q sin ux, show that d^2y/dx^2 + u^2y = 0.** (also in 2 other sets)
    - (b) dy/dx = -P u sin ux + Q u cos ux **[0.5]**
    - d^2y/dx^2 = -P u^2 cos ux - Q u^2 sin ux **[0.5]**
    - d^2y/dx^2 = -u^2 (P cos ux + Q sin ux) **[0.5]**
    - Therefore d^2y/dx^2 + u^2 y = 0 **[0.5]**
- **Compartment 2026 · 65/7/1 · Q22B [2]: (b) If 2y^3 + y = 2x, then show d^2y/dx^2 = -48y/(6y^2 + 1)^3.** (also in 2 other sets)
    - (b) As, 2y^3 + y = 2x => (6y^2 + 1) dy/dx = 2 **[0.5]**
    - Thus, dy/dx = 2/(6y^2 + 1) **[0.5]**
    - On again Differentiating w.r.t. x, we get d^2y/dx^2 = (-24y)/(6y^2 + 1)^2 x dy/dx **[0.5]**
    - d^2y/dx^2 = (-24y)/(6y^2 + 1)^2 x 2/(6y^2 + 1) = (-48y)/(6y^2 + 1)^3 **[0.5]**
- **Board 2025 · 65/B · Q33B (VI paper) [5]: (b) If y = x + tan x, then prove that cos^2 x d^2y/dx^2 - 2y + 2x = 0**
    - (b) y = x + tan x => dy/dx = 1 + sec^2 x **[2]**
    - => d^2y/dx^2 = 2 sec^2 x tan x **[1]**
    - => cos^2 x d^2y/dx^2 = 2 tan x **[1]**
    - => cos^2 x d^2y/dx^2 = 2x + 2 tan x - 2x => cos^2 x d^2y/dx^2 = 2y - 2x => cos^2 x d^2y/dx^2 - 2y + 2x = 0 **[1]**
- **Board 2023 · 65/1/1 · Q38(i) [2]: (i) Find the value of 'a'. *[note: given above this part in the paper: f(x) = a(x + 9)(x + 1)(x - 3), the path of a roller-coaster; it crosses the y-axis at (0, -1)]* *(figure in the paper: ask the instructor)*** (also in 2 other sets)
    - (i) -1 = a(-27) => a = 1/27 *[note: printed 1 + 1 in one cell; this row -1 = a(-27)]* **[1]**
    - (i) -1 = a(-27) => a = 1/27 *[note: printed 1 + 1 in one cell; this row a = 1/27]* **[1]**
- **Board 2023 · 65/1/1 · Q38(ii) [2]: (ii) Find f''(x) at x = 1. *[note: given above this part in the paper: f(x) = a(x + 9)(x + 1)(x - 3), the path of a roller-coaster; it crosses the y-axis at (0, -1)]* *(figure in the paper: ask the instructor)*** (also in 2 other sets)
    - (ii) f(x) = (1/27)(x + 9)(x + 1)(x - 3) = (1/27)(x^3 + 7x^2 - 21x - 27) *[note: the expanded form is printed below with no mark of its own]* **[0.5]**
    - f'(x) = (1/27)(3x^2 + 14x - 21) **[0.5]**
    - f''(x) = (6x + 14)/27 **[0.5]**
    - f''(1) = 20/27 **[0.5]**
- **Board 2023 · 65/5/1 · Q8 [1]: If x = A cos 4t + B sin 4t, then d^2x/dt^2 is equal to — A) x | B) -x | C) 16x | D) -16x** (also in 1 other set)
    - (d) **[1]**

## 20. Prove a second order relation: clear the root or fraction in dy/dx, then differentiate again (§5.7)

- **Board 2026 · 65/1/1 · Q34 [5]: If x = cos t, y = cos mt, prove that (1 - x^2) d^2y/dx^2 - x dy/dx + m^2y = 0.**
    - dx/dt = -sin t, dy/dt = -m * sin(mt) **[1]**
    - dy/dx = (m * sin(mt))/(sin t) or sin t dy/dx = m * sin(mt) **[1]**
    - => sin t d^2y/dx^2 + (dy/dx) cos t * dt/dx = m^2 cos(mt) * dt/dx **[2]**
    - => (1 - cos^2 t) d^2y/dx^2 - x dy/dx = -m^2 cos(mt) => (1 - x^2) d^2y/dx^2 - x dy/dx + m^2y = 0 **[1]**
- **Compartment 2026 · 65/B/7 · Q33 (VI paper) [5]: If x = sin t and y = sin pt, then prove that (1 - x^2) d^2y/dx^2 - x dy/dx + p^2 y = 0.**
    - Given x = sin t and y = sin pt => dx/dt = cos t and dy/dt = p cos pt **[1]**
    - So, dy/dx = (dy/dt)/(dx/dt) = (p cos pt)/(cos t) **[1]**
    - => cos t dy/dx = p cos pt **[0.5]**
    - Differentiating both sides w.r.t. x, we get cos t d^2y/dx^2 + (-sin t) (dt/dx) (dy/dx) = p^2 (-sin pt) dt/dx => cos t d^2y/dx^2 + (-sin t) (1/cos t) dy/dx = p^2 (-sin pt) (1/cos t) **[1.5]**
    - => cos^2 t d^2y/dx^2 + (-sin t) dy/dx = p^2 (-sin pt) **[0.5]**
    - => (1 - x^2) d^2y/dx^2 - x dy/dx + p^2 y = 0 **[0.5]**
- **Compartment 2025 · 65/B/S · Q33B (VI paper) [5]: (b) If y = (x + sqrt(1 + x^2))^n, then show that (1 + x^2) d^2y/dx^2 + x dy/dx = n^2 y.**
    - y = (x + sqrt(1 + x^2))^n => dy/dx = n(x + sqrt(1 + x^2))^(n-1) (1 + (2x)/(2 sqrt(1 + x^2))) => dy/dx = n(x + sqrt(1 + x^2))^(n-1) ((sqrt(1 + x^2) + x)/sqrt(1 + x^2)) **[2]**
    - => sqrt(1 + x^2) dy/dx = n(x + sqrt(1 + x^2))^n = ny **[1]**
    - Again, differentiating both sides w.r.t. x, we get sqrt(1 + x^2) d^2y/dx^2 + (2x)/(2 sqrt(1 + x^2)) dy/dx = n dy/dx **[1]**
    - => (1 + x^2) d^2y/dx^2 + x dy/dx = n sqrt(1 + x^2) dy/dx = n.ny = n^2 y. Hence Proved. **[1]**
- **Board 2024 · 65/5/3 · Q27 [3]: If y = (tan^-1 x)^2, show that (x^2 + 1)^2 d^2y/dx^2 + 2x(x^2 + 1) dy/dx = 2.**
    - y = (tan^-1 x)^2 => dy/dx = 2tan^-1 x/(1 + x^2) **[1.5]**
    - => (1 + x^2) dy/dx = 2tan^-1 x, differentiating with respect to 'x' => (1 + x^2)^2 d^2y/dx^2 + 2x(x^2 + 1) dy/dx = 2 *[note: the first equation of this line is printed with no mark of its own]* **[1.5]**
- **Compartment 2024 · 65/S/1 · Q22A [2]: (a) If y = (sin^-1 x)^2, then find (1 - x^2) d^2y/dx^2 - x dy/dx.** (also in 2 other sets)
    - (a) dy/dx = 2 sin^-1 x/sqrt(1 - x^2) => (1 - x^2)(dy/dx)^2 = 4y **[1]**
    - Differentiating with respect to 'x', we get (1 - x^2) 2 (dy/dx)(d^2y/dx^2) - 2x (dy/dx)^2 = 4 dy/dx **[0.5]**
    - => (1 - x^2) d^2y/dx^2 - x dy/dx = 2 **[0.5]**
- **Compartment 2024 · 65/S/3 · Q27A [3]: (a) If y = e^(a cos^-1 x), then show that (1 - x^2) d^2y/dx^2 - x dy/dx - a^2 y = 0.**
    - (a) dy/dx = e^(a cos^-1 x) (-a)/sqrt(1 - x^2) = -ay/sqrt(1 - x^2), squaring we get **[1.5]**
    - (dy/dx)^2 (1 - x^2) = a^2 y^2, differentiating again with respect to 'x'. *[note: no mark of its own]*; (1 - x^2) 2 (dy/dx)(d^2y/dx^2) + (dy/dx)^2 (-2x) = 2a^2 y dy/dx => (1 - x^2) d^2y/dx^2 - x dy/dx - a^2 y = 0 **[1.5]**
- **Board 2023 · 65/2/1 · Q25A [2]: (a) If y = sqrt(ax + b), prove that y (d^2y/dx^2) + (dy/dx)^2 = 0.** (also in 1 other set)
    - (a) y = sqrt(ax + b) => y^2 = ax + b; Differentiate with respect to 'x', 2y dy/dx = a *[note: the first line is printed with no mark of its own]* **[1]**
    - Differentiate with respect to 'x', 2y d^2y/dx^2 + 2(dy/dx)^2 = 0 => y d^2y/dx^2 + (dy/dx)^2 = 0 **[1]**
- **Board 2023 · 65/2/3 · Q25A [2]: (a) If y = sqrt(ax + b), then prove that y (d^2y/dx^2) + (dy/dx)^2 = 0.**
    - (a) y = sqrt(ax + b) => y^2 = ax + b; Differentiate with respect to 'x', 2y dy/dx = a *[note: the first line is printed with no mark of its own]* **[1]**
    - Differentiate with respect to 'x', 2y d^2y/dx^2 + 2(dy/dx)^2 = 0 => y d^2y/dx^2 + (dy/dx)^2 = 0 **[1]**
- **Compartment 2023 · 65/B/C · Q23 (VI paper) [2]: If y = x^x, prove that d^2y/dx^2 - (1/y)(dy/dx)^2 - y/x = 0.**
    - y = x^x => log y = x log x, differentiating with respect to 'x', we get; dy/dx = y(1 + log x), differentiating with respect to 'x', we get *[note: the first line is printed with no mark of its own]* **[1]**
    - d^2y/dx^2 = y/x + (1 + log x) dy/dx => d^2y/dx^2 = y/x + (1/y)(dy/dx)^2 => d^2y/dx^2 - (1/y)(dy/dx)^2 - y/x = 0 **[1]**

## 21. Second derivative in parametric form: d/dt(dy/dx) ÷ (dx/dt) (§5.7)

- **SQP 2026-27 · Q28A [3]: If x = sin^3 t, y = cos^3 t, Evaluate d^2y/dx^2 at (1/(2sqrt(2)), 1/(2sqrt(2))).**
    - dx/dt = 3 sin^2 t cos t and dy/dt = -3 cos^2 t sin t; dy/dx = (dy/dt)/(dx/dt) = -cot t **[1]**
    - d^2y/dx^2 = d/dt(dy/dx) . dt/dx = cosec^2 t (1/(3 sin^2 t cos t)) = (1/3)(sec t . cosec^4 t) **[1]**
    - At the point (1/(2sqrt(2)), 1/(2sqrt(2))), sin^3 t = 1/(2sqrt(2)) => t = pi/4; d^2y/dx^2 at t = pi/4 = (4sqrt(2))/3 **[1]**
- **Board 2026 · 65/1/2 · Q32 [5]: If x = 3 sin t - sin 3t, y = 3 cos t - cos 3t find dy/dx and prove that d^2y/dx^2 = (-cosec^3 2t * cosec t)/3**
    - dx/dt = 3cos t - 3cos 3t **[1]**
    - dy/dt = -3sin t + 3sin 3t **[1]**
    - dy/dx = 3(sin 3t - sin t)/(3(cos t - cos 3t)) **[0.5]**
    - = (2cos 2t sin t)/(2sin 2t sin t) = cot 2t **[0.5]**
    - d^2y/dx^2 = -2cosec^2 2t * dt/dx **[1]**
    - = -(2cosec^2 2t)/(6sin 2t sin t) = -(cosec^3 2t cosec t)/3 **[1]**
- **Board 2026 · 65/1/3 · Q35 [5]: If x = a(sin t - t cos t) and y = b(cos t + t sin t), then find dy/dx and d^2y/dx^2.**
    - dx/dt = a(cos t + t sin t - cos t) = at sin t **[1]**
    - dy/dt = b(-sin t + t cos t + sin t) = bt cos t **[1]**
    - dy/dx = (bt cos t)/(at sin t) = (b/a) cot(t) **[1]**
    - d^2y/dx^2 = -(b/a) cosec^2 t * dt/dx **[1]**
    - = -(b/a) cosec^2 t * 1/(at sin t) or -(b cosec^3 t)/(a^2 t) **[1]**
- **Compartment 2025 · 65/S/1 · Q7 [1]: If x = t^3 and y = t^2, then d^2y/dx^2 at t = 1 is : — A) 3/2 | B) -2/9 | C) -3/2 | D) -2/3**
    - (B) **[1]**
- **Compartment 2025 · 65/S/3 · Q8 [1]: If x = sin t and y = cos t, then d^2y/dx^2 at t = pi/4 is : — A) -1 | B) 2 | C) 2 sqrt(2) | D) -2 sqrt(2)**
    - (D) **[1]**
- **Board 2024 · 65/5/1 · Q27 [3]: If x = a sin^3 theta, y = b cos^3 theta, then find d^2y/dx^2 at theta = pi/4.**
    - dx/dtheta = 3a sin^2 theta cos theta, dy/dtheta = -3b cos^2 theta sin theta **[1]**
    - => dy/dx = (-3b cos^2 theta sin theta)/(3a sin^2 theta cos theta) = -(b/a) cot theta **[0.5]**
    - => d^2y/dx^2 = (b/a) cosec^2 theta dtheta/dx = (b/a) cosec^2 theta . 1/(3a sin^2 theta cos theta) = (b/(3a^2)) sec theta cosec^4 theta **[1]**
    - => d^2y/dx^2 ]_(theta = pi/4) = 4 sqrt(2) b/(3a^2) **[0.5]**
- **Board 2024 · 65/B · Q26 (VI paper) [3]: If x = a cos theta and y = b sin theta, then prove that d^2y/dx^2 = -b^4/(a^2 y^3).**
    - dx/dtheta = -a sin theta, dy/dtheta = b cos theta => dy/dx = -(b/a) cot theta **[1.5]**
    - d^2y/dx^2 = -(b/a)(-cosec^2 theta). dtheta/dx = (b/a) cosec^2 theta (-1/(a sin theta)) = -b/(a^2 sin^3 theta) **[1]**
    - = -b^4/(a^2 y^3) **[0.5]**
- **Board 2023 · 65/5/3 · Q21B [2]: (b) If x = a cos t and y = b sin t, then find d^2y/dx^2.**
    - Given x = a cos t and y = b sin t, we have dx/dt = -a sin t and dy/dt = b cos t; therefore dy/dx = (dy/dt) . (dt/dx) = (b cos t)/(-a sin t) = -(b/a) cot t **[1]**
    - d^2y/dx^2 = d/dt (-(b/a) cot t) . dt/dx **[0.5]**
    - = (b/a) cosec^2 t . 1/(-a sin t) = -(b/a^2) . 1/(sin^3 t) or -(b/a^2) cosec^3 t *[note: the line = (b/a) cosec^2 t . 1/(-a sin t) is printed with no mark of its own]* **[0.5]**
- **Compartment 2023 · 65/C/1 · Q17 [1]: If x = a cos theta + b sin theta, y = a sin theta - b cos theta, then which one of the following is true ? — A) y^2 d^2y/dx^2 - x dy/dx + y = 0 | B) y^2 d^2y/dx^2 + x dy/dx + y = 0 | C) y^2 d^2y/dx^2 + x dy/dx - y = 0 | D) y^2 d^2y/dx^2 - x dy/dx - y = 0** (also in 2 other sets)
    - (a) **[1]**

## Reserved for mocks: don't use

- 2024-6511-Q03, 2024-6511-Q13, 2024-6511-Q21A, 2024-6511-Q21B, 2024-6511-Q27A, 2024-6511-Q27B, 2024-6511-Q36-ii
- 2024-6512-Q07, 2024-6512-Q15, 2024-6512-Q24A, 2024-6512-Q24B, 2024-6512-Q31A, 2024-6512-Q31B, 2024-6512-Q38-ii
- 2024-6513-Q01, 2024-6513-Q09, 2024-6513-Q22A, 2024-6513-Q22B, 2024-6513-Q29A, 2024-6513-Q29B, 2024-6513-Q37-ii
- 2024-6521-Q04, 2024-6521-Q13, 2024-6521-Q22A, 2024-6521-Q22B, 2024-6521-Q26A, 2024-6521-Q26B
- 2024-6522-Q07, 2024-6522-Q16, 2024-6522-Q25A, 2024-6522-Q25B, 2024-6522-Q30A, 2024-6522-Q30B
- 2024-6523-Q01, 2024-6523-Q10, 2024-6523-Q23A, 2024-6523-Q23B, 2024-6523-Q28A, 2024-6523-Q28B
- 2024-6531-Q04, 2024-6531-Q14, 2024-6531-Q22A, 2024-6531-Q22B, 2024-6531-Q26A, 2024-6531-Q26B
- 2024-6532-Q02, 2024-6532-Q10, 2024-6532-Q25A, 2024-6532-Q25B, 2024-6532-Q30A, 2024-6532-Q30B
- 2024-6533-Q02, 2024-6533-Q10, 2024-6533-Q23A, 2024-6533-Q23B, 2024-6533-Q28A, 2024-6533-Q28B
- 2024-6541-Q06, 2024-6541-Q07, 2024-6541-Q22A, 2024-6541-Q22B, 2024-6541-Q26
- 2024-6542-Q06, 2024-6542-Q07, 2024-6542-Q24A, 2024-6542-Q24B, 2024-6542-Q26
- 2024-6543-Q06, 2024-6543-Q07, 2024-6543-Q21A, 2024-6543-Q21B, 2024-6543-Q26
- 2025-6511-Q05, 2025-6511-Q20, 2025-6511-Q21A, 2025-6511-Q21B, 2025-6511-Q32A, 2025-6511-Q32B
- 2025-6512-Q07, 2025-6512-Q20, 2025-6512-Q23A, 2025-6512-Q23B, 2025-6512-Q32A, 2025-6512-Q32B
- 2025-6513-Q10, 2025-6513-Q19, 2025-6513-Q25A, 2025-6513-Q25B, 2025-6513-Q34A, 2025-6513-Q34B
- 2025-6521-Q14, 2025-6521-Q25A, 2025-6521-Q25B, 2025-6521-Q29A, 2025-6521-Q29B
- 2025-6522-Q06, 2025-6522-Q23A, 2025-6522-Q23B, 2025-6522-Q26A, 2025-6522-Q26B
- 2025-6523-Q16, 2025-6523-Q23A, 2025-6523-Q23B, 2025-6523-Q26A, 2025-6523-Q26B
- 2025-6541-Q04, 2025-6541-Q08, 2025-6541-Q12, 2025-6541-Q27A, 2025-6541-Q27B
- 2025-6542-Q04, 2025-6542-Q09, 2025-6542-Q13
- 2025-6543-Q03, 2025-6543-Q04, 2025-6543-Q15, 2025-6543-Q30A, 2025-6543-Q30B
- 2025-6551-Q05, 2025-6551-Q09, 2025-6551-Q23A, 2025-6551-Q23B, 2025-6551-Q34A, 2025-6551-Q34B
- 2025-6552-Q01, 2025-6552-Q13, 2025-6552-Q25A, 2025-6552-Q25B, 2025-6552-Q35A, 2025-6552-Q35B
- 2025-6553-Q04, 2025-6553-Q10, 2025-6553-Q24A, 2025-6553-Q24B, 2025-6553-Q34A, 2025-6553-Q34B
- 2025-6561-Q06, 2025-6561-Q07, 2025-6561-Q08, 2025-6561-Q09, 2025-6561-Q22A, 2025-6561-Q22B, 2025-6561-Q27A, 2025-6561-Q27B
- 2025-6562-Q05, 2025-6562-Q06, 2025-6562-Q08, 2025-6562-Q21A, 2025-6562-Q21B, 2025-6562-Q29A, 2025-6562-Q29B
- 2025-6563-Q01, 2025-6563-Q07, 2025-6563-Q08, 2025-6563-Q24A, 2025-6563-Q24B, 2025-6563-Q30A, 2025-6563-Q30B
- 2025-6571-Q08, 2025-6571-Q09, 2025-6571-Q19, 2025-6571-Q23A, 2025-6571-Q23B, 2025-6571-Q28
- 2025-6572-Q08, 2025-6572-Q11, 2025-6572-Q19, 2025-6572-Q25A, 2025-6572-Q25B, 2025-6572-Q28
- 2025-6573-Q07, 2025-6573-Q08, 2025-6573-Q19, 2025-6573-Q21A, 2025-6573-Q21B, 2025-6573-Q28
