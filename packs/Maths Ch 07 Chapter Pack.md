# Maths · Chapter 7 Integrals · Chapter Pack

*Built by the Mining Instructor on 2026-12-12; every number computed by `instructor/tools/pack.py` from the Maths vault. Based on 2 mined board years (2025, 2026), 39 board papers (main and compartment sets), plus the sample papers. Question text and scheme lines are the vault's, word for word; the vault writes maths in one line (x^2, sqrt(3), vec(E), 3e7 = 3 × 10^7).*

**How to read the counts.** A question is counted once however many sets printed it; a visually-impaired paper's own questions are counted apart; deleted-syllabus questions are left out of the teaching items.

## The chapter at a glance

**Weight** (average marks per main paper; OR = marks on the two sides of an internal choice, of which she answers one):

| Year | Papers | Compulsory | OR side A | OR side B |
|---|---|---|---|---|
| 2025 | 18 | 4.4 | 3.5 | 3.5 |
| 2026 | 15 | 5.0 | 4.0 | 4.0 |

**In all:** asked 116 times in 2 of 2 mined years (2025, 2026), in 39 of 39 papers, 289 marks in all (each question counted once). Visually-impaired papers only: 19 more.

**Most-asked question types:** numerical 64, MCQ 50, proof 2.

**Most-asked ideas:** The property ∫ from 0 to a of f(x) = ∫ from 0 to a of f(a − x) (20); Special integrals with a square root: ∫ dx/√(ax² + bx + c) and ∫ (px + q)/√(…) (12); Integration as the reverse of differentiation: simplify, then use standard forms (10); Definite integrals with |x − a|: split the interval at each corner (9); Evaluate with the fundamental theorem, often to find k or a (9); Substitution t = g(x) (8).

**Not asked in the mined years:** every syllabus topic of the chapter has been asked.

**NCERT star lines and case-passage sources:** the NCERT PDF is not in a repository yet, so points 9 and 10 below list only what the board papers themselves show (MI-00 D12).

**Value points:** point 3 gives each idea's value-point skeletons from the mining registry (the pattern phase's VERIFIED codes: what the schemes mark, mark by mark); point 7 prints a model question's scheme lines word for word for the most-asked ideas; the Bank holds every scheme line.

**Reserved for mocks: don't use:** 79 questions of this chapter in 2025 65/1, 2025 65/2, 2025 65/4, 2025 65/5, 2025 65/6, 2025 65/7 (every set of those series); the Bank lists each by uid.


## §7.2 Integration as an Inverse Process of Differentiation

### 1. Integration as the reverse of differentiation: simplify, then use standard forms

1. **Weight:** asked 10 times in 1 of 2 mined years (2025), in 16 of 39 papers, 10 marks in all; VI papers only: 1.
2. **The board's words:** "... is equal to" (7), "if ..., then f(x) is" (1), "let .... then, ... is" (1), "if ... such that ..., then ... is" (1).
3. **Value points** (what the scheme marks, from the mining registry's skeletons):
    - Simplify with identities or log laws, then integrate (MCQ): correct option from the key (1); no working is marked
    - Find a function from its derivative and a given value (MCQ): correct option from the key (1); no working is marked
4. **Twists** (each form, simplest first, one real example):
    - MCQ (10): Compartment 2025 · 65/S/1 · Q11 [1]: If d/dx f(x) = 3x^2 - 3/x^4 such that f(1) = 0, then f(x) is :
5. **Traps:** none recorded by the schemes for this idea yet.
6. **Not asked in:** 2026.
7. **Model question:** Compartment 2025 · 65/S/1 · Q11 [1]: If d/dx f(x) = 3x^2 - 3/x^4 such that f(1) = 0, then f(x) is : — A) 6x + 12/x^5 | B) x^4 - 1/x^3 + 2 | C) x^3 + 1/x^3 - 2 | D) x^3 + 1/x^3 + 2
    - (C) **[1]**
8. **2027 watch:** medium (asked in 1 of 2 years, 10 questions).
9. **Star lines:** NCERT not held yet.


## §7.3 Methods of Integration (substitution; trigonometric identities)

