# Maths · Chapter 7 Integrals · Chapter Bank

*Every usable board question of the chapter, grouped by idea, with its scheme lines word for word (2026-12-15; based on 3 mined years, 2024, 2025, 2026). Reserved questions are listed by uid only. Text in *[note: …]* inside a scheme line is the miner's reading note (what the scheme drew, how its marks were printed), not the board's words.*


## 1. Integration as the reverse of differentiation: simplify, then use standard forms (§7.2)

- **Board 2026 · 65/B · Q8 (VI paper) [1]: int (cos 2x)/(sin^2 x cos^2 x) dx is equal to : — A) cot x + tan x + C | B) -cot x + sec x + C | C) -cot x + tan x + C | D) -(tan x + cot x) + C**
    - (D) **[1]**
- 2025-6512-Q03: reserved for mocks: don't use
- 2025-6522-Q03: reserved for mocks: don't use
- 2025-6541-Q14: reserved for mocks: don't use
- 2025-6543-Q14: reserved for mocks: don't use
- 2025-6551-Q11: reserved for mocks: don't use
- 2025-6552-Q11: reserved for mocks: don't use
- 2025-6553-Q11: reserved for mocks: don't use
- 2025-6571-Q12: reserved for mocks: don't use
- 2024-6523-Q12: reserved for mocks: don't use
- **Board 2024 · 65/B · Q14 (VI paper) [1]: int cos 2x/(sin^2 x cos^2 x) dx is equal to : — A) cot x + tan x + c | B) -cot x + tan x + c | C) cot x - tan x + c | D) -cot x - tan x + c**
    - (D) **[1]**

## 2. Find a function from its derivative and a given value (§7.2)

- **Board 2026 · 65/2/1 · Q28 [3]: If d/dx (F(x)) = 1/(e^x + 1), then find F(x) given that F(0) = log (1/2).** (also in 2 other sets)
    - d/dx(F(x)) = 1/(e^x + 1) => F(x) = int 1/(e^x + 1) dx **[1]**
    - = int e^-x/(1 + e^-x) dx = -log(1 + e^-x) + C **[1]**
    - Now, F(0) = -log 2 + C => log(1/2) + log 2 = C => C = 0 **[0.5]**
    - Therefore F(x) = -log(1 + e^-x) **[0.5]**
- 2025-6561-Q10: reserved for mocks: don't use
- **Compartment 2025 · 65/S/1 · Q11 [1]: If d/dx f(x) = 3x^2 - 3/x^4 such that f(1) = 0, then f(x) is : — A) 6x + 12/x^5 | B) x^4 - 1/x^3 + 2 | C) x^3 + 1/x^3 - 2 | D) x^3 + 1/x^3 + 2** (also in 2 other sets)
    - (C) **[1]**
- 2024-6531-Q23B: reserved for mocks: don't use

## 3. Substitution t = g(x) (§7.3)

- **SQP 2026-27 · Q21A [2]: Evaluate int 1/(x sqrt(x^6 - 1)) dx**
    - Let x^6 - 1 = t^2 => 6x^5 dx = 2t dt (after I = int 1/(x sqrt(x^6 - 1)) dx = (1/6) int (6x^5)/(x^6 sqrt(x^6 - 1)) dx) **[0.5]**
    - I = (1/3) int 1/(t^2 + 1) dt = (1/3) tan^-1(sqrt(x^6 - 1)) + C *[note: printed 1+½ in one cell; this row the integral in t]* **[1]**
    - I = (1/3) int 1/(t^2 + 1) dt = (1/3) tan^-1(sqrt(x^6 - 1)) + C *[note: printed 1+½ in one cell; this row the result]* **[0.5]**
- **Board 2026 · 65/1/1 · Q8 [1]: If int (3ax)/(b^2 + c^2x^2) dx = A log|b^2 + c^2x^2| + K, then the value of A is — A) 3a | B) (3a)/(2b^2) | C) (3a)/(b^2c^2) | D) (3a)/(2c^2)** (also in 2 other sets)
    - (D) **[1]**
- **Board 2026 · 65/3/1 · Q26A [3]: (a) Find : int dx/(x^(1/2) + x^(1/3))** (also in 2 other sets)
    - Put x = t^6 => dx = 6t^5 dt **[1]**
    - int dx/(x^(1/2) + x^(1/3)) = 6 int t^5/(t^3 + t^2) dt = 6 int t^3/(t + 1) dt = 6 int (t^2 - t + 1 - 1/(t + 1)) dt **[1]**
    - = 6(t^3/3 - t^2/2 + t - log |t + 1|) + c = 2x^(1/2) - 3x^(1/3) + 6x^(1/6) - 6log|x^(1/6) + 1| + c **[1]**
- **Compartment 2026 · 65/B/7 · Q6 [1]: int x sin^3 x^2 cos x^2 dx is equal to : — A) (1/8) sin^4 x^2 + C | B) (1/4) sin^4 x^2 + C | C) (1/2) sin^4 x^2 + C | D) (1/8) sin^4 x + C**
    - (A) **[1]**
- **Compartment 2026 · 65/B/7 · Q23 [2]: Find : int sec^3 (3x + 2) tan (3x + 2) dx**
    - Let sec(3x + 2) = t => 3 sec(3x + 2) tan(3x + 2) dx = dt **[0.5]**
    - So int sec^3 (3x + 2) tan(3x + 2) dx = (1/3) int t^2 dt **[0.5]**
    - = (1/9) t^3 + C = (1/9) sec^3 (3x + 2) + C **[1]**
- 2025-6511-Q28B: reserved for mocks: don't use
- 2025-6542-Q34B: reserved for mocks: don't use
- 2025-6542-Q34A: reserved for mocks: don't use
- 2025-6543-Q26: reserved for mocks: don't use
- **Compartment 2025 · 65/B/S · Q27A [3]: (a) Find : int sin^3 x . cos^4 x dx**
    - int sin^3 x cos^4 x dx = int (1 - cos^2 x) cos^4 x sin x dx **[0.5]**
    - = -int (1 - t^2) t^4 dt (putting cos x = t) = -int (t^4 - t^6) dt = int (t^6 - t^4) dt **[1]**
    - = t^7/7 - t^5/5 + C **[1]**
    - = (1/7) cos^7 x - (1/5) cos^5 x + C **[0.5]**
- **Compartment 2025 · 65/S/1 · Q10 [1]: int (3 cos sqrt(x))/sqrt(x) dx is equal to : — A) -6 sin sqrt(x) + C | B) -6 cos sqrt(x) + C | C) 6 cos sqrt(x) + C | D) 6 sin sqrt(x) + C**
    - (D) **[1]**
- **Compartment 2025 · 65/S/2 · Q12 [1]: int (tan^2 sqrt(x))/sqrt(x) dx is equal to : — A) sec sqrt(x) + C | B) 2 sqrt(x) tan x - x + C | C) 2 (tan sqrt(x) - sqrt(x)) + C | D) 2 tan sqrt(x) - x + C**
    - (C) **[1]**
- **Compartment 2025 · 65/S/3 · Q13 [1]: int (cot sqrt(x))/sqrt(x) dx is equal to : — A) log sin sqrt(x) + C | B) (log sin sqrt(x))/(2 sqrt(x)) + C | C) 2 log sin sqrt(x) + C | D) (log sin sqrt(x))/sqrt(x) + C**
    - (C) **[1]**
- 2024-6511-Q23A: reserved for mocks: don't use
- 2024-6511-Q23B: reserved for mocks: don't use
- **Board 2024 · 65/5/1 · Q11 [1]: int 1/(x(log x)^2) dx is equal to : — A) 2 log (log x) + c | B) -1/(log x) + c | C) (log x)^3/3 + c | D) 3/(log x)^3 + c**
    - (B) **[1]**
