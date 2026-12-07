# Maths · Chapter 7 · Integrals · Chapter Bank

*Every usable board and sample-paper question of the chapter, by idea, with its scheme lines word for word. Reserved questions are listed by label only. For a Professor who asks for it.*

## Idea 1 · Integration as the inverse of differentiation; the standard integrals
- **Board 2026 · 65/B · Q8 (VI paper)** · 1 mark(s) · MCQ
  > int (cos 2x)/(sin^2 x cos^2 x) dx is equal to : Options: A) cot x + tan x + C | B) -cot x + sec x + C | C) -cot x + tan x + C | D) -(tan x + cot x) + C
  - (D) — 1

## Idea 2 · Integration by substitution, and by trigonometric identities
- **SQP 2026-27 · Q12** · 1 mark(s) · MCQ
  > If int 1/(1 + e^(2x)) dx = x - P log(1 + e^(2x)) + C, then 'P' is equal to Options: A) -1/2 | B) -1/3 | C) 1/3 | D) 1/2
  - (D) — 1
- **SQP 2026-27 · Q21** · 2 mark(s) · evaluate or solve
  > Evaluate int 1/(x sqrt(x^6 - 1)) dx
  - Let x^6 - 1 = t^2 => 6x^5 dx = 2t dt (after I = int 1/(x sqrt(x^6 - 1)) dx = (1/6) int (6x^5)/(x^6 sqrt(x^6 - 1)) dx) — 0.5
  - I = (1/3) int 1/(t^2 + 1) dt = (1/3) tan^-1(sqrt(x^6 - 1)) + C (printed 1+½ in one cell; this row the integral in t) — 1
  - I = (1/3) int 1/(t^2 + 1) dt = (1/3) tan^-1(sqrt(x^6 - 1)) + C (printed 1+½ in one cell; this row the result) — 0.5
- **Board 2026 · 65/1/1 · Q8** · 1 mark(s) · MCQ
  > If int (3ax)/(b^2 + c^2x^2) dx = A log|b^2 + c^2x^2| + K, then the value of A is Options: A) 3a | B) (3a)/(2b^2) | C) (3a)/(b^2c^2) | D) (3a)/(2c^2)
  - (D) — 1
- **Board 2026 · 65/2/1 · Q28** · 3 mark(s) · evaluate or solve
  > If d/dx (F(x)) = 1/(e^x + 1), then find F(x) given that F(0) = log (1/2).
  - d/dx(F(x)) = 1/(e^x + 1) => F(x) = int 1/(e^x + 1) dx — 1
  - = int e^-x/(1 + e^-x) dx = -log(1 + e^-x) + C — 1
  - Now, F(0) = -log 2 + C => log(1/2) + log 2 = C => C = 0 — 0.5
  - Therefore F(x) = -log(1 + e^-x) — 0.5 *(also accepted: Note (printed below this line): The above expression is equivalent to F(x) = x - log(e^x + 1))*
- **Board 2026 · 65/2/2 · Q1** · 1 mark(s) · MCQ
  > int dx/(1 + cos x) is equal to Options: A) (1/2) tan(x/2) + C | B) (-1/2) cot(x/2) + C | C) -cot(x/2) + C | D) tan(x/2) + C
  - (D) — 1
- **Board 2026 · 65/2/3 · Q12** · 1 mark(s) · MCQ
  > int dx/(sec x + tan x) is equal to Options: A) log |sec x + tan x| + C | B) log |sec x - tan x| + C | C) log |1 + cos x| + C | D) log |1 + sin x| + C
  - (D) — 1
- **Board 2026 · 65/3/1 · Q10** · 1 mark(s) · MCQ
  > int dx/(2^x + 2^-x) is equal to Options: A) tan^-1 (2^x) + C | B) tan^-1 (2^-x) + C | C) (tan^-1 (2^x))/(log 2) + C | D) (log 2) tan^-1 (2^x) + C
  - (C) — 1
- **Board 2026 · 65/3/1 · Q26** · 3 mark(s) · evaluate or solve
  > (a) Find : int dx/(x^(1/2) + x^(1/3))
  - Put x = t^6 => dx = 6t^5 dt — 1
  - int dx/(x^(1/2) + x^(1/3)) = 6 int t^5/(t^3 + t^2) dt = 6 int t^3/(t + 1) dt = 6 int (t^2 - t + 1 - 1/(t + 1)) dt — 1
  - = 6(t^3/3 - t^2/2 + t - log |t + 1|) + c = 2x^(1/2) - 3x^(1/3) + 6x^(1/6) - 6log|x^(1/6) + 1| + c — 1
- **Board 2026 · 65/3/2 · Q3** · 1 mark(s) · MCQ
  > int dx/sqrt(e^(-2x) - 1) is equal to Options: A) sin^-1 e^-x + C | B) log|e^-x + sqrt(e^(-2x) - 1)| + C | C) sin^-1 e^x + C | D) log|e^-x - sqrt(e^(-2x) - 1)| + C
  - (C) — 1
