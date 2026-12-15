# Maths · Chapter 7 Integrals · Chapter Pack

*Built by the Mining Instructor on 2026-12-15; every number computed by `instructor/tools/pack.py` from the Maths vault. Based on 3 mined board years (2024, 2025, 2026), 57 board papers (main and compartment sets), plus the sample papers. Question text and scheme lines are the vault's, word for word; the vault writes maths in one line (x^2, sqrt(3), vec(E), 3e7 = 3 × 10^7). Text in *[note: …]* inside a scheme line is the miner's reading note (what the scheme drew, how its marks were printed), not the board's words.*

**How to read the counts.** A question is counted once however many sets printed it; a visually-impaired paper's own questions are counted apart; deleted-syllabus questions are left out of the teaching items.

## The chapter at a glance

**Weight** (average marks per main paper; OR = marks on the two sides of an internal choice, of which she answers one):

| Year | Papers | Compulsory | OR side A | OR side B |
|---|---|---|---|---|
| 2024 | 15 | 3.8 | 5.2 | 5.2 |
| 2025 | 18 | 4.4 | 3.5 | 3.5 |
| 2026 | 15 | 5.0 | 4.0 | 4.0 |

**In all:** asked 176 times in 3 of 3 mined years (2024, 2025, 2026), in 57 of 57 papers, 426 marks in all (each question counted once). Visually-impaired papers only: 24 more.

**Most-asked question types:** numerical 103, MCQ 71, proof 2.

**Most-asked ideas:** Special integrals with a square root: ∫ dx/√(ax² + bx + c) and ∫ (px + q)/√(…) (19); Evaluate with the fundamental theorem, often to find k or a (19); The property ∫ from 0 to a of f(x) = ∫ from 0 to a of f(a − x) (17); Integration by parts: choose u by ILATE (13); Substitution t = g(x) (12); Partial fractions with linear and quadratic factors (12).

**Not asked in the mined years:** every syllabus topic of the chapter has been asked.

**NCERT star lines and case-passage sources:** the NCERT PDF is not in a repository yet, so points 9 and 10 below list only what the board papers themselves show (MI-00 D12).

**Value points:** point 3 gives each idea's value-point skeletons from the mining registry (the pattern phase's VERIFIED codes: what the schemes mark, mark by mark); point 7 prints a model question's scheme lines word for word for the most-asked ideas; the Bank holds every scheme line.

**Reserved for mocks: don't use:** 148 questions of this chapter in 2024 65/1, 2024 65/2, 2024 65/3, 2024 65/4, 2025 65/1, 2025 65/2, 2025 65/4, 2025 65/5, 2025 65/6, 2025 65/7 (every set of those series); the Bank lists each by uid.


## §7.2 Integration as an Inverse Process of Differentiation

### 1. Integration as the reverse of differentiation: simplify, then use standard forms