- **Board 2024 · 65/B · Q25 (VI paper) [2]: Find : int cosec^3 (3x + 1) cot (3x + 1) dx**
    - I = int cosec^3(3x + 1) cot(3x + 1) dx; Put cosec (3x + 1) = t, -cosec (3x + 1) cot(3x + 1) dx = (1/3) dt **[1]**
    - I = -(1/3) int t^2 dt = -(1/9) t^3 + c **[0.5]**
    - = -(1/9) cosec^3(3x + 1) + c **[0.5]**

## 4. Simplify with a trig identity first, then integrate (§7.3)

- **Board 2026 · 65/2/2 · Q1 [1]: int dx/(1 + cos x) is equal to — A) (1/2) tan(x/2) + C | B) (-1/2) cot(x/2) + C | C) -cot(x/2) + C | D) tan(x/2) + C**
    - (D) **[1]**
- **Board 2026 · 65/2/3 · Q12 [1]: int dx/(sec x + tan x) is equal to — A) log |sec x + tan x| + C | B) log |sec x - tan x| + C | C) log |1 + cos x| + C | D) log |1 + sin x| + C**
    - (D) **[1]**
- **Board 2026 · 65/5/1 · Q10 [1]: int 1/sqrt(1 + cos 2x) dx is equal to : — A) log cos x + C | B) (1/sqrt(2)) log |sec x + tan x| + C | C) (1/sqrt(2)) log |sec x - tan x| + C | D) log sin 2x + C**
    - (B) **[1]**
- **Board 2026 · 65/5/2 · Q10 [1]: int sqrt((1 - cos 2x)/(1 + cos 2x)) dx is equal to : — A) log |sec^2 x| + C | B) log |cos x| + C | C) log |1 + cos 2x| + C | D) log |sec x| + C**
    - (D) **[1]**
- **Board 2026 · 65/5/3 · Q10 [1]: int sqrt((1 + cos x)/(1 - cos x)) dx is equal to : — A) 2 log |sin (x/2)| + C | B) (1/2) log |sin 2x| + C | C) log |1 - cos 2x| + C | D) log |1 + cos 2x| + C**
    - (A) **[1]**
- 2025-6512-Q30A: reserved for mocks: don't use
- 2025-6521-Q22: reserved for mocks: don't use
- 2025-6542-Q28: reserved for mocks: don't use
- 2024-6531-Q23A: reserved for mocks: don't use
- 2024-6531-Q29B: reserved for mocks: don't use

## 5. Substitutions with e^x and 2^x (§7.3)

- **SQP 2026-27 · Q12 [1]: If int 1/(1 + e^(2x)) dx = x - P log(1 + e^(2x)) + C, then 'P' is equal to — A) -1/2 | B) -1/3 | C) 1/3 | D) 1/2**
    - (D) **[1]**
- 2025-6511-Q10: reserved for mocks: don't use
- 2024-6521-Q24: reserved for mocks: don't use
- **Board 2024 · 65/5/1 · Q24A [2]: (a) Find : int cos^3 x e^(log sin x) dx** (also in 2 other sets)
    - (a) int cos^3 x e^(log sin x) dx = int cos^3 x . sin x dx, Assuming cos x = t and sin x dx = - dt **[1]**
    - = -int t^3 dt **[0.5]**
    - = -t^4/4 + C = -cos^4 x/4 + C **[0.5]**
- **Compartment 2024 · 65/S/2 · Q11 [1]: int e^(3 log x) (x^4 + 1)^-1 dx is equal to : — A) (1/4) log (x^4 + 1) + C | B) (1/4) log (1/(x^4 + 1)) + C | C) x^3/(x^4 + 1) + C | D) e^x/(x^4 + 1) + C**
    - (A) **[1]**

## 6. Special integrals with a square root: ∫ dx/√(ax² + bx + c) and ∫ (px + q)/√(…) (§7.4)

- **SQP 2026-27 · Q21B [2]: Evaluate int (cos x - sin x)/sqrt(sin(2x)) dx**
    - I = int (cos x - sin x)/sqrt(sin(2x)) dx = int (cos x - sin x)/sqrt(1 + sin(2x) - 1) dx = int (cos x - sin x)/sqrt((sin x + cos x)^2 - 1) dx **[0.5]**
    - Let sin x + cos x = t => (cos x - sin x) dx = dt **[0.5]**
    - I = int 1/sqrt(t^2 - 1) dt = log|t + sqrt(t^2 - 1)| + C **[0.5]**
    - = log|sin x + cos x + sqrt((sin x + cos x)^2 - 1)| + C = log|sin x + cos x + sqrt(sin(2x))| + C **[0.5]**
- **Board 2026 · 65/1/1 · Q27A [3]: Find int sqrt((x + 2)/(x - 2)) dx** (also in 2 other sets)
    - I = int sqrt((x + 2)/(x - 2)) dx = int sqrt((x + 2)/(x - 2) * (x + 2)/(x + 2)) dx = int (x + 2)/sqrt(x^2 - 4) dx **[1]**
    - = (1/2) int 2x/sqrt(x^2 - 4) dx + 2 int 1/sqrt(x^2 - 4) dx **[1]**
    - I_1 = (1/2) int 2x/sqrt(x^2 - 4) dx = (1/2) int dt/sqrt(t) [(x^2 - 4) = t => 2x dx = dt] = sqrt(t) = sqrt(x^2 - 4) **[0.5]**
    - I_2 = 2 int 1/sqrt(x^2 - 4) dx = 2log|x + sqrt(x^2 - 4)|; I = I_1 + I_2 = sqrt(x^2 - 4) + 2log|x + sqrt(x^2 - 4)| + C **[0.5]**
- **Board 2026 · 65/2/1 · Q26 [3]: Find : int (x + 2)/sqrt(9x - x^2) dx**
    - I = int (x + 2)/sqrt(9x - x^2) dx; Let x + 2 = A(9 - 2x) + B => A = -1/2, B = 13/2 **[1]**
    - I = -(1/2) int (9 - 2x)/sqrt(9x - x^2) dx + (13/2) int 1/sqrt(9x - x^2) dx = -(1/2)(2 sqrt(9x - x^2)) + (13/2) int 1/sqrt((9/2)^2 - (x - 9/2)^2) dx **[1]**
    - = -sqrt(9x - x^2) + (13/2) sin^-1((2x - 9)/9) + C **[1]**
- **Board 2026 · 65/2/2 · Q30 [3]: Find : int (2x + 1)/sqrt(6x + x^2) dx**
    - I = int (2x + 1)/sqrt(6x + x^2) dx; Let 2x + 1 = A(6 + 2x) + B => A = 1, B = -5; Therefore I = int (6 + 2x)/sqrt(6x + x^2) dx - 5 int 1/sqrt(6x + x^2) dx **[1]**
    - = 2 sqrt(6x + x^2) - 5 int 1/sqrt((x + 3)^2 - 3^2) dx **[1]**
    - = 2 sqrt(6x + x^2) - 5 log|(x + 3) + sqrt(6x + x^2)| + C **[1]**
- **Board 2026 · 65/2/3 · Q27 [3]: Find : int (3x - 1)/sqrt(x^2 - 4x) dx**
    - I = int (3x - 1)/sqrt(x^2 - 4x) dx; Put 3x - 1 = A(2x - 4) + B => A = 3/2, B = 5; Therefore I = (3/2) int (2x - 4)/sqrt(x^2 - 4x) dx + 5 int 1/sqrt(x^2 - 4x) dx **[1]**
    - = 3 sqrt(x^2 - 4x) + 5 int 1/sqrt((x - 2)^2 - 2^2) dx **[1]**
    - = 3 sqrt(x^2 - 4x) + 5 log|(x - 2) + sqrt(x^2 - 4x)| + C **[1]**
- **Board 2026 · 65/3/2 · Q3 [1]: int dx/sqrt(e^(-2x) - 1) is equal to — A) sin^-1 e^-x + C | B) log|e^-x + sqrt(e^(-2x) - 1)| + C | C) sin^-1 e^x + C | D) log|e^-x - sqrt(e^(-2x) - 1)| + C**
    - (C) **[1]**