- **Board 2026 · 65/3/3 · Q14** · 1 mark(s) · MCQ
  > int cos x/sqrt(sin^2 x + 1) dx is equal to Options: A) tan^-1 (sin x) + C | B) sin^-1 (sin x) + C | C) log|sin x + sqrt(1 + sin^2 x)| + C | D) log|sin x - sqrt(sin^2 x + 1)| + C
  - (C) — 1
- **Board 2026 · 65/5/1 · Q10** · 1 mark(s) · MCQ
  > int 1/sqrt(1 + cos 2x) dx is equal to : Options: A) log cos x + C | B) (1/sqrt(2)) log |sec x + tan x| + C | C) (1/sqrt(2)) log |sec x - tan x| + C | D) log sin 2x + C
  - (B) — 1
- **Board 2026 · 65/5/2 · Q10** · 1 mark(s) · MCQ
  > int sqrt((1 - cos 2x)/(1 + cos 2x)) dx is equal to : Options: A) log |sec^2 x| + C | B) log |cos x| + C | C) log |1 + cos 2x| + C | D) log |sec x| + C
  - (D) — 1
- **Board 2026 · 65/5/3 · Q10** · 1 mark(s) · MCQ
  > int sqrt((1 + cos x)/(1 - cos x)) dx is equal to : Options: A) 2 log |sin (x/2)| + C | B) (1/2) log |sin 2x| + C | C) log |1 - cos 2x| + C | D) log |1 + cos 2x| + C
  - (A) — 1
- **Compartment 2026 · 65/B/7 · Q23 (VI paper)** · 2 mark(s) · evaluate or solve
  > Find : int sec^3 (3x + 2) tan (3x + 2) dx
  - Let sec(3x + 2) = t => 3 sec(3x + 2) tan(3x + 2) dx = dt — 0.5
  - So int sec^3 (3x + 2) tan(3x + 2) dx = (1/3) int t^2 dt — 0.5
  - = (1/9) t^3 + C = (1/9) sec^3 (3x + 2) + C — 1
- **Compartment 2026 · 65/B/7 · Q6 (VI paper)** · 1 mark(s) · MCQ
  > int x sin^3 x^2 cos x^2 dx is equal to : Options: A) (1/8) sin^4 x^2 + C | B) (1/4) sin^4 x^2 + C | C) (1/2) sin^4 x^2 + C | D) (1/8) sin^4 x + C
  - (A) — 1

## Idea 3 · The special integrals: 1/(x²±a²), 1/√(x²±a²), and quadratics reduced to them
- **SQP 2026-27 · Q21 OR** · 2 mark(s) · evaluate or solve
  > Evaluate int (cos x - sin x)/sqrt(sin(2x)) dx
  - I = int (cos x - sin x)/sqrt(sin(2x)) dx = int (cos x - sin x)/sqrt(1 + sin(2x) - 1) dx = int (cos x - sin x)/sqrt((sin x + cos x)^2 - 1) dx — 0.5
  - Let sin x + cos x = t => (cos x - sin x) dx = dt — 0.5
  - I = int 1/sqrt(t^2 - 1) dt = log|t + sqrt(t^2 - 1)| + C — 0.5
  - = log|sin x + cos x + sqrt((sin x + cos x)^2 - 1)| + C = log|sin x + cos x + sqrt(sin(2x))| + C — 0.5
- **Board 2026 · 65/1/1 · Q27** · 3 mark(s) · evaluate or solve
  > Find int sqrt((x + 2)/(x - 2)) dx
  - I = int sqrt((x + 2)/(x - 2)) dx = int sqrt((x + 2)/(x - 2) * (x + 2)/(x + 2)) dx = int (x + 2)/sqrt(x^2 - 4) dx — 1
  - = (1/2) int 2x/sqrt(x^2 - 4) dx + 2 int 1/sqrt(x^2 - 4) dx — 1
  - I_1 = (1/2) int 2x/sqrt(x^2 - 4) dx = (1/2) int dt/sqrt(t) [(x^2 - 4) = t => 2x dx = dt] = sqrt(t) = sqrt(x^2 - 4) — 0.5
  - I_2 = 2 int 1/sqrt(x^2 - 4) dx = 2log|x + sqrt(x^2 - 4)|; I = I_1 + I_2 = sqrt(x^2 - 4) + 2log|x + sqrt(x^2 - 4)| + C — 0.5
- **Board 2026 · 65/2/1 · Q26** · 3 mark(s) · evaluate or solve
  > Find : int (x + 2)/sqrt(9x - x^2) dx
  - I = int (x + 2)/sqrt(9x - x^2) dx; Let x + 2 = A(9 - 2x) + B => A = -1/2, B = 13/2 — 1
  - I = -(1/2) int (9 - 2x)/sqrt(9x - x^2) dx + (13/2) int 1/sqrt(9x - x^2) dx = -(1/2)(2 sqrt(9x - x^2)) + (13/2) int 1/sqrt((9/2)^2 - (x - 9/2)^2) dx — 1
  - = -sqrt(9x - x^2) + (13/2) sin^-1((2x - 9)/9) + C — 1