### 2. Substitution t = g(x)

1. **Weight:** asked 8 times in 2 of 2 mined years (2025, 2026), in 11 of 39 papers, 16 marks in all; VI papers only: 4; sample papers: 1.
2. **The board's words:** "... is equal to" (4), "find" (3), "then the value of ... is" (1), "evaluate" (1).
3. **Value points** (what the scheme marks, from the mining registry's skeletons):
    - Integrate by substitution: integrand rearranged and a substitution chosen with its differential (1/2); integral rewritten in the new variable as a standard form and integrated (1); result back in the original variable with the ...
    - Integrate by substitution and choose the result or a coefficient (MCQ): correct option from the key (1); no working is marked
4. **Twists** (each form, simplest first, one real example):
    - MCQ (5): Board 2026 · 65/1/1 · Q8 [1]: If int (3ax)/(b^2 + c^2x^2) dx = A log|b^2 + c^2x^2| + K, then the ...
    - numerical (4): SQP 2026-27 · Q21A [2]: Evaluate int 1/(x sqrt(x^6 - 1)) dx
5. **Traps:** none recorded by the schemes for this idea yet.
6. **Not asked in:** asked in every mined year.
7. **Model question:** Board 2026 · 65/3/1 · Q26A [3]: (a) Find : int dx/(x^(1/2) + x^(1/3))
    - Put x = t^6 => dx = 6t^5 dt **[1]**
    - int dx/(x^(1/2) + x^(1/3)) = 6 int t^5/(t^3 + t^2) dt = 6 int t^3/(t + 1) dt = 6 int (t^2 - t + 1 - 1/(t + 1)) dt **[1]**
    - = 6(t^3/3 - t^2/2 + t - log |t + 1|) + c = 2x^(1/2) - 3x^(1/3) + 6x^(1/6) - 6log|x^(1/6) + 1| + c **[1]**
8. **2027 watch:** medium (asked in 2 of 2 years, 8 questions).
9. **Star lines:** NCERT not held yet.
11. **Twin lineup:** Board 2026 · 65/3/1 · Q26A (the model question) | Board 2026 · 65/1/1 · Q8: int (3ax)/(b^2 + c^2x^2) dx = A log|b^2 + c^2x^2| + K | Board 2026 · 65/3/3 · Q14: int cos x/sqrt(sin^2 x + 1) dx

### 3. Simplify with a trig identity first, then integrate

1. **Weight:** asked 7 times in 2 of 2 mined years (2025, 2026), in 7 of 39 papers, 11 marks in all.
2. **The board's words:** "... is equal to" (5), "find" (2).
3. **Value points** (what the scheme marks, from the mining registry's skeletons):
    - Simplify with identities or log laws, then integrate (MCQ): correct option from the key (1); no working is marked
4. **Twists** (each form, simplest first, one real example):
    - MCQ (5): Board 2026 · 65/2/2 · Q1
    - numerical (2): all reserved for mocks
5. **Traps:** none recorded by the schemes for this idea yet.
6. **Not asked in:** asked in every mined year.
7. **Model question:** Board 2026 · 65/2/2 · Q1 [1]: int dx/(1 + cos x) is equal to (scheme lines in the Bank)
8. **2027 watch:** medium (asked in 2 of 2 years, 7 questions).
9. **Star lines:** NCERT not held yet.
11. **Twin lineup:** Board 2026 · 65/2/2 · Q1 (the model question) | Board 2026 · 65/2/3 · Q12: integrand 1/(sec x + tan x)

### 4. Substitutions with e^x and 2^x

1. **Weight:** asked 4 times in 2 of 2 mined years (2025, 2026), in 8 of 39 papers, 6 marks in all; sample papers: 1.
2. **The board's words:** "... is equal to" (2), "if ..., then ... is equal to" (1).
3. **Value points** (what the scheme marks, from the mining registry's skeletons):
    - Integrate by substitution and choose the result or a coefficient (MCQ): correct option from the key (1); no working is marked
4. **Twists** (each form, simplest first, one real example):
    - MCQ (4): SQP 2026-27 · Q12
    - numerical (1): Board 2026 · 65/2/1 · Q28
5. **Traps:** accepted alternative (2026 65/2/1 Q28, printed note): an equivalent form of the function, such as x - log(e^x + 1).
6. **Not asked in:** asked in every mined year.
7. **Model question:** Board 2026 · 65/2/1 · Q28 [3]: If d/dx (F(x)) = 1/(e^x + 1), then find F(x) given that F(0) = log (1/2). (scheme lines in the Bank)
8. **2027 watch:** medium (asked in 2 of 2 years, 4 questions).
9. **Star lines:** NCERT not held yet.
11. **Twin lineup:** Board 2026 · 65/2/1 · Q28 (the model question) | Board 2026 · 65/3/1 · Q10: int dx/(2^x + 2^-x)


## §7.4 Integrals of some Particular Functions

### 5. Special integrals with a square root: ∫ dx/√(ax² + bx + c) and ∫ (px + q)/√(…)

1. **Weight:** asked 12 times in 2 of 2 mined years (2025, 2026), in 19 of 39 papers, 34 marks in all; VI papers only: 2; sample papers: 1.
2. **The board's words:** "find" (7), "evaluate" (3), "... is equal to" (2), "is equal to" (1).
3. **Value points** (what the scheme marks, from the mining registry's skeletons):
    - Integrate expressions with a quadratic in the denominator or a root: integrand rewritten, by an identity or by completing the square, so that a square plus or minus a constant appears (1/2); substitution with its differential (1/2); special standard integral applied ...
    - Integrate a linear expression over a quadratic or its square root: numerator written as A times the derivative of the quadratic plus B, with A and B found (1); the two integrals separated, one by substitution and one by completing the square (1); result with the ...
4. **Twists** (each form, simplest first, one real example):
    - MCQ (3): Board 2026 · 65/4/1 · Q9 [1]: int dx/sqrt(25 - 16x^2) is equal to :
    - numerical (10): SQP 2026-27 · Q21B [2]: Evaluate int (cos x - sin x)/sqrt(sin(2x)) dx
5. **Traps:** none recorded by the schemes for this idea yet.
6. **Not asked in:** asked in every mined year.
7. **Model question:** Compartment 2026 · 65/7/1 · Q32 [5]: Evaluate : int_(pi/6)^(pi/3) (sin x + cos x)/sqrt(sin 2x) dx
    - Let I = int_(pi/6)^(pi/3) (sin x + cos x)/sqrt(sin 2x) dx. Put sin x - cos = t (sic; sin x - cos x = t) => (sin x + cos x) dx = dt **[1]**
    - when x = pi/6, t = (1 - sqrt(3))/2 and when x = pi/3, t = (sqrt(3) - 1)/2 **[1]**
    - Now cos x - sin x = t (sic; t = sin x - cos x was put; squaring either gives sin 2x = 1 - t^2) on squaring gives sin 2x = 1 - t^2. Therefore I = int_((1 - sqrt(3))/2)^((sqrt(3) - 1)/2) dt/sqrt(1 - t^2) **[1]**
    - = [sin^-1 t]_((1 - sqrt(3))/2)^((sqrt(3) - 1)/2) **[1]**
    - = 2 sin^-1 ((sqrt(3) - 1)/2) **[1]**
8. **2027 watch:** medium (asked in 2 of 2 years, 12 questions).
9. **Star lines:** NCERT not held yet.
11. **Twin lineup:** Compartment 2026 · 65/7/1 · Q32 (the model question) | Board 2026 · 65/1/1 · Q27A: int sqrt((x + 2)/(x - 2)) dx | Board 2026 · 65/2/1 · Q26: integrand (x + 2)/sqrt(9x - x^2)

### 6. Special integrals ∫ dx/(ax² + bx + c) and ∫ (px + q)/(ax² + bx + c)

1. **Weight:** asked 3 times in 2 of 2 mined years (2025, 2026), in 7 of 39 papers, 5 marks in all; VI papers only: 2.
2. **The board's words:** "... is equal to" (1), "integrate the function obtained in (i) with respect to" (1).
3. **Value points** (what the scheme marks, from the mining registry's skeletons):
    - Integrate a special standard form of a quadratic or its root (MCQ): correct option from the key (1); no working is marked
4. **Twists** (each form, simplest first, one real example):
    - MCQ (1): all reserved for mocks
    - numerical (2): Board 2026 · 65/2/1 · Q37(ii)
5. **Traps:** none recorded by the schemes for this idea yet.
6. **Not asked in:** asked in every mined year.
7. **Model question:** Board 2026 · 65/3/1 · Q28B [3]: (b) Find : int (x + 3)/(x^2 + 4x + 5) dx (scheme lines in the Bank)
8. **2027 watch:** medium (asked in 2 of 2 years, 3 questions).
9. **Star lines:** NCERT not held yet. 10. **Case passages on it:** Board 2026 · 65/2/1 · Q37(ii).


## §7.5 Integration by Partial Fractions

### 7. Partial fractions with linear and quadratic factors

1. **Weight:** asked 8 times in 2 of 2 mined years (2025, 2026), in 12 of 39 papers, 36 marks in all; VI papers only: 2.
2. **The board's words:** "find" (8).
3. **Value points** (what the scheme marks, from the mining registry's skeletons):
    - Integrate a rational function with linear and quadratic factors by partial fractions: partial fractions A over the linear factor plus Bx + C over the quadratic (1/2 to 2); constants found (1 to 1 ...
4. **Twists** (each form, simplest first, one real example):
    - numerical (8): Compartment 2025 · 65/S/2 · Q26B
5. **Traps:** none recorded by the schemes for this idea yet.
6. **Not asked in:** asked in every mined year.
7. **Model question:** Board 2026 · 65/4/1 · Q32A [5]: (a) Find : int x/((x - 1)(x^2 + 4)) dx (scheme lines in the Bank)
8. **2027 watch:** medium (asked in 2 of 2 years, 8 questions).
9. **Star lines:** NCERT not held yet.
11. **Twin lineup:** Board 2026 · 65/4/1 · Q32A (the model question) | Compartment 2025 · 65/S/2 · Q26B: int dx/((x + 2)(x^2 + 1))

### 8. Two quadratic factors: put t = x²

1. **Weight:** asked 3 times in 2 of 2 mined years (2025, 2026), in 7 of 39 papers, 11 marks in all; VI papers only: 1.
2. **The board's words:** "find" (3).
3. **Value points** (what the scheme marks, from the mining registry's skeletons):
    - Integrate a rational function in x squared using partial fractions: x squared put equal to t and the partial fractions set up (1/2 to 1); constants found (1); parts written back ...
4. **Twists** (each form, simplest first, one real example):
    - numerical (3): Board 2026 · 65/1/1 · Q27B
5. **Traps:** 2025 65/4/3 Q34B: the scheme prints sin x dx = dt for cos x = t (sic); the minus sign of the differential is carried on ....
6. **Not asked in:** asked in every mined year.
7. **Model question:** Board 2026 · 65/1/1 · Q27B [3]: Find : int x^2/((x^2 + 9)(x^2 + 16)) dx (scheme lines in the Bank)
8. **2027 watch:** medium (asked in 2 of 2 years, 3 questions).
9. **Star lines:** NCERT not held yet.

### 9. Substitute t = sin x first, then partial fractions

1. **Weight:** asked 3 times in 2 of 2 mined years (2025, 2026), in 5 of 39 papers, 13 marks in all.
2. **The board's words:** "find" (3).
3. **Value points** (what the scheme marks, from the mining registry's skeletons):
    - Substitute, then integrate the resulting rational function by partial fractions: integrand rearranged, with an identity where needed, and the substitution with its differential (1/2 to 2); ...
4. **Twists** (each form, simplest first, one real example):
    - numerical (3): Board 2026 · 65/3/1 · Q28A
5. **Traps:** 2025 65/4/3 Q34B: the scheme prints sin x dx = dt for cos x = t (sic); the minus sign of the differential is carried on ....
6. **Not asked in:** asked in every mined year.
7. **Model question:** Board 2026 · 65/3/1 · Q28A [3]: (a) Find : int cos x/((2 + sin x)(4 + sin x)) dx (scheme lines in the Bank)
8. **2027 watch:** medium (asked in 2 of 2 years, 3 questions).
9. **Star lines:** NCERT not held yet.


## §7.6 Integration by Parts

### 10. By parts with an inverse trig or log function (ILATE)

1. **Weight:** asked 8 times in 2 of 2 mined years (2025, 2026), in 12 of 39 papers, 24 marks in all.
2. **The board's words:** "evaluate" (4), "find" (2).
3. **Value points** (what the scheme marks, from the mining registry's skeletons):
    - Simplify an inverse trigonometric integrand by substitution, then integrate by parts: substitution or identity, with its differential, that simplifies the inverse trigonometric function (1 to 2); ...
4. **Twists** (each form, simplest first, one real example):
    - MCQ (2): Compartment 2026 · 65/7/1 · Q13
    - numerical (6): Board 2026 · 65/1/1 · Q26
5. **Traps:** none recorded by the schemes for this idea yet.
6. **Not asked in:** asked in every mined year.
7. **Model question:** Board 2026 · 65/4/1 · Q32B [5]: (b) Evaluate : int_0^1 (x tan^-1 x)/(1 + x^2)^(3/2) dx (scheme lines in the Bank)
8. **2027 watch:** medium (asked in 2 of 2 years, 8 questions).
9. **Star lines:** NCERT not held yet.
11. **Twin lineup:** Board 2026 · 65/4/1 · Q32B (the model question) | Board 2026 · 65/1/1 · Q26: int_0^1 x tan^-1 x dx

### 11. The form ∫ e^x [f(x) + f′(x)] dx

1. **Weight:** asked 5 times in 2 of 2 mined years (2025, 2026), in 7 of 39 papers, 7 marks in all; VI papers only: 2.
2. **The board's words:** "... is equal to" (3), "if ... then ... is equal to" (1).
3. **Value points** (what the scheme marks, from the mining registry's skeletons):
    - Recognise an integrand as the derivative of a product (MCQ): correct option from the key (1); no working is marked
4. **Twists** (each form, simplest first, one real example):
    - MCQ (4): Compartment 2026 · 65/7/3 · Q13
    - numerical (1): all reserved for mocks
5. **Traps:** none recorded by the schemes for this idea yet.
6. **Not asked in:** asked in every mined year.
7. **Model question:** Compartment 2026 · 65/7/3 · Q13 [1]: int e^x ((2 + sin 2x)/(1 + cos 2x)) dx is equal to : (scheme lines in the Bank)
8. **2027 watch:** medium (asked in 2 of 2 years, 5 questions).
9. **Star lines:** NCERT not held yet.

### 12. Split and integrate (x ± sin x)/(1 ± cos x)

1. **Weight:** asked 3 times in 2 of 2 mined years (2025, 2026), in 5 of 39 papers, 8 marks in all.
2. **The board's words:** "find" (3).
3. **Value points** (what the scheme marks, from the mining registry's skeletons):
    - Split using half-angle identities and integrate by parts so terms cancel: integrand rewritten with half-angle identities and split into two integrals (1/2 to 1); one part integrated ...
4. **Twists** (each form, simplest first, one real example):
    - numerical (3): Board 2026 · 65/5/1 · Q27A
5. **Traps:** none recorded by the schemes for this idea yet.
6. **Not asked in:** asked in every mined year.
7. **Model question:** Board 2026 · 65/5/1 · Q27A [3]: (a) Find : int (x - sin x)/(1 - cos x) dx (scheme lines in the Bank)
8. **2027 watch:** medium (asked in 2 of 2 years, 3 questions).
9. **Star lines:** NCERT not held yet.


## §7.7 Definite Integral; Evaluation by Substitution (7.9); Properties of Definite Integrals (7.10)

### 13. The property ∫ from 0 to a of f(x) = ∫ from 0 to a of f(a − x)

1. **Weight:** asked 20 times in 2 of 2 mined years (2025, 2026), in 25 of 39 papers, 64 marks in all; VI papers only: 1.
2. **The board's words:** "evaluate" (15), "... is equal to" (2), "show that" (1), "if ..., then the value of ... is" (1).
3. **Value points** (what the scheme marks, from the mining registry's skeletons):
    - Evaluate a definite integral using the sum of limits minus variable property: property that the integral of f(x) from a to b equals that of f(a + b - x) applied (1 to 2); the two forms added (1/2 to 1); the simpler integral evaluated, by a substitution or identity where needed ...
    - Evaluate a definite integral or find an unknown in it (MCQ): correct option from the key (1); no working is marked
4. **Twists** (each form, simplest first, one real example):
    - MCQ (4): Compartment 2026 · 65/7/1 · Q16 [1]: If int_0^4 1/(x + sqrt(x)) dx = k log 3, then the value of k is :
    - numerical (15): Board 2026 · 65/2/1 · Q27A [3]: Evaluate : int_(pi/12)^(5*pi/12) dx/(1 + sqrt(cot x))
    - proof (1): all reserved for mocks
5. **Traps:** none recorded by the schemes for this idea yet.
6. **Not asked in:** asked in every mined year.
7. **Model question:** Compartment 2026 · 65/7/2 · Q32 [5]: Evaluate : int_0^(pi/2) (sin^2 x)/(1 + sin x cos x) dx
    - Let I = int_0^(pi/2) (sin^2 x)/(1 + sin x cos x) dx = int_0^(pi/2) (cos^2 x)/(1 + sin x cos x) dx **[1]**
    - 2I = int_0^(pi/2) 1/(1 + sin x cos x) dx **[1]**
    - I = (1/2) int_0^(pi/2) (sec^2 x)/(1 + tan x + tan^2 x) dx **[0.5]**
    - Put tan x = p => sec^2 x dx = dp; I = (1/2) int_0^inf 1/(p^2 + p + 1) dp **[1]**
    - I = (1/2) int_0^inf 1/((p + 1/2)^2 + (sqrt(3)/2)^2) dp = [(1/sqrt(3)) tan^-1 ((2p + 1)/sqrt(3))]_0^inf **[1]**
    - I = (1/sqrt(3))(pi/3) = pi/(3 sqrt(3)) **[0.5]**
8. **2027 watch:** medium (asked in 2 of 2 years, 20 questions).
9. **Star lines:** NCERT not held yet.
11. **Twin lineup:** Compartment 2026 · 65/7/2 · Q32 (the model question) | Board 2026 · 65/2/1 · Q27A: int_(pi/12)^(5*pi/12) dx/(1 + sqrt(cot x)) | Board 2026 · 65/3/1 · Q27: int_0^pi (sin^2026 x)/(sin^2026 x + cos^2026 x) dx

### 14. Definite integrals with |x − a|: split the interval at each corner

1. **Weight:** asked 9 times in 2 of 2 mined years (2025, 2026), in 16 of 39 papers, 23 marks in all; VI papers only: 3; sample papers: 1.
2. **The board's words:** "evaluate" (5), "is equal to" (1), "the value of ... is" (1), "then show that" (1).
3. **Value points** (what the scheme marks, from the mining registry's skeletons):
    - Evaluate a definite integral of a modulus function by splitting the interval: interval split at the zeros of the expressions inside the moduli, with the signs removed (1 to 1 1/2); each part integrated between its limits (1); value (1/2 to 1)
    - Use a property of definite integrals to evaluate or rewrite one (MCQ): correct option from the key (1); no working is marked
4. **Twists** (each form, simplest first, one real example):
    - MCQ (3): Board 2026 · 65/1/1 · Q9 [1]: The value of int_(-1)^1 x^3/(x^2 + 2|x| + 1) dx is
    - assertion-reason (1): SQP 2026-27 · Q19 [1]: Assertion: The value of the integral int_(-1)^1 |x - 2| dx is 4. ...
    - numerical (5): Board 2026 · 65/2/1 · Q27B [3]: Evaluate : int_(-pi/6)^(pi/2) (sin |x| + cos |x|) dx
    - proof (1): Board 2026 · 65/1/1 · Q28 [3]: If I_1 = int_(-pi/4)^(pi/4) dx/(1 + cos 2x) and I_2 = ...
5. **Traps:** none recorded by the schemes for this idea yet.
6. **Not asked in:** asked in every mined year.
7. **Model question:** Board 2026 · 65/1/1 · Q28 [3]: If I_1 = int_(-pi/4)^(pi/4) dx/(1 + cos 2x) and I_2 = int_(-1/2)^(1/2) |x| dx, then show that I_1 - 4I_2 = 0.
    - I_1 = 2 int_0^(pi/4) dx/(1 + cos 2x), (1/(1 + cos 2x) is an even function) = 2 int_0^(pi/4) dx/(2cos^2 x) = int_0^(pi/4) sec^2 x dx = [tan x]_0^(pi/4) = 1 **[1.5]**
    - I_2 = 2 int_0^(1/2) |x| dx, (|x| is an even function) **[0.5]**
    - = 2 int_0^(1/2) x dx = [x^2]_0^(1/2) = 1/4 **[0.5]**
    - I_1 - 4I_2 = 0 **[0.5]**
8. **2027 watch:** medium (asked in 2 of 2 years, 9 questions).
9. **Star lines:** NCERT not held yet.
11. **Twin lineup:** Board 2026 · 65/1/1 · Q28 (the model question) | Board 2026 · 65/2/1 · Q27B: int_(-pi/6)^(pi/2) (sin |x| + cos |x|) dx | Board 2026 · 65/3/1 · Q11: int_(-1)^1 (1 - |x|) dx

### 15. Odd and even functions over a symmetric interval (−a to a)

1. **Weight:** asked 3 times in 2 of 2 mined years (2025, 2026), in 5 of 39 papers, 9 marks in all; sample papers: 1.
2. **The board's words:** "evaluate" (3), "for a function ..., which of the following holds true" (1).
3. **Value points** (what the scheme marks, from the mining registry's skeletons):
    - Evaluate a definite integral using even, odd or symmetry properties: integrand rationalised (1/2); integral split into two parts (1); first part even, so int_(-a)^a f(x) dx = 2 ...
4. **Twists** (each form, simplest first, one real example):
    - MCQ (1): all reserved for mocks
    - numerical (3): Board 2026 · 65/3/2 · Q31
5. **Traps:** none recorded by the schemes for this idea yet.
6. **Not asked in:** asked in every mined year.
7. **Model question:** Compartment 2026 · 65/7/3 · Q32 [5]: Evaluate : I = int_(-pi)^pi (2x (1 + sin x))/(1 + cos^2 x) dx (scheme lines in the Bank)
8. **2027 watch:** medium (asked in 2 of 2 years, 3 questions).
9. **Star lines:** NCERT not held yet.
11. **Twin lineup:** Compartment 2026 · 65/7/3 · Q32 (the model question) | Board 2026 · 65/3/2 · Q31: int_(-pi/2)^(pi/2) (cos^2 x)/(2^x + 1) dx

### 16. The property ∫ from 0 to 2a of f(x) dx

1. **Weight:** asked 1 time in 1 of 2 mined years (2025), in 1 of 39 papers, 1 mark in all.
2. **The board's words:** "if ..., then ... is" (1).
3. **Value points** (what the scheme marks, from the mining registry's skeletons):
    - Use a property of definite integrals to evaluate or rewrite one (MCQ): correct option from the key (1); no working is marked
4. **Twists** (each form, simplest first, one real example):
    - MCQ (1): all reserved for mocks
5. **Traps:** none recorded by the schemes for this idea yet.
6. **Not asked in:** 2026.
7. **Model question:** none usable yet (every board question on it is reserved, figure-bound or has no scheme).
8. **2027 watch:** low (asked 1 time, only in 2025).
9. **Star lines:** NCERT not held yet.

### 17. Evaluate a definite integral, then use its properties

1. **Weight:** not asked in the mined board years (2025, 2026); VI papers only: 1.
2. **The board's words:** MCQ only ("select the correct answer").
3. **Value points** (what the scheme marks, from the mining registry's skeletons):
    - Use a property of definite integrals to evaluate or rewrite one (MCQ): correct option from the key (1); no working is marked
4. **Twists** (each form, simplest first, one real example):
5. **Traps:** none recorded by the schemes for this idea yet.
6. **Not asked in:** 2025, 2026.
7. **Model question:** none usable yet (every board question on it is reserved, figure-bound or has no scheme).
8. **2027 watch:** low (not asked in the mined board years).
9. **Star lines:** NCERT not held yet.


## §7.8 Fundamental Theorem of Calculus

### 18. Evaluate with the fundamental theorem, often to find k or a

1. **Weight:** asked 9 times in 2 of 2 mined years (2025, 2026), in 14 of 39 papers, 11 marks in all.
2. **The board's words:** "if ..., then the value of k is" (3), "the value of ... is" (2), "if ..., then" (1), "find the values of" (1).
3. **Value points** (what the scheme marks, from the mining registry's skeletons):
    - Evaluate a definite integral or find an unknown in it (MCQ): correct option from the key (1); no working is marked
    - Find unknown limits from given values of definite integrals: first integral evaluated and equated to its value (1); second integral evaluated and equated to its value (1); limits found (1)
4. **Twists** (each form, simplest first, one real example):
    - MCQ (8): Board 2026 · 65/2/1 · Q9 [1]: If int_0^(2a) 1/(1 + 4x^2) dx = pi/6, then the value of a is
    - numerical (1): all reserved for mocks
5. **Traps:** none recorded by the schemes for this idea yet.
6. **Not asked in:** asked in every mined year.
7. **Model question:** Board 2026 · 65/2/1 · Q9 [1]: If int_0^(2a) 1/(1 + 4x^2) dx = pi/6, then the value of a is — A) sqrt(3)/4 | B) sqrt(3)/2 | C) sqrt(3) | D) 2*sqrt(3)
    - (A) **[1]**
8. **2027 watch:** medium (asked in 2 of 2 years, 9 questions).
9. **Star lines:** NCERT not held yet.
11. **Twin lineup:** Board 2026 · 65/2/1 · Q9 (the model question) | Board 2026 · 65/4/1 · Q10: int_0^1 dx/(e^x + e^-x) = tan^-1 e + k | Board 2026 · 65/5/1 · Q11: int_(-5)^(-1) (1/x) dx


## Practice sets by section
*Board twins per question type, unreserved, simplest first; NCERT exercises come when the NCERT PDF is in a repository.*

- **§7.2** MCQ: Compartment 2025 · 65/S/1 · Q11.
- **§7.3** MCQ: Board 2026 · 65/1/1 · Q8; numerical: Board 2026 · 65/3/1 · Q26A.
- **§7.4** MCQ: Board 2026 · 65/4/1 · Q9; numerical: Board 2026 · 65/1/1 · Q27A.
- **§7.5** numerical: Board 2026 · 65/1/1 · Q27B.
- **§7.6** MCQ: Compartment 2026 · 65/7/1 · Q13; numerical: Board 2026 · 65/1/1 · Q26.
- **§7.7** MCQ: Compartment 2026 · 65/7/1 · Q16; numerical: Board 2026 · 65/2/1 · Q27A; proof: Board 2026 · 65/1/1 · Q28.
- **§7.8** MCQ: Board 2026 · 65/2/1 · Q9.

## The lock list (ranked by how often the board asked it)

- The property ∫ from 0 to a of f(x) = ∫ from 0 to a of f(a − x) · proof · 1×
- Definite integrals with |x − a|: split the interval at each corner · proof · 1×

## MCQ and assertion-reason patterns

- MCQs asked: 50; assertion-reason: 0 with keys none recorded.

## Derivations and their syllabus limits

- Fundamental theorem of calculus: 0 derivation questions; syllabus: without proof.

## Question types and their marks

| Type | Asked | By marks |
|---|---|---|
| numerical | 64 | 1 m × 1, 2 m × 3, 3 m × 37, 5 m × 23 |
| MCQ | 50 | 1 m × 50 |
| proof | 2 | 3 m × 2 |