- **Board 2026 · 65/3/3 · Q14 [1]: int cos x/sqrt(sin^2 x + 1) dx is equal to — A) tan^-1 (sin x) + C | B) sin^-1 (sin x) + C | C) log|sin x + sqrt(1 + sin^2 x)| + C | D) log|sin x - sqrt(sin^2 x + 1)| + C**
    - (C) **[1]**
- **Board 2026 · 65/4/1 · Q9 [1]: int dx/sqrt(25 - 16x^2) is equal to : — A) (1/5) sin^-1 4x + C | B) (1/25) sin^-1 16x + C | C) (1/4) sin^-1 (4x/5) + C | D) (1/16) sin^-1 (4x/5) + C** (also in 2 other sets)
    - (C) **[1]**
- **Board 2026 · 65/5/1 · Q27B [3]: (b) Evaluate : int_0^2 1/sqrt(x^2 + 2x + 3) dx** (also in 2 other sets)
    - (b) I = int_0^2 1/sqrt(x^2 + 2x + 3) dx = int_0^2 1/sqrt((x + 1)^2 + 2) dx **[1]**
    - = [log (x + 1 + sqrt(x^2 + 2x + 3))]_0^2 **[1]**
    - = log (3 + sqrt(11)) - log (1 + sqrt(3)) or log ((3 + sqrt(11))/(1 + sqrt(3))) **[1]**
- **Compartment 2026 · 65/7/1 · Q32 [5]: Evaluate : int_(pi/6)^(pi/3) (sin x + cos x)/sqrt(sin 2x) dx**
    - Let I = int_(pi/6)^(pi/3) (sin x + cos x)/sqrt(sin 2x) dx. Put sin x - cos = t *[note: sic; sin x - cos x = t]* => (sin x + cos x) dx = dt **[1]**
    - when x = pi/6, t = (1 - sqrt(3))/2 and when x = pi/3, t = (sqrt(3) - 1)/2 **[1]**
    - Now cos x - sin x = t *[note: sic; t = sin x - cos x was put; squaring either gives sin 2x = 1 - t^2]* on squaring gives sin 2x = 1 - t^2. Therefore I = int_((1 - sqrt(3))/2)^((sqrt(3) - 1)/2) dt/sqrt(1 - t^2) **[1]**
    - = [sin^-1 t]_((1 - sqrt(3))/2)^((sqrt(3) - 1)/2) **[1]**
    - = 2 sin^-1 ((sqrt(3) - 1)/2) **[1]**
- **Board 2026 · 65/B · Q27A (VI paper) [3]: (a) Find : int x/sqrt(7 - 6x - x^2) dx**
    - Let I = int x/sqrt(7 - 6x - x^2) dx; I = (-1/2) int (-2x - 6)/sqrt(7 - 6x - x^2) dx - 3 int 1/sqrt(7 - 6x - x^2) dx **[1]**
    - I = (-1/2)(2 sqrt(7 - 6x - x^2)) - 3 int 1/sqrt(4^2 - (x + 3)^2) dx **[1]**
    - I = -sqrt(7 - 6x - x^2) - 3 sin^-1 ((x + 3)/4) + c **[1]**
- **Compartment 2026 · 65/B/7 · Q28A [3]: (a) Find : int e^x/sqrt(5 - 4e^x - e^(2x)) dx**
    - (a) Let e^x = t => e^x dx = dt **[0.5]**
    - Then int e^x/sqrt(5 - 4e^x - e^(2x)) dx = int 1/sqrt(3^2 - (t + 2)^2) dt **[1]**
    - = sin^-1 ((t + 2)/3) + C **[1]**
    - = sin^-1 ((e^x + 2)/3) + C **[0.5]**
- 2025-6521-Q31: reserved for mocks: don't use
- 2025-6523-Q33: reserved for mocks: don't use
- 2025-6571-Q14: reserved for mocks: don't use
- 2025-6572-Q14: reserved for mocks: don't use
- **Compartment 2025 · 65/S/1 · Q27A [3]: (a) Find : int sqrt(4x^2 - 4x + 10) dx** (also in 1 other set)
    - I = int sqrt(4x^2 - 4x + 10) dx = int sqrt((2x - 1)^2 + (3)^2) dx **[1]**
    - = (1/2)[((2x - 1)/2) sqrt(4x^2 - 4x + 10) + (9/2) log |(2x - 1) + sqrt(4x^2 - 4x + 10)|] + C (printed 1+1 in one cell; this row the first term, ((2x - 1)/2) sqrt(4x^2 - 4x + 10)) **[1]**
    - = (1/2)[((2x - 1)/2) sqrt(4x^2 - 4x + 10) + (9/2) log |(2x - 1) + sqrt(4x^2 - 4x + 10)|] + C *[note: printed 1+1 in one cell; this row the second term, (9/2) log |(2x - 1) + sqrt(4x^2 - 4x + 10)|]* **[1]**
- 2024-6512-Q32B: reserved for mocks: don't use
- 2024-6541-Q28: reserved for mocks: don't use
- **Board 2024 · 65/5/2 · Q12 [1]: The integral int dx/sqrt(9 - 4x^2) is equal to : — A) (1/6) sin^-1(2x/3) + c | B) (1/2) sin^-1(2x/3) + c | C) sin^-1(2x/3) + c | D) (3/2) sin^-1(2x/3) + c**
    - (B) **[1]**
- **Compartment 2024 · 65/S/1 · Q28B [3]: (b) Find : int ((5x - 3)/sqrt(1 + 4x - 2x^2)) dx** (also in 2 other sets)
    - (b) int (5x - 3)/sqrt(1 + 4x - 2x^2) dx = -(5/4) int (-4x + 4)/sqrt(1 + 4x - 2x^2) dx + sqrt(2) int 1/sqrt((sqrt(3/2))^2 - (x - 1)^2) dx **[1.5]**
    - = -(5/2) sqrt(1 + 4x - 2x^2) + sqrt(2) sin^-1 (sqrt(2/3)(x - 1)) + c **[1.5]**
- **Compartment 2024 · 65/S/1 · Q28A [3]: (a) Find : int dx/(cos x sqrt(cos 2x))** (also in 2 other sets)
    - (a) int dx/(cos x sqrt(cos 2x)) = int dx/(cos x sqrt(cos^2 x - sin^2 x)) **[0.5]**
    - = int sec^2 x/sqrt(1 - tan^2 x) dx **[1]**
    - = int 1/sqrt(1 - t^2) dt, using tan x = t, sec^2 x . dx = dt **[0.5]**
    - = sin^-1 t + c = sin^-1 (tan x) + c **[1]**

## 7. Special integrals ∫ dx/(ax² + bx + c) and ∫ (px + q)/(ax² + bx + c) (§7.4)

- **Board 2026 · 65/2/1 · Q37(ii) [1]: (ii) Integrate the function obtained in (i) with respect to x. *(figure in the paper: ask the instructor)*** (also in 2 other sets)
    - (ii) int y dx = int (3/4) sqrt(16 - x^2) dx = (3/4)[(x/2) sqrt(16 - x^2) + 8 sin^-1(x/4)] + C **[1]**
- **Board 2026 · 65/3/1 · Q28B [3]: (b) Find : int (x + 3)/(x^2 + 4x + 5) dx** (also in 2 other sets)
    - int (x + 3)/(x^2 + 4x + 5) dx = (1/2) int ((2x + 4) + 2)/(x^2 + 4x + 5) dx = (1/2) int (2x + 4)/(x^2 + 4x + 5) dx + int 1/(x^2 + 4x + 5) dx **[1]**
    - = (1/2) log|x^2 + 4x + 5| + int 1/((x + 2)^2 + 1) dx **[1]**
    - = (1/2) log|x^2 + 4x + 5| + tan^-1(x + 2) + c **[1]**