- **Board 2026 · 65/2/1 · Q37(ii)** · 1 mark(s) · evaluate or solve · figure in the paper
  > (ii) Integrate the function obtained in (i) with respect to x.
  - (ii) int y dx = int (3/4) sqrt(16 - x^2) dx = (3/4)[(x/2) sqrt(16 - x^2) + 8 sin^-1(x/4)] + C — 1
- **Board 2026 · 65/2/2 · Q30** · 3 mark(s) · evaluate or solve
  > Find : int (2x + 1)/sqrt(6x + x^2) dx
  - I = int (2x + 1)/sqrt(6x + x^2) dx; Let 2x + 1 = A(6 + 2x) + B => A = 1, B = -5; Therefore I = int (6 + 2x)/sqrt(6x + x^2) dx - 5 int 1/sqrt(6x + x^2) dx — 1
  - = 2 sqrt(6x + x^2) - 5 int 1/sqrt((x + 3)^2 - 3^2) dx — 1
  - = 2 sqrt(6x + x^2) - 5 log|(x + 3) + sqrt(6x + x^2)| + C — 1
- **Board 2026 · 65/2/3 · Q27** · 3 mark(s) · evaluate or solve
  > Find : int (3x - 1)/sqrt(x^2 - 4x) dx
  - I = int (3x - 1)/sqrt(x^2 - 4x) dx; Put 3x - 1 = A(2x - 4) + B => A = 3/2, B = 5; Therefore I = (3/2) int (2x - 4)/sqrt(x^2 - 4x) dx + 5 int 1/sqrt(x^2 - 4x) dx — 1
  - = 3 sqrt(x^2 - 4x) + 5 int 1/sqrt((x - 2)^2 - 2^2) dx — 1
  - = 3 sqrt(x^2 - 4x) + 5 log|(x - 2) + sqrt(x^2 - 4x)| + C — 1
- **Board 2026 · 65/3/1 · Q28 OR** · 3 mark(s) · evaluate or solve
  > (b) Find : int (x + 3)/(x^2 + 4x + 5) dx
  - int (x + 3)/(x^2 + 4x + 5) dx = (1/2) int ((2x + 4) + 2)/(x^2 + 4x + 5) dx = (1/2) int (2x + 4)/(x^2 + 4x + 5) dx + int 1/(x^2 + 4x + 5) dx — 1
  - = (1/2) log|x^2 + 4x + 5| + int 1/((x + 2)^2 + 1) dx — 1
  - = (1/2) log|x^2 + 4x + 5| + tan^-1(x + 2) + c — 1
- **Board 2026 · 65/4/1 · Q9** · 1 mark(s) · MCQ
  > int dx/sqrt(25 - 16x^2) is equal to : Options: A) (1/5) sin^-1 4x + C | B) (1/25) sin^-1 16x + C | C) (1/4) sin^-1 (4x/5) + C | D) (1/16) sin^-1 (4x/5) + C
  - (C) — 1
- **Board 2026 · 65/5/1 · Q27 OR** · 3 mark(s) · evaluate or solve
  > (b) Evaluate : int_0^2 1/sqrt(x^2 + 2x + 3) dx
  - (b) I = int_0^2 1/sqrt(x^2 + 2x + 3) dx = int_0^2 1/sqrt((x + 1)^2 + 2) dx — 1
  - = [log (x + 1 + sqrt(x^2 + 2x + 3))]_0^2 — 1
  - = log (3 + sqrt(11)) - log (1 + sqrt(3)) or log ((3 + sqrt(11))/(1 + sqrt(3))) — 1
- **Compartment 2026 · 65/7/1 · Q32** · 5 mark(s) · evaluate or solve
  > Evaluate : int_(pi/6)^(pi/3) (sin x + cos x)/sqrt(sin 2x) dx
  - Let I = int_(pi/6)^(pi/3) (sin x + cos x)/sqrt(sin 2x) dx. Put sin x - cos = t (sic; sin x - cos x = t) => (sin x + cos x) dx = dt — 1
  - when x = pi/6, t = (1 - sqrt(3))/2 and when x = pi/3, t = (sqrt(3) - 1)/2 — 1
  - Now cos x - sin x = t (sic; t = sin x - cos x was put; squaring either gives sin 2x = 1 - t^2) on squaring gives sin 2x = 1 - t^2. Therefore I = int_((1 - sqrt(3))/2)^((sqrt(3) - 1)/2) dt/sqrt(1 - t^2) — 1
  - = [sin^-1 t]_((1 - sqrt(3))/2)^((sqrt(3) - 1)/2) — 1
  - = 2 sin^-1 ((sqrt(3) - 1)/2) — 1