1. **Weight:** asked 9 times in 2 of 3 mined years (2024, 2025), in 11 of 57 papers, 9 marks in all; VI papers only: 2.
2. **The board's words:** "... is equal to" (7), "anti-derivative of ..., ..., is" (1).
3. **Value points** (what the scheme marks, from the mining registry's skeletons):
    - Simplify with identities or log laws, then integrate (MCQ): correct option from the key (1); no working is marked
4. **Twists** (each form, simplest first, one real example):
    - MCQ (9): all reserved for mocks
5. **Traps:** none recorded by the schemes for this idea yet.
6. **Not asked in:** 2026.
7. **Model question:** none usable yet (every board question on it is reserved, figure-bound or has no scheme).
8. **2027 watch:** medium (asked in 2 of 3 years, 9 questions).
9. **Star lines:** NCERT not held yet.

### 2. Find a function from its derivative and a given value

1. **Weight:** asked 4 times in 3 of 3 mined years (2024, 2025, 2026), in 12 of 57 papers, 7 marks in all.
2. **The board's words:** "given ... and ..., find" (1), "let .... then, ... is" (1).
3. **Value points** (what the scheme marks, from the mining registry's skeletons):
    - Find a function from its derivative and a given value: function written as the integral of the given derivative (1); integrand rearranged and integrated (1); ...
4. **Twists** (each form, simplest first, one real example):
    - MCQ (2): Compartment 2025 · 65/S/1 · Q11
    - numerical (2): Board 2026 · 65/2/1 · Q28
5. **Traps:** accepted alternative (2026 65/2/1 Q28, printed note): an equivalent form of the function, such as x - log(e^x + 1).
6. **Not asked in:** asked in every mined year.
7. **Model question:** Board 2026 · 65/2/1 · Q28 [3]: If d/dx (F(x)) = 1/(e^x + 1), then find F(x) given that F(0) = log (1/2). (scheme lines in the Bank)
8. **2027 watch:** high (asked in 3 of 3 years, including 2025, 2026).
9. **Star lines:** NCERT not held yet.
11. **Twin lineup:** Board 2026 · 65/2/1 · Q28 (the model question) | Compartment 2025 · 65/S/1 · Q11: d/dx f(x) = 3x^2 - 3/x^4; f(1) = 0


## §7.3 Methods of Integration (substitution; trigonometric identities)

### 3. Substitution t = g(x)

1. **Weight:** asked 12 times in 3 of 3 mined years (2024, 2025, 2026), in 16 of 57 papers, 28 marks in all; VI papers only: 4; sample papers: 1.
2. **The board's words:** "find" (4), "... is equal to" (4), "evaluate" (4), "then the value of ... is" (1).
3. **Value points** (what the scheme marks, from the mining registry's skeletons):
    - Integrate by substitution: integrand rearranged and a substitution chosen with its differential (1/2); integral rewritten in the new variable as a standard form and integrated (1); result back in the original variable with the ...
    - Integrate by substitution and choose the result or a coefficient (MCQ): correct option from the key (1); no working is marked
4. **Twists** (each form, simplest first, one real example):
    - MCQ (5): Board 2026 · 65/1/1 · Q8 [1]: If int (3ax)/(b^2 + c^2x^2) dx = A log|b^2 + c^2x^2| + K, then the ...
    - numerical (8): SQP 2026-27 · Q21A [2]: Evaluate int 1/(x sqrt(x^6 - 1)) dx
5. **Traps:** none recorded by the schemes for this idea yet.
6. **Not asked in:** asked in every mined year.
7. **Model question:** Board 2026 · 65/3/1 · Q26A [3]: (a) Find : int dx/(x^(1/2) + x^(1/3))
    - Put x = t^6 => dx = 6t^5 dt **[1]**
    - int dx/(x^(1/2) + x^(1/3)) = 6 int t^5/(t^3 + t^2) dt = 6 int t^3/(t + 1) dt = 6 int (t^2 - t + 1 - 1/(t + 1)) dt **[1]**
    - = 6(t^3/3 - t^2/2 + t - log |t + 1|) + c = 2x^(1/2) - 3x^(1/3) + 6x^(1/6) - 6log|x^(1/6) + 1| + c **[1]**
8. **2027 watch:** high (asked in 3 of 3 years, including 2025, 2026).
9. **Star lines:** NCERT not held yet.
11. **Twin lineup:** Board 2026 · 65/3/1 · Q26A (the model question) | Board 2026 · 65/1/1 · Q8: int (3ax)/(b^2 + c^2x^2) dx = A log|b^2 + c^2x^2| + K | Compartment 2025 · 65/S/1 · Q10: integrand (3 cos sqrt(x))/sqrt(x)

### 4. Simplify with a trig identity first, then integrate

1. **Weight:** asked 10 times in 3 of 3 mined years (2024, 2025, 2026), in 11 of 57 papers, 18 marks in all.
2. **The board's words:** "... is equal to" (5), "evaluate" (3).
3. **Value points** (what the scheme marks, from the mining registry's skeletons):
    - Integrate trigonometric functions using identities: integrand rewritten with a double-angle or half-angle identity (1); simplified to a form with a standard ...
4. **Twists** (each form, simplest first, one real example):
    - MCQ (5): Board 2026 · 65/2/2 · Q1
    - numerical (5): all reserved for mocks
5. **Traps:** none recorded by the schemes for this idea yet.
6. **Not asked in:** asked in every mined year.
7. **Model question:** Board 2026 · 65/2/2 · Q1 [1]: int dx/(1 + cos x) is equal to (scheme lines in the Bank)
8. **2027 watch:** high (asked in 3 of 3 years, including 2025, 2026).
9. **Star lines:** NCERT not held yet.
11. **Twin lineup:** Board 2026 · 65/2/2 · Q1 (the model question) | Board 2026 · 65/2/3 · Q12: integrand 1/(sec x + tan x)

### 5. Substitutions with e^x and 2^x

1. **Weight:** asked 4 times in 2 of 3 mined years (2024, 2025), in 9 of 57 papers, 6 marks in all; sample papers: 1.
2. **The board's words:** "find" (2), "... is equal to" (1).
3. **Value points** (what the scheme marks, from the mining registry's skeletons):
    - Integrate by substitution and choose the result or a coefficient (MCQ): correct option from the key (1); no working is marked
4. **Twists** (each form, simplest first, one real example):
    - MCQ (3): SQP 2026-27 · Q12
    - numerical (2): Board 2024 · 65/5/1 · Q24A
5. **Traps:** none recorded by the schemes for this idea yet.
6. **Not asked in:** 2026.
7. **Model question:** Board 2024 · 65/5/1 · Q24A [2]: (a) Find : int cos^3 x e^(log sin x) dx (scheme lines in the Bank)
8. **2027 watch:** medium (asked in 2 of 3 years, 4 questions).
9. **Star lines:** NCERT not held yet.
11. **Twin lineup:** Board 2024 · 65/5/1 · Q24A (the model question) | Compartment 2024 · 65/S/2 · Q11: int e^(3 log x) (x^4 + 1)^-1 dx


## §7.4 Integrals of some Particular Functions

### 6. Special integrals with a square root: ∫ dx/√(ax² + bx + c) and ∫ (px + q)/√(…)

1. **Weight:** asked 19 times in 3 of 3 mined years (2024, 2025, 2026), in 27 of 57 papers, 51 marks in all; VI papers only: 2; sample papers: 1.
2. **The board's words:** "find" (11), "... is equal to" (4), "evaluate" (3), "the integral ... is equal to" (1).
3. **Value points** (what the scheme marks, from the mining registry's skeletons):
    - Integrate expressions with a quadratic in the denominator or a root: integrand rewritten, by an identity or by completing the square, so that a square plus or minus a constant appears (1/2); substitution with its differential (1/2); special standard integral applied ...
    - Integrate a linear expression over a quadratic or its square root: numerator written as A times the derivative of the quadratic plus B, with A and B found (1); the two integrals separated, one by substitution and one by completing the square (1); result with the ...
4. **Twists** (each form, simplest first, one real example):
    - MCQ (6): Board 2026 · 65/4/1 · Q9 [1]: int dx/sqrt(25 - 16x^2) is equal to :
    - numerical (14): SQP 2026-27 · Q21B [2]: Evaluate int (cos x - sin x)/sqrt(sin(2x)) dx
5. **Traps:** none recorded by the schemes for this idea yet.
6. **Not asked in:** asked in every mined year.
7. **Model question:** Compartment 2026 · 65/7/1 · Q32 [5]: Evaluate : int_(pi/6)^(pi/3) (sin x + cos x)/sqrt(sin 2x) dx
    - Let I = int_(pi/6)^(pi/3) (sin x + cos x)/sqrt(sin 2x) dx. Put sin x - cos = t *[note: sic; sin x - cos x = t]* => (sin x + cos x) dx = dt **[1]**
    - when x = pi/6, t = (1 - sqrt(3))/2 and when x = pi/3, t = (sqrt(3) - 1)/2 **[1]**
    - Now cos x - sin x = t *[note: sic; t = sin x - cos x was put; squaring either gives sin 2x = 1 - t^2]* on squaring gives sin 2x = 1 - t^2. Therefore I = int_((1 - sqrt(3))/2)^((sqrt(3) - 1)/2) dt/sqrt(1 - t^2) **[1]**
    - = [sin^-1 t]_((1 - sqrt(3))/2)^((sqrt(3) - 1)/2) **[1]**
    - = 2 sin^-1 ((sqrt(3) - 1)/2) **[1]**
8. **2027 watch:** high (asked in 3 of 3 years, including 2025, 2026).
9. **Star lines:** NCERT not held yet.
11. **Twin lineup:** Compartment 2026 · 65/7/1 · Q32 (the model question) | Board 2026 · 65/1/1 · Q27A: int sqrt((x + 2)/(x - 2)) dx | Board 2026 · 65/2/1 · Q26: integrand (x + 2)/sqrt(9x - x^2)

### 7. Special integrals ∫ dx/(ax² + bx + c) and ∫ (px + q)/(ax² + bx + c)

1. **Weight:** asked 9 times in 3 of 3 mined years (2024, 2025, 2026), in 15 of 57 papers, 21 marks in all; VI papers only: 3.
2. **The board's words:** "find" (4), "evaluate" (2).
3. **Value points** (what the scheme marks, from the mining registry's skeletons):
    - Integrate expressions with a quadratic in the denominator or a root: integrand rewritten, by an identity or by completing the square, so that a square plus or minus a constant ...
4. **Twists** (each form, simplest first, one real example):
    - numerical (7): Board 2026 · 65/2/1 · Q37(ii)
    - MCQ (2): Board 2026 · 65/3/1 · Q10
5. **Traps:** none recorded by the schemes for this idea yet.
6. **Not asked in:** asked in every mined year.
7. **Model question:** Board 2026 · 65/3/1 · Q28B [3]: (b) Find : int (x + 3)/(x^2 + 4x + 5) dx (scheme lines in the Bank)
8. **2027 watch:** high (asked in 3 of 3 years, including 2025, 2026).
9. **Star lines:** NCERT not held yet. 10. **Case passages on it:** Board 2026 · 65/2/1 · Q37(ii).
11. **Twin lineup:** Board 2026 · 65/3/1 · Q28B (the model question) | Board 2024 · 65/5/1 · Q24B: int 1/(5 + 4x - x^2) dx


## §7.5 Integration by Partial Fractions

### 8. Partial fractions with linear and quadratic factors

1. **Weight:** asked 12 times in 3 of 3 mined years (2024, 2025, 2026), in 20 of 57 papers, 46 marks in all; VI papers only: 2.
2. **The board's words:** "find" (12).
3. **Value points** (what the scheme marks, from the mining registry's skeletons):
    - Integrate a rational function with linear and quadratic factors by partial fractions: partial fractions A over the linear factor plus Bx + C over the quadratic (1/2 to 2); constants found (1 to 1 1/2); parts integrated as logarithms and an inverse tangent, with the constant of ...
    - Integrate a rational function with a repeated linear factor by partial fractions: partial fractions with a term for each power of the repeated factor, constants found (2 1/2 to 3); each part integrated, the squared term as a power, with the constant of integration (2 to 2 1/2)
4. **Twists** (each form, simplest first, one real example):
    - numerical (12): Compartment 2024 · 65/S/1 · Q24A [2]: (a) Find : int ((x^3 - 1)/(x^3 - x)) dx
5. **Traps:** none recorded by the schemes for this idea yet.
6. **Not asked in:** asked in every mined year.
7. **Model question:** Board 2026 · 65/4/1 · Q32A [5]: (a) Find : int x/((x - 1)(x^2 + 4)) dx
    - Let x/((x - 1)(x^2 + 4)) = A/(x - 1) + (Bx + C)/(x^2 + 4) **[1]**
    - on solving we get, A = 1/5, B = -1/5, C = 4/5 **[1.5]**
    - so, int x/((x - 1)(x^2 + 4)) dx = (1/5) int dx/(x - 1) - (1/10) int 2x dx/(x^2 + 4) + (4/5) int dx/(x^2 + 4); int x/((x - 1)(x^2 + 4)) dx = (1/5) log|x - 1| - (1/10) log(x^2 + 4) + (2/5) tan^-1 (x/2) + c **[2.5]**
8. **2027 watch:** high (asked in 3 of 3 years, including 2025, 2026).
9. **Star lines:** NCERT not held yet.
11. **Twin lineup:** Board 2026 · 65/4/1 · Q32A (the model question) | Compartment 2025 · 65/S/2 · Q26B: int dx/((x + 2)(x^2 + 1)) | Board 2024 · 65/5/1 · Q28B: int (2x + 1)/((x + 1)^2 (x - 1)) dx

### 9. Substitute first (t = sin x, log x, x² …), then partial fractions

1. **Weight:** asked 7 times in 3 of 3 mined years (2024, 2025, 2026), in 11 of 57 papers, 26 marks in all; VI papers only: 1.
2. **The board's words:** "find" (7).
3. **Value points** (what the scheme marks, from the mining registry's skeletons):
    - Substitute, then integrate the resulting rational function by partial fractions: integrand rearranged, with an identity where needed, and the substitution with its differential (1/2 to 2); ...
4. **Twists** (each form, simplest first, one real example):
    - numerical (7): Board 2026 · 65/3/1 · Q28A
5. **Traps:** 2025 65/4/3 Q34B: the scheme prints sin x dx = dt for cos x = t (sic); the minus sign of the differential is carried on ....
6. **Not asked in:** asked in every mined year.
7. **Model question:** Board 2026 · 65/3/1 · Q28A [3]: (a) Find : int cos x/((2 + sin x)(4 + sin x)) dx (scheme lines in the Bank)
8. **2027 watch:** high (asked in 3 of 3 years, including 2025, 2026).
9. **Star lines:** NCERT not held yet.

### 10. Two quadratic factors: put t = x²

1. **Weight:** asked 4 times in 3 of 3 mined years (2024, 2025, 2026), in 8 of 57 papers, 14 marks in all; VI papers only: 1.
2. **The board's words:** "find" (4).
3. **Value points** (what the scheme marks, from the mining registry's skeletons):
    - Integrate a rational function in x squared using partial fractions: x squared put equal to t and the partial fractions set up (1/2 to 1); constants found (1); parts written back ...
4. **Twists** (each form, simplest first, one real example):
    - numerical (4): Board 2026 · 65/1/1 · Q27B
5. **Traps:** none recorded by the schemes for this idea yet.
6. **Not asked in:** asked in every mined year.
7. **Model question:** Board 2026 · 65/1/1 · Q27B [3]: Find : int x^2/((x^2 + 9)(x^2 + 16)) dx (scheme lines in the Bank)
8. **2027 watch:** high (asked in 3 of 3 years, including 2025, 2026).
9. **Star lines:** NCERT not held yet.


## §7.6 Integration by Parts

### 11. Integration by parts: choose u by ILATE

1. **Weight:** asked 13 times in 3 of 3 mined years (2024, 2025, 2026), in 18 of 57 papers, 40 marks in all.
2. **The board's words:** "find" (6), "evaluate" (5), "... is equal to" (2).
3. **Value points** (what the scheme marks, from the mining registry's skeletons):
    - Integrate by parts: integration by parts applied with the two parts chosen (1); the remaining integral rewritten, by splitting the fraction or a substitution, and integrated (1); result with the constant of integration, ...
    - Simplify an inverse trigonometric integrand by substitution, then integrate by parts: substitution or identity, with its differential, that simplifies the inverse trigonometric function (1 to 2); integral rewritten in the new variable (1 to 2); integration by parts (1 to 1 1/2); ...
4. **Twists** (each form, simplest first, one real example):
    - MCQ (2): Compartment 2026 · 65/7/1 · Q13 [1]: int [1/(log x) - 1/(log x)^2] dx is equal to :
    - numerical (11): Board 2026 · 65/1/1 · Q26 [3]: Evaluate : int_0^1 x tan^-1 x dx.
5. **Traps:** none recorded by the schemes for this idea yet.
6. **Not asked in:** asked in every mined year.
7. **Model question:** Board 2026 · 65/4/1 · Q32B [5]: (b) Evaluate : int_0^1 (x tan^-1 x)/(1 + x^2)^(3/2) dx
    - Let x = tan t => dx = sec^2 t dt **[1]**
    - I (Let) = int_0^1 (x tan^-1 x)/(1 + x^2)^(3/2) dx = int_0^(pi/4) (t tan t)/(sec^3 t) sec^2 t dt = int_0^(pi/4) t sin t dt **[2]**
    - I = (-t cos t + sin t)_0^(pi/4) **[1]**
    - I = -pi/(4 sqrt(2)) + 1/sqrt(2) or (-pi + 4)/(4 sqrt(2)) **[1]**
8. **2027 watch:** high (asked in 3 of 3 years, including 2025, 2026).
9. **Star lines:** NCERT not held yet.
11. **Twin lineup:** Board 2026 · 65/4/1 · Q32B (the model question) | Board 2026 · 65/1/1 · Q26: int_0^1 x tan^-1 x dx | Board 2026 · 65/1/2 · Q30: int_0^1 x sin^-1 x dx

### 12. The form ∫ e^x [f(x) + f′(x)] dx

1. **Weight:** asked 9 times in 3 of 3 mined years (2024, 2025, 2026), in 17 of 57 papers, 19 marks in all; VI papers only: 3.
2. **The board's words:** "... is equal to" (4), "evaluate" (2).
3. **Value points** (what the scheme marks, from the mining registry's skeletons):
    - Integrate exponential times a function plus its derivative: integrand rewritten as the exponential times a function plus its derivative, with an identity where needed ...
4. **Twists** (each form, simplest first, one real example):
    - MCQ (5): Compartment 2026 · 65/7/3 · Q13
    - numerical (4): all reserved for mocks
5. **Traps:** none recorded by the schemes for this idea yet.
6. **Not asked in:** asked in every mined year.
7. **Model question:** Compartment 2026 · 65/7/3 · Q13 [1]: int e^x ((2 + sin 2x)/(1 + cos 2x)) dx is equal to : (scheme lines in the Bank)
8. **2027 watch:** high (asked in 3 of 3 years, including 2025, 2026).
9. **Star lines:** NCERT not held yet.
11. **Twin lineup:** Compartment 2026 · 65/7/3 · Q13 (the model question) | Compartment 2024 · 65/S/1 · Q12: int ((x - 3)/(x - 1)^3) e^x dx

### 13. Split and integrate (x ± sin x)/(1 ± cos x)

1. **Weight:** asked 2 times in 2 of 3 mined years (2025, 2026), in 4 of 57 papers, 6 marks in all.
2. **The board's words:** "find" (2).
3. **Value points** (what the scheme marks, from the mining registry's skeletons):
    - Split using half-angle identities and integrate by parts so terms cancel: integrand rewritten with half-angle identities and split into two integrals (1/2 to 1); one part integrated ...
4. **Twists** (each form, simplest first, one real example):
    - numerical (2): Board 2026 · 65/5/1 · Q27A
5. **Traps:** none recorded by the schemes for this idea yet.
6. **Not asked in:** 2024.
7. **Model question:** Board 2026 · 65/5/1 · Q27A [3]: (a) Find : int (x - sin x)/(1 - cos x) dx (scheme lines in the Bank)
8. **2027 watch:** medium (asked in 2 of 3 years, 2 questions).
9. **Star lines:** NCERT not held yet.


## §7.7 Definite Integral; Evaluation by Substitution (7.9); Properties of Definite Integrals (7.10)

### 14. The property ∫ from 0 to a of f(x) = ∫ from 0 to a of f(a − x)

1. **Weight:** asked 17 times in 3 of 3 mined years (2024, 2025, 2026), in 24 of 57 papers, 56 marks in all; VI papers only: 1.
2. **The board's words:** "evaluate" (14), "... is equal to" (1), "if ..., then the value of ... is" (1), "show that" (1).
3. **Value points** (what the scheme marks, from the mining registry's skeletons):
    - Evaluate a definite integral using the sum of limits minus variable property: property that the integral of f(x) from a to b equals that of f(a + b - x) applied (1 to 2); the two forms added (1/2 to 1); the simpler integral evaluated, by a substitution or identity where needed ...
    - Use a property of definite integrals to evaluate or rewrite one (MCQ): correct option from the key (1); no working is marked
4. **Twists** (each form, simplest first, one real example):
    - MCQ (2): Board 2024 · 65/5/3 · Q11 [1]: If int_-2^3 x^2 dx = k int_0^2 x^2 dx + int_2^3 x^2 dx, then the ...
    - numerical (14): Board 2026 · 65/2/1 · Q27A [3]: Evaluate : int_(pi/12)^(5*pi/12) dx/(1 + sqrt(cot x))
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
8. **2027 watch:** high (asked in 3 of 3 years, including 2025, 2026).
9. **Star lines:** NCERT not held yet.
11. **Twin lineup:** Compartment 2026 · 65/7/2 · Q32 (the model question) | Board 2026 · 65/2/1 · Q27A: int_(pi/12)^(5*pi/12) dx/(1 + sqrt(cot x)) | Board 2026 · 65/3/1 · Q27: int_0^pi (sin^2026 x)/(sin^2026 x + cos^2026 x) dx

### 15. Definite integrals with |x − a|: split the interval at each corner

1. **Weight:** asked 12 times in 3 of 3 mined years (2024, 2025, 2026), in 24 of 57 papers, 27 marks in all; VI papers only: 4.
2. **The board's words:** "evaluate" (7), "the value of ... is" (3).
3. **Value points** (what the scheme marks, from the mining registry's skeletons):
    - Evaluate a definite integral of a modulus function by splitting the interval: interval split at the zeros of the expressions inside the moduli, with the signs removed (1 to 1 1/2); each ...
4. **Twists** (each form, simplest first, one real example):
    - MCQ (5): Board 2026 · 65/1/1 · Q9
    - numerical (7): Compartment 2024 · 65/S/1 · Q24B
5. **Traps:** none recorded by the schemes for this idea yet.
6. **Not asked in:** asked in every mined year.
7. **Model question:** Board 2026 · 65/2/1 · Q27B [3]: Evaluate : int_(-pi/6)^(pi/2) (sin |x| + cos |x|) dx (scheme lines in the Bank)
8. **2027 watch:** high (asked in 3 of 3 years, including 2025, 2026).
9. **Star lines:** NCERT not held yet.
11. **Twin lineup:** Board 2026 · 65/2/1 · Q27B (the model question) | Board 2026 · 65/1/1 · Q9: int_(-1)^1 x^3/(x^2 + 2|x| + 1) dx

### 16. Odd and even functions over a symmetric interval (−a to a)

1. **Weight:** asked 10 times in 3 of 3 mined years (2024, 2025, 2026), in 15 of 57 papers, 27 marks in all; sample papers: 2.
2. **The board's words:** "evaluate" (6), "if ..., then ... equals" (1).
3. **Value points** (what the scheme marks, from the mining registry's skeletons):
    - Evaluate a definite integral using even, odd or symmetry properties: integrand rationalised (1/2); integral split into two parts (1); first part even, so int_(-a)^a f(x) dx = 2 ...
4. **Twists** (each form, simplest first, one real example):
    - MCQ (4): Compartment 2024 · 65/S/1 · Q11
    - assertion-reason (1): SQP 2026-27 · Q19
    - numerical (6): SQP 2026-27 · Q33
    - proof (1): Board 2026 · 65/1/1 · Q28
5. **Traps:** none recorded by the schemes for this idea yet.
6. **Not asked in:** asked in every mined year.
7. **Model question:** Compartment 2026 · 65/7/3 · Q32 [5]: Evaluate : I = int_(-pi)^pi (2x (1 + sin x))/(1 + cos^2 x) dx (scheme lines in the Bank)
8. **2027 watch:** high (asked in 3 of 3 years, including 2025, 2026).
9. **Star lines:** NCERT not held yet.
11. **Twin lineup:** Compartment 2026 · 65/7/3 · Q32 (the model question) | Board 2026 · 65/1/1 · Q28: I_1 = int_(-pi/4)^(pi/4) dx/(1 + cos 2x); I_2 = ...

### 17. Evaluate a definite integral, then use its properties

1. **Weight:** asked 3 times in 1 of 3 mined years (2024), in 4 of 57 papers, 3 marks in all; VI papers only: 1.
2. **The board's words:** "... is equal to" (2), "... = 0, if" (1).
3. **Value points** (what the scheme marks, from the mining registry's skeletons):
    - Use a property of definite integrals to evaluate or rewrite one (MCQ): correct option from the key (1); no working is marked
4. **Twists** (each form, simplest first, one real example):
    - MCQ (3): Compartment 2024 · 65/S/3 · Q11
5. **Traps:** none recorded by the schemes for this idea yet.
6. **Not asked in:** 2025, 2026.
7. **Model question:** Compartment 2024 · 65/S/3 · Q11 [1]: int_(pi/6)^(pi/3) log (tan x) dx is equal to : (scheme lines in the Bank)
8. **2027 watch:** low (asked 3 times, only in 2024).
9. **Star lines:** NCERT not held yet.

### 18. The property ∫ from 0 to 2a of f(x) dx

1. **Weight:** asked 1 time in 1 of 3 mined years (2025), in 1 of 57 papers, 1 mark in all.
2. **The board's words:** "if ..., then ... is" (1).
3. **Value points** (what the scheme marks, from the mining registry's skeletons):
    - Use a property of definite integrals to evaluate or rewrite one (MCQ): correct option from the key (1); no working is marked
4. **Twists** (each form, simplest first, one real example):
    - MCQ (1): all reserved for mocks
5. **Traps:** none recorded by the schemes for this idea yet.
6. **Not asked in:** 2024, 2026.
7. **Model question:** none usable yet (every board question on it is reserved, figure-bound or has no scheme).
8. **2027 watch:** low (asked 1 time, only in 2025).
9. **Star lines:** NCERT not held yet.


## §7.8 Fundamental Theorem of Calculus

### 19. Evaluate with the fundamental theorem, often to find k or a

1. **Weight:** asked 19 times in 3 of 3 mined years (2024, 2025, 2026), in 23 of 57 papers, 21 marks in all.
2. **The board's words:** "the value of ... is" (6), "if ..., then the value of k is" (4), "if ..., then the value of ... is" (3), "... is equal to" (2).
3. **Value points** (what the scheme marks, from the mining registry's skeletons):
    - Evaluate a definite integral or find an unknown in it (MCQ): correct option from the key (1); no working is marked
    - Find unknown limits from given values of definite integrals: first integral evaluated and equated to its value (1); second integral evaluated and equated to its value (1); limits found (1)
4. **Twists** (each form, simplest first, one real example):
    - MCQ (18): Compartment 2026 · 65/7/1 · Q16 [1]: If int_0^4 1/(x + sqrt(x)) dx = k log 3, then the value of k is :
    - numerical (1): all reserved for mocks
5. **Traps:** none recorded by the schemes for this idea yet.
6. **Not asked in:** asked in every mined year.
7. **Model question:** Compartment 2026 · 65/7/1 · Q16 [1]: If int_0^4 1/(x + sqrt(x)) dx = k log 3, then the value of k is : — A) 4 | B) -2 | C) -4 | D) 2
    - (D) **[1]**
8. **2027 watch:** high (asked in 3 of 3 years, including 2025, 2026).
9. **Star lines:** NCERT not held yet.
11. **Twin lineup:** Compartment 2026 · 65/7/1 · Q16 (the model question) | Board 2026 · 65/2/1 · Q9: int_0^(2a) 1/(1 + 4x^2) dx = pi/6 | Board 2026 · 65/4/1 · Q10: int_0^1 dx/(e^x + e^-x) = tan^-1 e + k


## Practice sets by section
*Board twins per question type, unreserved, simplest first; NCERT exercises come when the NCERT PDF is in a repository.*

- **§7.2** MCQ: Compartment 2025 · 65/S/1 · Q11; numerical: Board 2026 · 65/2/1 · Q28.
- **§7.3** MCQ: Board 2026 · 65/1/1 · Q8; numerical: Board 2024 · 65/5/1 · Q24A.
- **§7.4** MCQ: Board 2026 · 65/4/1 · Q9; numerical: Board 2024 · 65/5/1 · Q24B.
- **§7.5** numerical: Compartment 2024 · 65/S/1 · Q24A.
- **§7.6** MCQ: Compartment 2026 · 65/7/1 · Q13; numerical: Board 2026 · 65/1/1 · Q26.
- **§7.7** MCQ: Board 2026 · 65/1/1 · Q9; numerical: Compartment 2024 · 65/S/1 · Q24B; proof: Board 2026 · 65/1/1 · Q28.
- **§7.8** MCQ: Compartment 2026 · 65/7/1 · Q16.

## The lock list (ranked by how often the board asked it)

- The property ∫ from 0 to a of f(x) = ∫ from 0 to a of f(a − x) · proof · 1×
- Odd and even functions over a symmetric interval (−a to a) · proof · 1×

## MCQ and assertion-reason patterns

- MCQs asked: 71; assertion-reason: 0 with keys none recorded.

## Derivations and their syllabus limits

- Fundamental theorem of calculus: 0 derivation questions; syllabus: without proof.

## Question types and their marks

| Type | Asked | By marks |
|---|---|---|
| numerical | 103 | 1 m × 1, 2 m × 16, 3 m × 57, 5 m × 29 |
| MCQ | 71 | 1 m × 71 |
| proof | 2 | 3 m × 2 |