- **Board 2026 · 65/3/1 · Q10 [1]: int dx/(2^x + 2^-x) is equal to — A) tan^-1 (2^x) + C | B) tan^-1 (2^-x) + C | C) (tan^-1 (2^x))/(log 2) + C | D) (log 2) tan^-1 (2^x) + C**
    - (C) **[1]**
- **Board 2026 · 65/B · Q9 (VI paper) [1]: int dx/(x^2 + 6x + 10) is equal to : — A) x tan^-1 (x + 3) + C | B) tan^-1 (x + 3) + C | C) (1/3) tan^-1 (x + 3) + C | D) tan^-1 x + C**
    - (B) **[1]**
- 2025-6573-Q14: reserved for mocks: don't use
- **Board 2025 · 65/B · Q11 (VI paper) [1]: int (2x^3)/(4 + x^8) dx is equal to — A) (1/4) tan^-1 ((x^4)/2) + C | B) (1/2) tan^-1 ((x^4)/2) + C | C) (1/4) tan^-1 ((x^4)/4) + C | D) (1/4) tan^-1 x^4 + C**
    - (A) **[1]**
- **Compartment 2025 · 65/B/S · Q10 [1]: int 1/(9x^2 + 6x + 10) dx is equal to : — A) (1/3) tan^-1 (3x + 1) + C | B) (1/9) tan^-1 (3x + 1) + C | C) tan^-1 ((3x + 1)/3) + C | D) (1/9) tan^-1 ((3x + 1)/3) + C**
    - (D) **[1]**
- 2024-6511-Q33A: reserved for mocks: don't use
- 2024-6521-Q27B: reserved for mocks: don't use
- 2024-6522-Q22: reserved for mocks: don't use
- 2024-6532-Q26: reserved for mocks: don't use
- **Board 2024 · 65/5/1 · Q24B [2]: (b) Find : int 1/(5 + 4x - x^2) dx** (also in 2 other sets)
    - (b) int 1/(5 + 4x - x^2) dx = int 1/(3^2 - (x - 2)^2) dx **[1]**
    - = (1/6) log|(1 + x)/(5 - x)| + C **[1]**

## 8. Partial fractions with linear and quadratic factors (§7.5)

- **Board 2026 · 65/4/1 · Q32A [5]: (a) Find : int x/((x - 1)(x^2 + 4)) dx** (also in 2 other sets)
    - Let x/((x - 1)(x^2 + 4)) = A/(x - 1) + (Bx + C)/(x^2 + 4) **[1]**
    - on solving we get, A = 1/5, B = -1/5, C = 4/5 **[1.5]**
    - so, int x/((x - 1)(x^2 + 4)) dx = (1/5) int dx/(x - 1) - (1/10) int 2x dx/(x^2 + 4) + (4/5) int dx/(x^2 + 4); int x/((x - 1)(x^2 + 4)) dx = (1/5) log|x - 1| - (1/10) log(x^2 + 4) + (2/5) tan^-1 (x/2) + c **[2.5]**
- **Board 2026 · 65/B · Q27B (VI paper) [3]: (b) Find : int 2/((1 - x)(1 + x^2)) dx**
    - Let I = int 2/((1 - x)(1 + x^2)) dx; Let 2/((1 - x)(1 + x^2)) = A/(1 - x) + (Bx + C)/(1 + x^2) **[0.5]**
    - For getting A = B = C = 1 **[1]**
    - so, I = int 1/(1 - x) dx + (1/2) int 2x/(1 + x^2) dx + int 1/(1 + x^2) dx; I = -log|1 - x| + (1/2) log(1 + x^2) + tan^-1 x + c **[1.5]**
- 2025-6513-Q27A: reserved for mocks: don't use
- 2025-6521-Q33: reserved for mocks: don't use
- 2025-6522-Q33: reserved for mocks: don't use
- 2025-6561-Q32A: reserved for mocks: don't use
- 2025-6572-Q32A: reserved for mocks: don't use
- 2025-6573-Q32A: reserved for mocks: don't use
- **Board 2025 · 65/B · Q27A (VI paper) [3]: (a) Find : int (x^2 - x + 1)/((x - 1)(x^2 + 1)) dx**
    - (a) Let (x^2 - x + 1)/((x - 1)(x^2 + 1)) = A/(x - 1) + (Bx + C)/(x^2 + 1) **[0.5]**
    - Getting A = 1/2, B = 1/2, C = -1/2 **[1]**
    - (1/2) int 1/(x - 1) dx + (1/2) int x/(x^2 + 1) dx - (1/2) int 1/(x^2 + 1) dx = (1/2) log|x - 1| + (1/4) log|x^2 + 1| - (1/2) tan^-1 x + C **[1.5]**
- **Compartment 2025 · 65/S/2 · Q26B [3]: (b) Find : int dx/((x + 2)(x^2 + 1))**
    - Let 1/((x + 2)(x^2 + 1)) = A/(x + 2) + (Bx + C)/(x^2 + 1) = (1/5)/(x + 2) + (-x)/(5(x^2 + 1)) + (2/5)/(x^2 + 1) *[note: printed ½ + 1 in one cell; this row the ½]* **[0.5]**
    - Let 1/((x + 2)(x^2 + 1)) = A/(x + 2) + (Bx + C)/(x^2 + 1) = (1/5)/(x + 2) + (-x)/(5(x^2 + 1)) + (2/5)/(x^2 + 1) *[note: printed ½ + 1 in one cell; this row the 1]* **[1]**
    - I = (1/5) log|x+2| - (1/10) log (x^2 + 1) + (2/5) tan^-1 x + C **[1.5]**
- 2024-6541-Q25: reserved for mocks: don't use
- 2024-6542-Q28: reserved for mocks: don't use
- **Board 2024 · 65/5/1 · Q28B [3]: (b) Find : int (2x + 1)/((x + 1)^2 (x - 1)) dx** (also in 2 other sets)
    - (b) int (2x + 1)/((x + 1)^2 (x - 1)) dx = -(3/4) int 1/(x + 1) dx + (1/2) int 1/(x + 1)^2 dx + (3/4) int 1/(x - 1) dx **[1.5]**
    - = -(3/4) log|x + 1| - 1/(2(x + 1)) + (3/4) log|x - 1| + C **[1.5]**
- **Compartment 2024 · 65/S/1 · Q24A [2]: (a) Find : int ((x^3 - 1)/(x^3 - x)) dx** (also in 2 other sets)
    - (a) int (x^3 - 1)/(x^3 - x) dx = int (1 + 1/x - 1/(x + 1)) dx **[1]**
    - = x + log |x| - log |x + 1| + c **[1]**

## 9. Substitute first (t = sin x, log x, x² …), then partial fractions (§7.5)

- **Board 2026 · 65/3/1 · Q28A [3]: (a) Find : int cos x/((2 + sin x)(4 + sin x)) dx** (also in 2 other sets)
    - Put sin x = t => cos x dx = dt **[1]**
    - int cos x/((2 + sin x)(4 + sin x)) dx = int 1/((2 + t)(4 + t)) dt = (1/2) int (1/(2 + t) - 1/(4 + t)) dt = (1/2) log |(2 + t)/(4 + t)| + c **[1.5]**
    - = (1/2) log |(2 + sin x)/(4 + sin x)| + c **[0.5]**