- **Board 2026 · 65/B · Q27 (VI paper)** · 3 mark(s) · evaluate or solve
  > (a) Find : int x/sqrt(7 - 6x - x^2) dx
  - Let I = int x/sqrt(7 - 6x - x^2) dx; I = (-1/2) int (-2x - 6)/sqrt(7 - 6x - x^2) dx - 3 int 1/sqrt(7 - 6x - x^2) dx — 1
  - I = (-1/2)(2 sqrt(7 - 6x - x^2)) - 3 int 1/sqrt(4^2 - (x + 3)^2) dx — 1
  - I = -sqrt(7 - 6x - x^2) - 3 sin^-1 ((x + 3)/4) + c — 1
- **Board 2026 · 65/B · Q9 (VI paper)** · 1 mark(s) · MCQ
  > int dx/(x^2 + 6x + 10) is equal to : Options: A) x tan^-1 (x + 3) + C | B) tan^-1 (x + 3) + C | C) (1/3) tan^-1 (x + 3) + C | D) tan^-1 x + C
  - (B) — 1
- **Compartment 2026 · 65/B/7 · Q28 (VI paper)** · 3 mark(s) · evaluate or solve
  > (a) Find : int e^x/sqrt(5 - 4e^x - e^(2x)) dx
  - (a) Let e^x = t => e^x dx = dt — 0.5
  - Then int e^x/sqrt(5 - 4e^x - e^(2x)) dx = int 1/sqrt(3^2 - (t + 2)^2) dt — 1
  - = sin^-1 ((t + 2)/3) + C — 1
  - = sin^-1 ((e^x + 2)/3) + C — 0.5

## Idea 4 · Integration by partial fractions
- **Board 2026 · 65/1/1 · Q27 OR** · 3 mark(s) · evaluate or solve
  > Find : int x^2/((x^2 + 9)(x^2 + 16)) dx
  - Put x^2 = t to get x^2/((x^2 + 9)(x^2 + 16)) = t/((t + 9)(t + 16)) = A/(t + 9) + B/(t + 16) — 0.5
  - Getting A = -9/7, B = 16/7 — 1
  - Given integral = (-9/7) int 1/(x^2 + 9) dx + (16/7) int 1/(x^2 + 16) dx — 0.5
  - = (-3/7) tan^-1(x/3) + (4/7) tan^-1(x/4) + C — 1
- **Board 2026 · 65/3/1 · Q28** · 3 mark(s) · evaluate or solve
  > (a) Find : int cos x/((2 + sin x)(4 + sin x)) dx
  - Put sin x = t => cos x dx = dt — 1
  - int cos x/((2 + sin x)(4 + sin x)) dx = int 1/((2 + t)(4 + t)) dt = (1/2) int (1/(2 + t) - 1/(4 + t)) dt = (1/2) log |(2 + t)/(4 + t)| + c — 1.5
  - = (1/2) log |(2 + sin x)/(4 + sin x)| + c — 0.5
- **Board 2026 · 65/4/1 · Q32** · 5 mark(s) · evaluate or solve
  > (a) Find : int x/((x - 1)(x^2 + 4)) dx
  - Let x/((x - 1)(x^2 + 4)) = A/(x - 1) + (Bx + C)/(x^2 + 4) — 1
  - on solving we get, A = 1/5, B = -1/5, C = 4/5 — 1.5
  - so, int x/((x - 1)(x^2 + 4)) dx = (1/5) int dx/(x - 1) - (1/10) int 2x dx/(x^2 + 4) + (4/5) int dx/(x^2 + 4); int x/((x - 1)(x^2 + 4)) dx = (1/5) log|x - 1| - (1/10) log(x^2 + 4) + (2/5) tan^-1 (x/2) + c — 2.5
- **Board 2026 · 65/B · Q27 OR (VI paper)** · 3 mark(s) · evaluate or solve
  > (b) Find : int 2/((1 - x)(1 + x^2)) dx
  - Let I = int 2/((1 - x)(1 + x^2)) dx; Let 2/((1 - x)(1 + x^2)) = A/(1 - x) + (Bx + C)/(1 + x^2) — 0.5
  - For getting A = B = C = 1 — 1
  - so, I = int 1/(1 - x) dx + (1/2) int 2x/(1 + x^2) dx + int 1/(1 + x^2) dx; I = -log|1 - x| + (1/2) log(1 + x^2) + tan^-1 x + c — 1.5
- **Compartment 2026 · 65/B/7 · Q28 OR (VI paper)** · 3 mark(s) · evaluate or solve
  > (b) Find : int x^2/((x^2 + 4)(x^2 + 9)) dx
  - (b) Let x^2 = t. Then x^2/((x^2 + 4)(x^2 + 9)) = t/((t + 4)(t + 9)). Let t/((t + 4)(t + 9)) = A/(t + 4) + B/(t + 9) => t = A(t + 9) + B(t + 4). Comparing like terms and simplifying, A = -4/5, B = 9/5 — 1
  - Thus int x^2/((x^2 + 4)(x^2 + 9)) dx = -(4/5) int 1/(x^2 + 4) dx + (9/5) int 1/(x^2 + 9) dx — 1
  - = -(2/5) tan^-1 (x/2) + (3/5) tan^-1 (x/3) + C — 1

## Idea 5 · Integration by parts, and ∫eˣ[f(x)+f′(x)]dx
- **Board 2026 · 65/1/1 · Q26** · 3 mark(s) · evaluate or solve
  > Evaluate : int_0^1 x tan^-1 x dx.
  - int_0^1 x tan^-1 x dx = [tan^-1 x * x^2/2]_0^1 - int_0^1 1/(1 + x^2) * x^2/2 dx — 1
  - = pi/8 - int_0^1 (1 + x^2 - 1)/(1 + x^2) * (1/2) dx = pi/8 - (1/2)[int_0^1 dx - int_0^1 1/(1 + x^2) dx] = pi/8 - (1/2)[x - tan^-1 x]_0^1 — 1
  - = pi/8 - 1/2 + pi/8 = pi/4 - 1/2 — 1
- **Board 2026 · 65/1/2 · Q30** · 3 mark(s) · evaluate or solve
  > Evaluate : int_0^1 x sin^-1 x dx
  - int_0^1 x sin^-1 x dx = [sin^-1 x * x^2/2]_0^1 - int_0^1 1/sqrt(1 - x^2) * x^2/2 dx — 1
  - = pi/4 + int_0^1 (1 - x^2 - 1)/sqrt(1 - x^2) * (1/2) dx = pi/4 + (1/2)[int_0^1 sqrt(1 - x^2) dx - int_0^1 1/sqrt(1 - x^2) dx] = pi/4 + (1/2)[(x/2)sqrt(1 - x^2) + (1/2)sin^-1 x - sin^-1 x]_0^1 — 1
  - = pi/4 + (1/2)[(x/2)sqrt(1 - x^2) - (1/2)sin^-1 x]_0^1 = pi/4 - pi/8 = pi/8 — 1
- **Board 2026 · 65/1/3 · Q26** · 3 mark(s) · evaluate or solve
  > Evaluate : int_0^1 log(1 + x^2) dx
  - int_0^1 log(1 + x^2) dx = [log(1 + x^2) * x]_0^1 - int_0^1 2x/(1 + x^2) * x dx — 1
  - = log2 - 2 int_0^1 (1 + x^2 - 1)/(1 + x^2) dx = log2 - 2[int_0^1 dx - int_0^1 1/(1 + x^2) dx] = log2 - 2[x - tan^-1 x]_0^1 — 1
  - = log2 - 2 + pi/2 — 1
- **Board 2026 · 65/3/1 · Q26 OR** · 3 mark(s) · evaluate or solve
  > (b) Find : int tan^-1 ((1 - x)/(1 + x)) dx
  - int tan^-1((1 - x)/(1 + x)) dx; Getting int (pi/4 - tan^-1 x) dx — 1
  - = pi x/4 - [x tan^-1 x - int x/(1 + x^2) dx] — 1.5
  - = pi x/4 - x tan^-1 x + (1/2) log(1 + x^2) + c — 0.5
- **Board 2026 · 65/4/1 · Q32 OR** · 5 mark(s) · evaluate or solve
  > (b) Evaluate : int_0^1 (x tan^-1 x)/(1 + x^2)^(3/2) dx
  - Let x = tan t => dx = sec^2 t dt — 1
  - I (Let) = int_0^1 (x tan^-1 x)/(1 + x^2)^(3/2) dx = int_0^(pi/4) (t tan t)/(sec^3 t) sec^2 t dt = int_0^(pi/4) t sin t dt — 2
  - I = (-t cos t + sin t)_0^(pi/4) — 1
  - I = -pi/(4 sqrt(2)) + 1/sqrt(2) or (-pi + 4)/(4 sqrt(2)) — 1
- **Board 2026 · 65/5/1 · Q27** · 3 mark(s) · evaluate or solve
  > (a) Find : int (x - sin x)/(1 - cos x) dx
  - (a) Let I = int (x - sin x)/(1 - cos x) dx = int x/(1 - cos x) dx - int sin x/(1 - cos x) dx — 0.5
  - = int x/(2 sin^2 (x/2)) dx - int (2 sin (x/2) cos (x/2))/(2 sin^2 (x/2)) dx — 1
  - = -(x/2).2 cot (x/2) - (1/2) int -2 cot (x/2) dx - int cot (x/2) dx — 1
  - = -x cot (x/2) + C — 0.5
- **Compartment 2026 · 65/7/1 · Q13** · 1 mark(s) · MCQ
  > int [1/(log x) - 1/(log x)^2] dx is equal to : Options: A) x/(log x) + C | B) x^2 log x + C | C) 1/(log x) + C | D) -1/(log x)^2 + C
  - (A) — 1
- **Compartment 2026 · 65/7/2 · Q13** · 1 mark(s) · MCQ
  > int [sin (log x) + cos (log x)] dx is equal to : Options: A) -cos (log x) + C | B) 1/(cos x) + 1/(sin x) + C | C) sin (log x) + C | D) x sin (log x) + C
  - (D) — 1