- 2025-6541-Q34A: reserved for mocks: don't use
- 2025-6543-Q34B: reserved for mocks: don't use
- 2025-6551-Q27A: reserved for mocks: don't use
- 2024-6513-Q34A: reserved for mocks: don't use
- 2024-6533-Q30: reserved for mocks: don't use
- 2024-6543-Q25: reserved for mocks: don't use
- **Board 2024 · 65/B · Q27 (VI paper) [3]: Find : int 2x/((x^2 + 1)(x^2 + 3)) dx**
    - I = int 2x/((x^2 + 1)(x^2 + 3)) dx, (Put x^2 = t, 2x dx = dt) **[0.5]**
    - = int ((1/2)/(t + 1) - (1/2)/(t + 3)) dt **[1]**
    - = (1/2)[log(t + 1) - log(t + 3)] + c **[1]**
    - = (1/2)[log(x^2 + 1) - log(x^2 + 3)] + c or (1/2) log |(x^2 + 1)/(x^2 + 3)| + c **[0.5]**

## 10. Two quadratic factors: put t = x² (§7.5)

- **Board 2026 · 65/1/1 · Q27B [3]: Find : int x^2/((x^2 + 9)(x^2 + 16)) dx** (also in 2 other sets)
    - Put x^2 = t to get x^2/((x^2 + 9)(x^2 + 16)) = t/((t + 9)(t + 16)) = A/(t + 9) + B/(t + 16) **[0.5]**
    - Getting A = -9/7, B = 16/7 **[1]**
    - Given integral = (-9/7) int 1/(x^2 + 9) dx + (16/7) int 1/(x^2 + 16) dx **[0.5]**
    - = (-3/7) tan^-1(x/3) + (4/7) tan^-1(x/4) + C **[1]**
- **Compartment 2026 · 65/B/7 · Q28B [3]: (b) Find : int x^2/((x^2 + 4)(x^2 + 9)) dx**
    - (b) Let x^2 = t. Then x^2/((x^2 + 4)(x^2 + 9)) = t/((t + 4)(t + 9)). Let t/((t + 4)(t + 9)) = A/(t + 4) + B/(t + 9) => t = A(t + 9) + B(t + 4). Comparing like terms and simplifying, A = -4/5, B = 9/5 **[1]**
    - Thus int x^2/((x^2 + 4)(x^2 + 9)) dx = -(4/5) int 1/(x^2 + 4) dx + (9/5) int 1/(x^2 + 9) dx **[1]**
    - = -(2/5) tan^-1 (x/2) + (3/5) tan^-1 (x/3) + C **[1]**
- 2025-6571-Q32A: reserved for mocks: don't use
- 2024-6511-Q28A: reserved for mocks: don't use
- 2024-6531-Q28: reserved for mocks: don't use

## 11. Integration by parts: choose u by ILATE (§7.6)

- **Board 2026 · 65/1/1 · Q26 [3]: Evaluate : int_0^1 x tan^-1 x dx.**
    - int_0^1 x tan^-1 x dx = [tan^-1 x * x^2/2]_0^1 - int_0^1 1/(1 + x^2) * x^2/2 dx **[1]**
    - = pi/8 - int_0^1 (1 + x^2 - 1)/(1 + x^2) * (1/2) dx = pi/8 - (1/2)[int_0^1 dx - int_0^1 1/(1 + x^2) dx] = pi/8 - (1/2)[x - tan^-1 x]_0^1 **[1]**
    - = pi/8 - 1/2 + pi/8 = pi/4 - 1/2 **[1]**
- **Board 2026 · 65/1/2 · Q30 [3]: Evaluate : int_0^1 x sin^-1 x dx**
    - int_0^1 x sin^-1 x dx = [sin^-1 x * x^2/2]_0^1 - int_0^1 1/sqrt(1 - x^2) * x^2/2 dx **[1]**
    - = pi/4 + int_0^1 (1 - x^2 - 1)/sqrt(1 - x^2) * (1/2) dx = pi/4 + (1/2)[int_0^1 sqrt(1 - x^2) dx - int_0^1 1/sqrt(1 - x^2) dx] = pi/4 + (1/2)[(x/2)sqrt(1 - x^2) + (1/2)sin^-1 x - sin^-1 x]_0^1 **[1]**
    - = pi/4 + (1/2)[(x/2)sqrt(1 - x^2) - (1/2)sin^-1 x]_0^1 = pi/4 - pi/8 = pi/8 **[1]**
- **Board 2026 · 65/1/3 · Q26 [3]: Evaluate : int_0^1 log(1 + x^2) dx**
    - int_0^1 log(1 + x^2) dx = [log(1 + x^2) * x]_0^1 - int_0^1 2x/(1 + x^2) * x dx **[1]**
    - = log2 - 2 int_0^1 (1 + x^2 - 1)/(1 + x^2) dx = log2 - 2[int_0^1 dx - int_0^1 1/(1 + x^2) dx] = log2 - 2[x - tan^-1 x]_0^1 **[1]**
    - = log2 - 2 + pi/2 **[1]**
- **Board 2026 · 65/3/1 · Q26B [3]: (b) Find : int tan^-1 ((1 - x)/(1 + x)) dx** (also in 2 other sets)
    - int tan^-1((1 - x)/(1 + x)) dx; Getting int (pi/4 - tan^-1 x) dx **[1]**
    - = pi x/4 - [x tan^-1 x - int x/(1 + x^2) dx] **[1.5]**
    - = pi x/4 - x tan^-1 x + (1/2) log(1 + x^2) + c **[0.5]**
- **Board 2026 · 65/4/1 · Q32B [5]: (b) Evaluate : int_0^1 (x tan^-1 x)/(1 + x^2)^(3/2) dx** (also in 2 other sets)
    - Let x = tan t => dx = sec^2 t dt **[1]**
    - I (Let) = int_0^1 (x tan^-1 x)/(1 + x^2)^(3/2) dx = int_0^(pi/4) (t tan t)/(sec^3 t) sec^2 t dt = int_0^(pi/4) t sin t dt **[2]**
    - I = (-t cos t + sin t)_0^(pi/4) **[1]**
    - I = -pi/(4 sqrt(2)) + 1/sqrt(2) or (-pi + 4)/(4 sqrt(2)) **[1]**
- **Compartment 2026 · 65/7/1 · Q13 [1]: int [1/(log x) - 1/(log x)^2] dx is equal to : — A) x/(log x) + C | B) x^2 log x + C | C) 1/(log x) + C | D) -1/(log x)^2 + C**
    - (A) **[1]**
- **Compartment 2026 · 65/7/2 · Q13 [1]: int [sin (log x) + cos (log x)] dx is equal to : — A) -cos (log x) + C | B) 1/(cos x) + 1/(sin x) + C | C) sin (log x) + C | D) x sin (log x) + C**
    - (D) **[1]**
- 2025-6513-Q33: reserved for mocks: don't use
- 2025-6523-Q22: reserved for mocks: don't use
- 2024-6511-Q33B: reserved for mocks: don't use
- 2024-6521-Q31: reserved for mocks: don't use
- 2024-6523-Q27: reserved for mocks: don't use
- 2024-6543-Q28: reserved for mocks: don't use

## 12. The form ∫ e^x [f(x) + f′(x)] dx (§7.6)

- **Compartment 2026 · 65/7/3 · Q13 [1]: int e^x ((2 + sin 2x)/(1 + cos 2x)) dx is equal to : — A) log cos 2x + C | B) sec^2 2x + C | C) e^x tan x + C | D) e^x cot x + C**
    - (C) **[1]**
- **Board 2026 · 65/B · Q23 (VI paper) [2]: Find : int ((x - 4) e^x)/((x - 2)^3) dx**
    - I (Say) = int (x - 4)/(x - 2)^3 e^x dx = int (1/(x - 2)^2 - 2/(x - 2)^3) e^x dx **[1]**
    - Let f(x) = 1/(x - 2)^2 => f'(x) = -2/(x - 2)^3 **[0.5]**
    - Thus, I = e^x 1/(x - 2)^2 + c **[0.5]**