- **Compartment 2026 · 65/7/3 · Q13** · 1 mark(s) · MCQ
  > int e^x ((2 + sin 2x)/(1 + cos 2x)) dx is equal to : Options: A) log cos 2x + C | B) sec^2 2x + C | C) e^x tan x + C | D) e^x cot x + C
  - (C) — 1
- **Board 2026 · 65/B · Q23 (VI paper)** · 2 mark(s) · evaluate or solve
  > Find : int ((x - 4) e^x)/((x - 2)^3) dx
  - I (Say) = int (x - 4)/(x - 2)^3 e^x dx = int (1/(x - 2)^2 - 2/(x - 2)^3) e^x dx — 1
  - Let f(x) = 1/(x - 2)^2 => f'(x) = -2/(x - 2)^3 — 0.5
  - Thus, I = e^x 1/(x - 2)^2 + c — 0.5

## Idea 6 · Evaluating definite integrals: the fundamental theorem, and substitution with new limits
- **Board 2026 · 65/2/1 · Q9** · 1 mark(s) · MCQ
  > If int_0^(2a) 1/(1 + 4x^2) dx = pi/6, then the value of a is Options: A) sqrt(3)/4 | B) sqrt(3)/2 | C) sqrt(3) | D) 2*sqrt(3)
  - (A) — 1
- **Board 2026 · 65/4/1 · Q10** · 1 mark(s) · MCQ
  > If int_0^1 dx/(e^x + e^-x) = tan^-1 e + k, then the value of k is : Options: A) e | B) pi/4 | C) 0 | D) -pi/4
  - (D) — 1
- **Board 2026 · 65/5/1 · Q11** · 1 mark(s) · MCQ
  > The value of int_(-5)^(-1) (1/x) dx is equal to : Options: A) -log 5 | B) x^6 | C) log (-5) | D) x^-6
  - (A) — 1
- **Board 2026 · 65/5/2 · Q11** · 1 mark(s) · MCQ
  > The value of int_0^1 1/(3x - 4) dx is : Options: A) (1/3) log 4 | B) -(1/3) log 4 | C) log (-4) | D) log 4
  - (B) — 1
- **Board 2026 · 65/5/3 · Q11** · 1 mark(s) · MCQ
  > If int_0^1 (6x^2 - 4x + k) dx = 0, then the value of k is : Options: A) 1 | B) 0 | C) 2 | D) -1
  - (B) — 1
- **Compartment 2026 · 65/7/1 · Q12** · 1 mark(s) · MCQ
  > If int_0^1 (9x^2 - 4x - 2k) dx = 0, then the value of 'k' is : Options: A) 1 | B) 0 | C) 1/2 | D) -1/2
  - (C) — 1

## Idea 7 · Odd and even functions on [−a, a]
- **Board 2026 · 65/1/1 · Q28** · 3 mark(s) · proof
  > If I_1 = int_(-pi/4)^(pi/4) dx/(1 + cos 2x) and I_2 = int_(-1/2)^(1/2) |x| dx, then show that I_1 - 4I_2 = 0.
  - I_1 = 2 int_0^(pi/4) dx/(1 + cos 2x), (1/(1 + cos 2x) is an even function) = 2 int_0^(pi/4) dx/(2cos^2 x) = int_0^(pi/4) sec^2 x dx = [tan x]_0^(pi/4) = 1 — 1.5 *(also accepted: Note (printed below this line): Students attempting I_1 without the application of any property should be marked proportionately.)*
  - I_2 = 2 int_0^(1/2) |x| dx, (|x| is an even function) — 0.5
  - = 2 int_0^(1/2) x dx = [x^2]_0^(1/2) = 1/4 — 0.5
  - I_1 - 4I_2 = 0 — 0.5
- **Board 2026 · 65/3/2 · Q31** · 3 mark(s) · evaluate or solve
  > Evaluate : int_(-pi/2)^(pi/2) (cos^2 x)/(2^x + 1) dx
  - Let, I = int_(-pi/2)^(pi/2) cos^2 x/(2^x + 1) dx ... (1); Using property int_a^b f(x) dx = int_a^b f(a + b - x) dx, we get I = int_(-pi/2)^(pi/2) 2^x cos^2 x/(2^x + 1) dx ... (2) — 1
  - On adding equations (1) and (2), we get 2I = int_(-pi/2)^(pi/2) cos^2 x dx = 2 int_0^(pi/2) cos^2 x dx => I = int_0^(pi/2) cos^2 x dx ... (3) — 1
  - Getting I = int_0^(pi/2) sin^2 x dx ... (4) — 0.5
  - On adding equations (3) and (4), we get 2I = int_0^(pi/2) 1 . dx => I = pi/4 — 0.5