- 2025-6513-Q03: reserved for mocks: don't use
- 2025-6541-Q28: reserved for mocks: don't use
- 2025-6542-Q14: reserved for mocks: don't use
- 2025-6561-Q11: reserved for mocks: don't use
- **Board 2025 · 65/B · Q12 (VI paper) [1]: int e^x . x/((1 + x)^2) dx is equal to — A) e^x . x/(1 + x) + C | B) e^x . 1/(1 + x) + C | C) e^x . 1/x + C | D) e^x . 1/((1 + x)^2) + C**
    - (B) **[1]**
- 2024-6512-Q32A: reserved for mocks: don't use
- 2024-6531-Q29A: reserved for mocks: don't use
- 2024-6541-Q27B: reserved for mocks: don't use
- **Board 2024 · 65/B · Q28B (VI paper) [3]: (b) Find : int ((4 - x)/x^5) e^x dx**
    - I = int ((4 - x)/x^5) e^x dx = int (4x^-5 - x^-4) e^x dx (if f(x) = -x^-4, then f'(x) = 4x^-5) *[note: the first equation is printed with no mark of its own]* **[1.5]**
    - I = -x^-4 e^x + c or -e^x/x^4 + c **[1.5]**
- **Compartment 2024 · 65/S/1 · Q12 [1]: int ((x - 3)/(x - 1)^3) e^x dx is equal to : — A) 2 e^x/(x - 1)^3 + C | B) -2 e^x/(x - 1)^2 + C | C) e^x/(x - 1) + C | D) e^x/(x - 1)^2 + C** (also in 2 other sets)
    - (D) **[1]**

## 13. Split and integrate (x ± sin x)/(1 ± cos x) (§7.6)

- **Board 2026 · 65/5/1 · Q27A [3]: (a) Find : int (x - sin x)/(1 - cos x) dx** (also in 2 other sets)
    - (a) Let I = int (x - sin x)/(1 - cos x) dx = int x/(1 - cos x) dx - int sin x/(1 - cos x) dx **[0.5]**
    - = int x/(2 sin^2 (x/2)) dx - int (2 sin (x/2) cos (x/2))/(2 sin^2 (x/2)) dx **[1]**
    - = -(x/2).2 cot (x/2) - (1/2) int -2 cot (x/2) dx - int cot (x/2) dx **[1]**
    - = -x cot (x/2) + C **[0.5]**
- 2025-6511-Q28A: reserved for mocks: don't use

## 14. The property ∫ from 0 to a of f(x) = ∫ from 0 to a of f(a − x) (§7.7)

- **Board 2026 · 65/2/1 · Q27A [3]: Evaluate : int_(pi/12)^(5*pi/12) dx/(1 + sqrt(cot x))** (also in 2 other sets)
    - I = int_(pi/12)^(5*pi/12) dx/(1 + sqrt(cot x)) = int_(pi/12)^(5*pi/12) sqrt(sin x)/(sqrt(sin x) + sqrt(cos x)) dx ...(i) **[0.5]**
    - Applying int_a^b f(x) dx = int_a^b f(a + b - x) dx, we get I = int_(pi/12)^(5*pi/12) sqrt(cos x)/(sqrt(cos x) + sqrt(sin x)) dx ...(ii) **[1]**
    - Adding (i) and (ii), 2I = int_(pi/12)^(5*pi/12) 1.dx **[1]**
    - = [x]_(pi/12)^(5*pi/12) = pi/3 => I = pi/6 **[0.5]**
- **Board 2026 · 65/3/1 · Q27 [3]: Evaluate : int_0^pi (sin^2026 x)/(sin^2026 x + cos^2026 x) dx**
    - Let I = int_0^pi sin^2026 x/(sin^2026 x + cos^2026 x) dx = 2 int_0^(pi/2) sin^2026 x/(sin^2026 x + cos^2026 x) dx **[1]**
    - Getting I = 2 int_0^(pi/2) cos^2026 x/(sin^2026 x + cos^2026 x) dx **[1]**
    - On adding, we get 2I = 2 int_0^(pi/2) 1 dx => I = pi/2 **[1]**
- **Board 2026 · 65/3/2 · Q31 [3]: Evaluate : int_(-pi/2)^(pi/2) (cos^2 x)/(2^x + 1) dx**
    - Let, I = int_(-pi/2)^(pi/2) cos^2 x/(2^x + 1) dx ... (1); Using property int_a^b f(x) dx = int_a^b f(a + b - x) dx, we get I = int_(-pi/2)^(pi/2) 2^x cos^2 x/(2^x + 1) dx ... (2) **[1]**
    - On adding equations (1) and (2), we get 2I = int_(-pi/2)^(pi/2) cos^2 x dx = 2 int_0^(pi/2) cos^2 x dx => I = int_0^(pi/2) cos^2 x dx ... (3) **[1]**
    - Getting I = int_0^(pi/2) sin^2 x dx ... (4) **[0.5]**
    - On adding equations (3) and (4), we get 2I = int_0^(pi/2) 1 . dx => I = pi/4 **[0.5]**
- **Board 2026 · 65/3/3 · Q28 [3]: Evaluate : int_0^(pi/2) (sin^2 x)/(1 + sin 2x) dx**
    - Let, I = int_0^(pi/2) (sin^2 x)/(1 + sin 2x) dx ...(1); Getting I = int_0^(pi/2) (cos^2 x)/(1 + sin 2x) dx ...(2) **[1]**
    - On adding equations (1) and (2), we get 2I = int_0^(pi/2) 1/(1 + sin 2x) dx **[0.5]**
    - => 2I = int_0^(pi/2) (1 - sin 2x)/(cos^2 2x) dx = int_0^(pi/2) sec^2 2x dx - int_0^(pi/2) sec 2x tan 2x dx **[0.5]**
    - => 2I = [tan 2x/2 - sec 2x/2]_0^(pi/2) => I = 1/2 **[1]**
- **Compartment 2026 · 65/7/2 · Q32 [5]: Evaluate : int_0^(pi/2) (sin^2 x)/(1 + sin x cos x) dx**
    - Let I = int_0^(pi/2) (sin^2 x)/(1 + sin x cos x) dx = int_0^(pi/2) (cos^2 x)/(1 + sin x cos x) dx **[1]**
    - 2I = int_0^(pi/2) 1/(1 + sin x cos x) dx **[1]**
    - I = (1/2) int_0^(pi/2) (sec^2 x)/(1 + tan x + tan^2 x) dx **[0.5]**
    - Put tan x = p => sec^2 x dx = dp; I = (1/2) int_0^inf 1/(p^2 + p + 1) dp **[1]**
    - I = (1/2) int_0^inf 1/((p + 1/2)^2 + (sqrt(3)/2)^2) dp = [(1/sqrt(3)) tan^-1 ((2p + 1)/sqrt(3))]_0^inf **[1]**
    - I = (1/sqrt(3))(pi/3) = pi/(3 sqrt(3)) **[0.5]**
- **Board 2026 · 65/B · Q29 (VI paper) [3]: Evaluate : int_0^pi x dx/(1 + sin x)**
    - Let, I = int_0^pi x dx/(1 + sin x) = int_0^pi (pi - x) dx/(1 + sin x) **[0.5]**
    - 2I = pi int_0^pi 1/(1 + sin x) dx = pi int_0^pi (1 - sin x)/cos^2 x dx **[1]**
    - 2I = pi int_0^pi (sec^2 x - sec x tan x) dx = pi (tan x - sec x)_0^pi **[1]**
    - therefore I = pi **[0.5]**
- 2025-6512-Q30B: reserved for mocks: don't use
- 2025-6522-Q22: reserved for mocks: don't use
- 2025-6522-Q31: reserved for mocks: don't use
- 2025-6561-Q32B: reserved for mocks: don't use
- 2025-6571-Q32B: reserved for mocks: don't use
- 2025-6572-Q32B: reserved for mocks: don't use
- 2025-6573-Q32B: reserved for mocks: don't use
- **Compartment 2025 · 65/S/1 · Q27B [3]: (b) Evaluate : int_0^pi (x sin x)/(1 + cos^2 x) dx** (also in 1 other set)
    - I = int_0^pi (x sin x)/(1 + cos^2 x) dx ...(i) = int_0^pi ((pi - x) sin (pi - x))/(1 + cos^2 (pi - x)) dx; I = int_0^pi ((pi - x) sin x)/(1 + cos^2 x) dx ...(ii) **[0.5]**
    - Adding (i) and (ii): 2I = int_0^pi (pi sin x)/(1 + cos^2 x) dx **[0.5]**
    - => I = (pi/2) int_0^pi (sin x)/(1 + cos^2 x) dx; Put cos x = t => -sin x dx = dt *[note: ½ printed between these two lines]* **[0.5]**
    - I = -(pi/2) int_1^-1 dt/(1 + t^2) **[0.5]**
    - = pi [tan^-1 t]_0^1 = pi^2/4 **[1]**
- 2024-6521-Q06: reserved for mocks: don't use
- 2024-6541-Q27A: reserved for mocks: don't use
- **Board 2024 · 65/5/1 · Q28A [3]: (a) Evaluate : int_0^pi e^(cos x)/(e^(cos x) + e^(-cos x)) dx** (also in 2 other sets)
    - (a) Let I = int_0^pi e^(cos x)/(e^(cos x) + e^(-cos x)) dx ---(i) => I = int_0^pi e^(cos(pi - x))/(e^(cos(pi - x)) + e^(-cos(pi - x))) dx = int_0^pi e^(-cos x)/(e^(-cos x) + e^(cos x)) dx ---(ii) *[note: line (i) is printed with no mark of its own]* **[1.5]**
    - Adding (i) and (ii), we get 2I = int_0^pi dx = x]_0^pi = pi, therefore I = pi/2 **[1.5]**
- **Board 2024 · 65/5/3 · Q11 [1]: If int_-2^3 x^2 dx = k int_0^2 x^2 dx + int_2^3 x^2 dx, then the value of k is : — A) 2 | B) 1 | C) 0 | D) 1/2**
    - (A) **[1]**

## 15. Definite integrals with |x − a|: split the interval at each corner (§7.7)

- **Board 2026 · 65/1/1 · Q9 [1]: The value of int_(-1)^1 x^3/(x^2 + 2|x| + 1) dx is — A) 0 | B) log 2 | C) 2 log 2 | D) (1/2) log 2** (also in 2 other sets)
    - (A) **[1]**
- **Board 2026 · 65/2/1 · Q27B [3]: Evaluate : int_(-pi/6)^(pi/2) (sin |x| + cos |x|) dx** (also in 2 other sets)
    - I = int_(-pi/6)^(pi/2) (sin|x| + cos|x|) dx = int_(-pi/6)^0 (-sin x + cos x) dx + int_0^(pi/2) (sin x + cos x) dx **[1]**
    - = [cos x + sin x]_(-pi/6)^0 + [-cos x + sin x]_0^(pi/2) **[1]**
    - = (1 - sqrt(3)/2 + 1/2) + (1 + 1) = (1/2)(7 - sqrt(3)) **[1]**
- **Board 2026 · 65/3/1 · Q11 [1]: int_(-1)^1 (1 - |x|) dx is equal to — A) 2 int_0^1 (1 + x) dx | B) 2 int_(-1)^0 (1 + x) dx | C) 0 | D) 2 int_(-1)^0 (1 - x) dx** (also in 2 other sets)
    - (B) **[1]**
- **Compartment 2026 · 65/B/7 · Q29 [3]: Evaluate : int_1^3 (|x - 1| + |x - 2| + |x - 3|) dx**
    - int_1^3 (|x - 1| + |x - 2| + |x - 3|) dx = int_1^3 (x - 1) dx + int_1^2 (2 - x) dx + int_2^3 (x - 2) dx + int_1^3 (3 - x) dx **[1.5]**
    - = [x^2/2 - x]_1^3 + [2x - x^2/2]_1^2 + [x^2/2 - 2x]_2^3 + [3x - x^2/2]_1^3 **[1]**
    - = 2 + 1/2 + 1/2 + 2 = 5 **[0.5]**
- 2025-6511-Q03: reserved for mocks: don't use
- 2025-6513-Q27B: reserved for mocks: don't use
- 2025-6543-Q34A: reserved for mocks: don't use
- 2025-6551-Q27B: reserved for mocks: don't use
- **Board 2025 · 65/B · Q27B (VI paper) [3]: (b) Evaluate : int_1^4 (|x| + |3 - x|) dx**
    - (b) int_1^4 (|x| + |3 - x|) dx = int_1^4 |x| dx + int_1^4 |3 - x| dx = int_1^4 x dx + int_1^3 (3 - x) dx - int_3^4 (3 - x) dx **[1.5]**
    - = (1/2)[x^2]_1^4 + [3x - x^2/2]_1^3 - [3x - x^2/2]_3^4 **[1]**
    - = 15/2 + 2 + 1/2 = 10 **[0.5]**
- **Compartment 2025 · 65/B/S · Q27B [3]: (b) Evaluate : int_-2^1 |x^3 - x| dx**
    - |x^3 - x| = |x(x - 1)(x + 1)| = {-(x^3 - x), if -2 < x < -1; x^3 - x, if -1 < x < 0; -(x^3 - x), if 0 < x < 1}; int_-2^1 |x^3 - x| dx = int_-2^-1 (x - x^3) dx + int_-1^0 (x^3 - x) dx + int_0^1 (x - x^3) dx **[1]**
    - = [x^2/2 - x^4/4]_-2^-1 + [x^4/4 - x^2/2]_-1^0 + [x^2/2 - x^4/4]_0^1 **[1]**
    - = [(1/2 - 1/4) - (2 - 4)] + [0 - (1/4 - 1/2)] + [(1/2 - 1/4) - 0] = 9/4 + 1/4 + 1/4 = 11/4 **[1]**
- **Compartment 2025 · 65/S/2 · Q26A [3]: (a) Evaluate : I = int_2^4 (|x - 2| + |x - 3| + |x - 4|) dx**
    - Let I = int_2^4 (|x - 2| + |x - 3| + |x - 4|) dx = int_2^3 (x - 2 + 3 - x + 4 - x) dx + int_3^4 (x - 2 + x - 3 + 4 - x) dx **[1]**
    - = int_2^3 (5 - x) dx + int_3^4 (x - 1) dx = (-(5 - x)^2/2)_2^3 + ((x - 1)^2/2)_3^4 *[note: the 1 printed between these two lines]* **[1]**
    - = 5 **[1]**
- 2024-6511-Q28B: reserved for mocks: don't use
- 2024-6542-Q08: reserved for mocks: don't use
- **Board 2024 · 65/5/1 · Q12 [1]: The value of int_-1^1 x|x| dx is : — A) 1/6 | B) 1/3 | C) -1/6 | D) 0**
    - (D) **[1]**
- **Board 2024 · 65/B · Q28A (VI paper) [3]: (a) Evaluate : int_-6^6 |x + 2| dx**
    - I = int_-6^6 |x + 2| dx = int_-6^-2 |x + 2| dx + int_-2^6 |x + 2| dx **[1]**
    - = int_-6^-2 -(x + 2) dx + int_-2^6 (x + 2) dx **[0.5]**
    - = -[(x + 2)^2/2]_-6^-2 + [(x + 2)^2/2]_-2^6 **[1]**
    - = -(0 - 8) + (32) = 40 **[0.5]**
- **Compartment 2024 · 65/S/1 · Q24B [2]: (b) Evaluate : int_(-4)^0 |x + 2| dx** (also in 2 other sets)
    - (b) int_(-4)^0 |x + 2| dx = int_(-4)^(-2) -(x + 2) dx + int_(-2)^0 (x + 2) dx **[1]**
    - = -[(x + 2)^2/2]_(-4)^(-2) + [(x + 2)^2/2]_(-2)^0 = 2 + 2 = 4 **[1]**