## Idea 8 · The property ∫₀ᵃ f(x)dx = ∫₀ᵃ f(a−x)dx (and its use with sin and cos, and log)
- **SQP 2026-27 · Q33** · 5 mark(s) · evaluate or solve
  > Evaluate int_(-a)^a sqrt((a - x)/(a + x)) dx
  - I = int_(-a)^a sqrt((a - x)/(a + x) x (a - x)/(a - x)) dx — 0.5 *(also accepted: Alternate Method (printed ½ + ½ + 1 + 1 + 1 + 1): let x = a cos 2theta => dx = -2a sin(2theta) dtheta [½]; when x = -a, theta = pi/2 and x = a, theta = 0 [½]; I = -2a int_(pi/2)^0 tan theta sin(2theta) dtheta, I = 2a int_0^(pi/2) tan theta sin(2theta) dtheta ...(i) using int_a^b f(x)dx = -int_b^a f(x)dx [1]; I = 2a int_0^(pi/2) tan(pi/2 - theta) sin(pi - 2theta) dtheta using int_0^a f(x)dx = int_0^a f(a - x)dx [1]; I = 2a int_0^(pi/2) cot(theta) sin(2theta) dtheta ...(ii); adding (i) and (ii), 2I = 2a int_0^(pi/2) (tan theta + cot theta) sin(2theta) dtheta [1]; => I = 2a int_0^(pi/2) (sin^2 theta + cos^2 theta) dtheta => I = 2a int_0^(pi/2) 1 dtheta = 2a(pi/2) = pi*a [1])*
  - = int_(-a)^a (a - x)/sqrt(a^2 - x^2) dx = int_(-a)^a a/sqrt(a^2 - x^2) dx - int_(-a)^a x/sqrt(a^2 - x^2) dx = I_1 - I_2 — 1
  - I_1 = a int_(-a)^a 1/sqrt(a^2 - x^2) dx = 2a int_0^a 1/sqrt(a^2 - x^2) dx using int_(-a)^a f(x) dx = 2 int_0^a f(x) dx if f(-x) = f(x) — 1
  - I_1 = 2a [sin^-1(x/a)]_0^a = 2a(pi/2) = pi*a — 1
  - and I_2 = int_(-a)^a x/sqrt(a^2 - x^2) dx = 0 using int_(-a)^a f(x) dx = 0 if f(-x) = -f(x) — 1
  - I = I_1 - I_2 = pi*a — 0.5
- **Board 2026 · 65/1/1 · Q9** · 1 mark(s) · MCQ
  > The value of int_(-1)^1 x^3/(x^2 + 2|x| + 1) dx is Options: A) 0 | B) log 2 | C) 2 log 2 | D) (1/2) log 2
  - (A) — 1
- **Board 2026 · 65/3/3 · Q28** · 3 mark(s) · evaluate or solve
  > Evaluate : int_0^(pi/2) (sin^2 x)/(1 + sin 2x) dx
  - Let, I = int_0^(pi/2) (sin^2 x)/(1 + sin 2x) dx ...(1); Getting I = int_0^(pi/2) (cos^2 x)/(1 + sin 2x) dx ...(2) — 1
  - On adding equations (1) and (2), we get 2I = int_0^(pi/2) 1/(1 + sin 2x) dx — 0.5
  - => 2I = int_0^(pi/2) (1 - sin 2x)/(cos^2 2x) dx = int_0^(pi/2) sec^2 2x dx - int_0^(pi/2) sec 2x tan 2x dx — 0.5
  - => 2I = [tan 2x/2 - sec 2x/2]_0^(pi/2) => I = 1/2 — 1
- **Compartment 2026 · 65/7/1 · Q16** · 1 mark(s) · MCQ
  > If int_0^4 1/(x + sqrt(x)) dx = k log 3, then the value of k is : Options: A) 4 | B) -2 | C) -4 | D) 2
  - (D) — 1
- **Compartment 2026 · 65/7/2 · Q32** · 5 mark(s) · evaluate or solve
  > Evaluate : int_0^(pi/2) (sin^2 x)/(1 + sin x cos x) dx
  - Let I = int_0^(pi/2) (sin^2 x)/(1 + sin x cos x) dx = int_0^(pi/2) (cos^2 x)/(1 + sin x cos x) dx — 1
  - 2I = int_0^(pi/2) 1/(1 + sin x cos x) dx — 1
  - I = (1/2) int_0^(pi/2) (sec^2 x)/(1 + tan x + tan^2 x) dx — 0.5
  - Put tan x = p => sec^2 x dx = dp; I = (1/2) int_0^inf 1/(p^2 + p + 1) dp — 1
  - I = (1/2) int_0^inf 1/((p + 1/2)^2 + (sqrt(3)/2)^2) dp = [(1/sqrt(3)) tan^-1 ((2p + 1)/sqrt(3))]_0^inf — 1
  - I = (1/sqrt(3))(pi/3) = pi/(3 sqrt(3)) — 0.5
- **Compartment 2026 · 65/7/3 · Q32** · 5 mark(s) · evaluate or solve
  > Evaluate : I = int_(-pi)^pi (2x (1 + sin x))/(1 + cos^2 x) dx
  - I = int_(-pi)^pi 2x/(1 + cos^2 x) dx + int_(-pi)^pi (2x sin x)/(1 + cos^2 x) dx = 0 + 2 int_0^pi (2x sin x)/(1 + cos^2 x) dx — 1
  - = 2 int_0^pi (2(pi - x) sin x)/(1 + cos^2 x) dx; I = int_0^pi (2 pi sin x)/(1 + cos^2 x) dx — 1
  - Put cos x = t and sin x dx = - dt — 1
  - I = 2 pi int_1^(-1) (-1)/(1 + t^2) dt; I = 2 pi int_(-1)^1 1/(1 + t^2) dt — 0.5
  - = 2 pi [tan^-1 t]_(-1)^1 — 1
  - = pi^2 — 0.5
- **Board 2026 · 65/B · Q29 (VI paper)** · 3 mark(s) · evaluate or solve
  > Evaluate : int_0^pi x dx/(1 + sin x)
  - Let, I = int_0^pi x dx/(1 + sin x) = int_0^pi (pi - x) dx/(1 + sin x) — 0.5
  - 2I = pi int_0^pi 1/(1 + sin x) dx = pi int_0^pi (1 - sin x)/cos^2 x dx — 1
  - 2I = pi int_0^pi (sec^2 x - sec x tan x) dx = pi (tan x - sec x)_0^pi — 1
  - therefore I = pi — 0.5

## Idea 9 · Modulus and piecewise functions: splitting the interval
- **SQP 2026-27 · Q19** · 1 mark(s) · assertion–reason
  > Assertion: The value of the integral int_(-1)^1 |x - 2| dx is 4. Reason: If f(-x) = f(x) then int_(-a)^a f(x)dx = 2 int_0^a f(x)dx
  - (B) — 1
- **Board 2026 · 65/2/1 · Q27** · 3 mark(s) · evaluate or solve
  > Evaluate : int_(pi/12)^(5*pi/12) dx/(1 + sqrt(cot x))
  - I = int_(pi/12)^(5*pi/12) dx/(1 + sqrt(cot x)) = int_(pi/12)^(5*pi/12) sqrt(sin x)/(sqrt(sin x) + sqrt(cos x)) dx ...(i) — 0.5
  - Applying int_a^b f(x) dx = int_a^b f(a + b - x) dx, we get I = int_(pi/12)^(5*pi/12) sqrt(cos x)/(sqrt(cos x) + sqrt(sin x)) dx ...(ii) — 1
  - Adding (i) and (ii), 2I = int_(pi/12)^(5*pi/12) 1.dx — 1
  - = [x]_(pi/12)^(5*pi/12) = pi/3 => I = pi/6 — 0.5
- **Board 2026 · 65/2/1 · Q27 OR** · 3 mark(s) · evaluate or solve
  > Evaluate : int_(-pi/6)^(pi/2) (sin |x| + cos |x|) dx
  - I = int_(-pi/6)^(pi/2) (sin|x| + cos|x|) dx = int_(-pi/6)^0 (-sin x + cos x) dx + int_0^(pi/2) (sin x + cos x) dx — 1
  - = [cos x + sin x]_(-pi/6)^0 + [-cos x + sin x]_0^(pi/2) — 1
  - = (1 - sqrt(3)/2 + 1/2) + (1 + 1) = (1/2)(7 - sqrt(3)) — 1
- **Board 2026 · 65/3/1 · Q11** · 1 mark(s) · MCQ
  > int_(-1)^1 (1 - |x|) dx is equal to Options: A) 2 int_0^1 (1 + x) dx | B) 2 int_(-1)^0 (1 + x) dx | C) 0 | D) 2 int_(-1)^0 (1 - x) dx
  - (B) — 1
- **Compartment 2026 · 65/B/7 · Q29 (VI paper)** · 3 mark(s) · evaluate or solve
  > Evaluate : int_1^3 (|x - 1| + |x - 2| + |x - 3|) dx
  - int_1^3 (|x - 1| + |x - 2| + |x - 3|) dx = int_1^3 (x - 1) dx + int_1^2 (2 - x) dx + int_2^3 (x - 2) dx + int_1^3 (3 - x) dx — 1.5
  - = [x^2/2 - x]_1^3 + [2x - x^2/2]_1^2 + [x^2/2 - 2x]_2^3 + [3x - x^2/2]_1^3 — 1
  - = 2 + 1/2 + 1/2 + 2 = 5 — 0.5

## Idea 10 · Other properties of definite integrals
- **Board 2026 · 65/3/1 · Q27** · 3 mark(s) · evaluate or solve
  > Evaluate : int_0^pi (sin^2026 x)/(sin^2026 x + cos^2026 x) dx
  - Let I = int_0^pi sin^2026 x/(sin^2026 x + cos^2026 x) dx = 2 int_0^(pi/2) sin^2026 x/(sin^2026 x + cos^2026 x) dx — 1
  - Getting I = 2 int_0^(pi/2) cos^2026 x/(sin^2026 x + cos^2026 x) dx — 1
  - On adding, we get 2I = 2 int_0^(pi/2) 1 dx => I = pi/2 — 1