## 16. Odd and even functions over a symmetric interval (−a to a) (§7.7)

- **SQP 2026-27 · Q19 [1]: Assertion: The value of the integral int_(-1)^1 |x - 2| dx is 4. Reason: If f(-x) = f(x) then int_(-a)^a f(x)dx = 2 int_0^a f(x)dx**
    - (B) **[1]**
- **SQP 2026-27 · Q33 [5]: Evaluate int_(-a)^a sqrt((a - x)/(a + x)) dx**
    - I = int_(-a)^a sqrt((a - x)/(a + x) x (a - x)/(a - x)) dx **[0.5]**
    - = int_(-a)^a (a - x)/sqrt(a^2 - x^2) dx = int_(-a)^a a/sqrt(a^2 - x^2) dx - int_(-a)^a x/sqrt(a^2 - x^2) dx = I_1 - I_2 **[1]**
    - I_1 = a int_(-a)^a 1/sqrt(a^2 - x^2) dx = 2a int_0^a 1/sqrt(a^2 - x^2) dx using int_(-a)^a f(x) dx = 2 int_0^a f(x) dx if f(-x) = f(x) **[1]**
    - I_1 = 2a [sin^-1(x/a)]_0^a = 2a(pi/2) = pi*a **[1]**
    - and I_2 = int_(-a)^a x/sqrt(a^2 - x^2) dx = 0 using int_(-a)^a f(x) dx = 0 if f(-x) = -f(x) **[1]**
    - I = I_1 - I_2 = pi*a **[0.5]**
- **Board 2026 · 65/1/1 · Q28 [3]: If I_1 = int_(-pi/4)^(pi/4) dx/(1 + cos 2x) and I_2 = int_(-1/2)^(1/2) |x| dx, then show that I_1 - 4I_2 = 0.** (also in 2 other sets)
    - I_1 = 2 int_0^(pi/4) dx/(1 + cos 2x), (1/(1 + cos 2x) is an even function) = 2 int_0^(pi/4) dx/(2cos^2 x) = int_0^(pi/4) sec^2 x dx = [tan x]_0^(pi/4) = 1 **[1.5]**
    - I_2 = 2 int_0^(1/2) |x| dx, (|x| is an even function) **[0.5]**
    - = 2 int_0^(1/2) x dx = [x^2]_0^(1/2) = 1/4 **[0.5]**
    - I_1 - 4I_2 = 0 **[0.5]**
- **Compartment 2026 · 65/7/3 · Q32 [5]: Evaluate : I = int_(-pi)^pi (2x (1 + sin x))/(1 + cos^2 x) dx**
    - I = int_(-pi)^pi 2x/(1 + cos^2 x) dx + int_(-pi)^pi (2x sin x)/(1 + cos^2 x) dx = 0 + 2 int_0^pi (2x sin x)/(1 + cos^2 x) dx **[1]**
    - = 2 int_0^pi (2(pi - x) sin x)/(1 + cos^2 x) dx; I = int_0^pi (2 pi sin x)/(1 + cos^2 x) dx **[1]**
    - Put cos x = t and sin x dx = - dt **[1]**
    - I = 2 pi int_1^(-1) (-1)/(1 + t^2) dt; I = 2 pi int_(-1)^1 1/(1 + t^2) dt **[0.5]**
    - = 2 pi [tan^-1 t]_(-1)^1 **[1]**
    - = pi^2 **[0.5]**
- 2025-6541-Q34B: reserved for mocks: don't use
- 2025-6571-Q13: reserved for mocks: don't use
- 2024-6513-Q12: reserved for mocks: don't use
- 2024-6513-Q34B: reserved for mocks: don't use
- 2024-6521-Q27A: reserved for mocks: don't use
- 2024-6532-Q12: reserved for mocks: don't use
- 2024-6542-Q25: reserved for mocks: don't use
- **Compartment 2024 · 65/S/1 · Q11 [1]: int_(-pi/4)^(pi/4) x^3 cos^2 x dx is equal to : — A) 0 | B) -1 | C) 1 | D) 2**
    - (A) **[1]**

## 17. Evaluate a definite integral, then use its properties (§7.7)

- **Compartment 2025 · 65/B/S · Q11 [1]: The value of int_-2^2 sin^5 x cos x dx is : — A) 64/3 | B) 0 | C) 2 sin^6 2 | D) sin^6 (-2) - sin^6 2**
    - (B) **[1]**
- 2024-6511-Q06: reserved for mocks: don't use
- 2024-6531-Q06: reserved for mocks: don't use
- **Compartment 2024 · 65/S/3 · Q11 [1]: int_(pi/6)^(pi/3) log (tan x) dx is equal to : — A) pi/2 | B) pi/4 | C) 0 | D) pi/12**
    - (C) **[1]**

## 18. The property ∫ from 0 to 2a of f(x) dx (§7.7)

- 2025-6521-Q03: reserved for mocks: don't use

## 19. Evaluate with the fundamental theorem, often to find k or a (§7.8)

- **Board 2026 · 65/2/1 · Q9 [1]: If int_0^(2a) 1/(1 + 4x^2) dx = pi/6, then the value of a is — A) sqrt(3)/4 | B) sqrt(3)/2 | C) sqrt(3) | D) 2*sqrt(3)**
    - (A) **[1]**
- **Board 2026 · 65/4/1 · Q10 [1]: If int_0^1 dx/(e^x + e^-x) = tan^-1 e + k, then the value of k is : — A) e | B) pi/4 | C) 0 | D) -pi/4** (also in 2 other sets)
    - (D) **[1]**
- **Board 2026 · 65/5/1 · Q11 [1]: The value of int_(-5)^(-1) (1/x) dx is equal to : — A) -log 5 | B) x^6 | C) log (-5) | D) x^-6**
    - (A) **[1]**
- **Board 2026 · 65/5/2 · Q11 [1]: The value of int_0^1 1/(3x - 4) dx is : — A) (1/3) log 4 | B) -(1/3) log 4 | C) log (-4) | D) log 4**
    - (B) **[1]**
- **Board 2026 · 65/5/3 · Q11 [1]: If int_0^1 (6x^2 - 4x + k) dx = 0, then the value of k is : — A) 1 | B) 0 | C) 2 | D) -1**
    - (B) **[1]**
- **Compartment 2026 · 65/7/1 · Q16 [1]: If int_0^4 1/(x + sqrt(x)) dx = k log 3, then the value of k is : — A) 4 | B) -2 | C) -4 | D) 2** (also in 2 other sets)
    - (D) **[1]**
- **Compartment 2026 · 65/7/1 · Q12 [1]: If int_0^1 (9x^2 - 4x - 2k) dx = 0, then the value of 'k' is : — A) 1 | B) 0 | C) 1/2 | D) -1/2** (also in 2 other sets)
    - (C) **[1]**
- 2025-6523-Q03: reserved for mocks: don't use
- 2025-6523-Q31: reserved for mocks: don't use
- 2025-6541-Q15: reserved for mocks: don't use
- 2025-6551-Q12: reserved for mocks: don't use
- 2025-6552-Q12: reserved for mocks: don't use
- 2025-6553-Q12: reserved for mocks: don't use
- 2024-6512-Q18: reserved for mocks: don't use
- 2024-6522-Q18: reserved for mocks: don't use
- 2024-6541-Q08: reserved for mocks: don't use
- 2024-6543-Q08: reserved for mocks: don't use
- **Board 2024 · 65/5/2 · Q11 [1]: The value of int_(pi/4)^(pi/2) cot theta cosec^2 theta d theta is : — A) 1/2 | B) -1/2 | C) 0 | D) -pi/8**
    - (A) **[1]**
- **Board 2024 · 65/5/3 · Q12 [1]: The value of int_1^e log x dx is : — A) 0 | B) 1 | C) e | D) e log e**
    - (B) **[1]**
