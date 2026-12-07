# Maths · Chapter 7 · Integrals · Chapter Pack

*For Professor Maths. Built by the Mining Instructor on Mon 7 Dec 2026 from the mined vault (batch 01). Every number below is computed from the vault by code. Question text and scheme lines are copied word for word; anything the instructor wrote itself is marked. Taught in NCERT order: when you reach §7.x, Pack §7.x is here.*

## Header
- **Based on 1 mined board year (2026), 18 board papers (main and compartment, every set).** This chapter appears in 1 of them (2026), in 18 papers; plus the sample papers SQP 2026-27.
- **Weight (regular main papers, average marks of this chapter per paper; the side of an internal choice you may skip is shown apart as "in OR options"):** 2026: 9 marks a paper + 4 in OR options (15 papers).
- **Most-asked question types (board askings, OR options included):** evaluate or solve 26 · MCQ 22 · proof 1.
- **Most-asked ideas:** Integration by substitution, and by trigonometric identities (11) · The special integrals: 1/(x²±a²), 1/√(x²±a²), and quadratics reduced to them (9) · Integration by parts, and ∫eˣ[f(x)+f′(x)]dx (9) · Evaluating definite integrals: the fundamental theorem, and substitution with new limits (6) · The property ∫₀ᵃ f(x)dx = ∫₀ᵃ f(a−x)dx (and its use with sin and cos, and log) (5) · Integration by partial fractions (3).
- **Not asked in the mined board years (2026):** Integration as the inverse of differentiation; the standard integrals.
- **Mock reserve:** none yet for Maths. Only one board year is mined, so this Pack quotes the 2026 papers (MI-00 D11); every quoted question is logged and kept out of the future reserve, which will take the newest papers no Pack has quoted.
- **How questions were placed under ideas:** this subject's pattern phase has not run yet, so the instructor placed each question by its syllabus topic and the words of its question and scheme. If a question sits under the wrong idea, say so in an ORDER `need:` line and the next build fixes it.
- **Star lines and NCERT exercises:** the NCERT PDF is not yet in a repository, so NCERT page anchors are not mapped (MI-00 D12). Section numbers follow the rationalised NCERT printing; your own NCERT copy wins if a number differs.
- **VI paper** = CBSE's paper for visually-impaired candidates: its own questions are real board questions but no regular candidate sat them, so they are counted apart ("+n only in the VI paper").
- **2027 watch:** not estimated yet: with one mined year there is nothing to backtest. Where an idea is in the 2026-27 sample paper, its line says so: that is the paper the board tends to follow. Probabilities, not promises: no idea is ever skipped.

## §7.2 Integration as an Inverse Process of Differentiation

### Idea 1 · Integration as the inverse of differentiation; the standard integrals
- **Weight:** not asked in the regular board papers of the mined years (2026) · 1 only in the VI paper · **2027 watch: not estimated yet** (one mined year).
- **The board's words:** as an MCQ or assertion–reason stem ×1.
- **Twists:** MCQ ×1 (e.g. Board 2026 · 65/B · Q8 (VI paper)).
- **Traps (from the schemes):** no mark cut recorded in the mined schemes.
- **Model question** (Board 2026 · 65/B · Q8 (VI paper) · 1 mark), then its value points as the scheme awards them:
  > int (cos 2x)/(sin^2 x cos^2 x) dx is equal to :
  > Options: A) cot x + tan x + C | B) -cot x + sec x + C | C) -cot x + tan x + C | D) -(tan x + cot x) + C
  - (D) — **1**

## §7.3 Methods of Integration

### Idea 2 · Integration by substitution, and by trigonometric identities
- **Weight:** asked 11× in 1 of 1 years (2026) · 12 papers with the sets · 15 marks · +2 only in the VI paper · sample papers 2 · **2027 watch: not estimated yet** (one mined year; it is in the 2026-27 sample paper, the paper the board tends to follow).
- **The board's words:** "find" ×2 · as an MCQ or assertion–reason stem ×11.
- **Twists:** MCQ ×11 (e.g. SQP 2026-27 · Q12) · evaluate or solve ×4 (e.g. SQP 2026-27 · Q21).
- **Traps (from the schemes):** no mark cut recorded in the mined schemes.
- **Model question** (SQP 2026-27 · Q21 · 2 marks), then its value points as the scheme awards them:
  > Evaluate int 1/(x sqrt(x^6 - 1)) dx
  - Let x^6 - 1 = t^2 => 6x^5 dx = 2t dt (after I = int 1/(x sqrt(x^6 - 1)) dx = (1/6) int (6x^5)/(x^6 sqrt(x^6 - 1)) dx) — **0.5**
  - I = (1/3) int 1/(t^2 + 1) dt = (1/3) tan^-1(sqrt(x^6 - 1)) + C (printed 1+½ in one cell; this row the integral in t) — **1**
  - I = (1/3) int 1/(t^2 + 1) dt = (1/3) tan^-1(sqrt(x^6 - 1)) + C (printed 1+½ in one cell; this row the result) — **0.5**
- **Twin lineup (same pattern, compare in the Bank):** Board 2026 · 65/2/1 · Q28 (3) ‖ Board 2026 · 65/3/1 · Q26 (3) ‖ Board 2026 · 65/1/1 · Q8 (1).

## §7.4 Integrals of some Particular Functions

### Idea 3 · The special integrals: 1/(x²±a²), 1/√(x²±a²), and quadratics reduced to them
- **Weight:** asked 9× in 1 of 1 years (2026) · 16 papers with the sets · 19 marks · +3 only in the VI paper · sample papers 1 · **2027 watch: not estimated yet** (one mined year; it is in the 2026-27 sample paper, the paper the board tends to follow).
- **The board's words:** "find" ×7 · as an MCQ or assertion–reason stem ×2.
- **Twists:** evaluate or solve ×10 (e.g. SQP 2026-27 · Q21 OR) · MCQ ×2 (e.g. Board 2026 · 65/4/1 · Q9) · case-based ×1.
- **Traps (from the schemes):** no mark cut recorded in the mined schemes.
- **Case-passage source:** Board 2026 · 65/2/1 · Q37(ii): "A racing track 3 m wide is built round an elliptical ground 9x^2 + 16y^2 = 144, …" (NCERT paragraph not yet mapped).
- **Model question** (SQP 2026-27 · Q21 OR · 2 marks), then its value points as the scheme awards them:
  > Evaluate int (cos x - sin x)/sqrt(sin(2x)) dx
  - I = int (cos x - sin x)/sqrt(sin(2x)) dx = int (cos x - sin x)/sqrt(1 + sin(2x) - 1) dx = int (cos x - sin x)/sqrt((sin x + cos x)^2 - 1) dx — **0.5**
  - Let sin x + cos x = t => (cos x - sin x) dx = dt — **0.5**
  - I = int 1/sqrt(t^2 - 1) dt = log|t + sqrt(t^2 - 1)| + C — **0.5**
  - = log|sin x + cos x + sqrt((sin x + cos x)^2 - 1)| + C = log|sin x + cos x + sqrt(sin(2x))| + C — **0.5**
- **Twin lineup (same pattern, compare in the Bank):** Compartment 2026 · 65/7/1 · Q32 (5) ‖ Board 2026 · 65/1/1 · Q27 (3) ‖ Board 2026 · 65/2/1 · Q26 (3).

## §7.5 Integration by Partial Fractions

### Idea 4 · Integration by partial fractions
- **Weight:** asked 3× in 1 of 1 years (2026) · 9 papers with the sets · 8 marks · +2 only in the VI paper · **2027 watch: not estimated yet** (one mined year).
- **The board's words:** "find" ×5.
- **Twists:** evaluate or solve ×5 (e.g. Board 2026 · 65/1/1 · Q27 OR).
- **Traps (from the schemes):** no mark cut recorded in the mined schemes.
- **Model question** (Board 2026 · 65/4/1 · Q32 · 5 marks), then its value points as the scheme awards them:
  > (a) Find : int x/((x - 1)(x^2 + 4)) dx
  - Let x/((x - 1)(x^2 + 4)) = A/(x - 1) + (Bx + C)/(x^2 + 4) — **1**
  - on solving we get, A = 1/5, B = -1/5, C = 4/5 — **1.5**
  - so, int x/((x - 1)(x^2 + 4)) dx = (1/5) int dx/(x - 1) - (1/10) int 2x dx/(x^2 + 4) + (4/5) int dx/(x^2 + 4); int x/((x - 1)(x^2 + 4)) dx = (1/5) log|x - 1| - (1/10) log(x^2 + 4) +… — **2.5**
- **Twin lineup (same pattern, compare in the Bank):** Board 2026 · 65/4/1 · Q32 (5) ‖ Board 2026 · 65/1/1 · Q27 OR (3) ‖ Board 2026 · 65/3/1 · Q28 (3).

## §7.6 Integration by Parts

### Idea 5 · Integration by parts, and ∫eˣ[f(x)+f′(x)]dx
- **Weight:** asked 9× in 1 of 1 years (2026) · 15 papers with the sets · 15 marks · +1 only in the VI paper · **2027 watch: not estimated yet** (one mined year).
- **The board's words:** "evaluate" ×4 · as an MCQ or assertion–reason stem ×3.
- **Twists:** evaluate or solve ×7 (e.g. Board 2026 · 65/1/1 · Q26) · MCQ ×3 (e.g. Compartment 2026 · 65/7/1 · Q13).
- **Traps (from the schemes):** no mark cut recorded in the mined schemes.
- **Model question** (Board 2026 · 65/4/1 · Q32 OR · 5 marks), then its value points as the scheme awards them:
  > (b) Evaluate : int_0^1 (x tan^-1 x)/(1 + x^2)^(3/2) dx
  - Let x = tan t => dx = sec^2 t dt — **1**
  - I (Let) = int_0^1 (x tan^-1 x)/(1 + x^2)^(3/2) dx = int_0^(pi/4) (t tan t)/(sec^3 t) sec^2 t dt = int_0^(pi/4) t sin t dt — **2**
  - I = (-t cos t + sin t)_0^(pi/4) — **1**
  - I = -pi/(4 sqrt(2)) + 1/sqrt(2) or (-pi + 4)/(4 sqrt(2)) — **1**
- **Twin lineup (same pattern, compare in the Bank):** Board 2026 · 65/4/1 · Q32 OR (5) ‖ Board 2026 · 65/1/1 · Q26 (3) ‖ Board 2026 · 65/3/1 · Q26 OR (3).

## §7.8–7.9 Fundamental Theorem of Calculus · Evaluation of Definite Integrals by Substitution

### Idea 6 · Evaluating definite integrals: the fundamental theorem, and substitution with new limits
- **Weight:** asked 6× in 1 of 1 years (2026) · 10 papers with the sets · 6 marks · **2027 watch: not estimated yet** (one mined year).
- **The board's words:** as an MCQ or assertion–reason stem ×6.
- **Twists:** MCQ ×6 (e.g. Board 2026 · 65/2/1 · Q9).
- **Traps (from the schemes):** no mark cut recorded in the mined schemes.
- **Model question** (Board 2026 · 65/2/1 · Q9 · 1 mark), then its value points as the scheme awards them:
  > If int_0^(2a) 1/(1 + 4x^2) dx = pi/6, then the value of a is
  > Options: A) sqrt(3)/4 | B) sqrt(3)/2 | C) sqrt(3) | D) 2*sqrt(3)
  - (A) — **1**
- **Twin lineup (same pattern, compare in the Bank):** Board 2026 · 65/2/1 · Q9 (1) ‖ Board 2026 · 65/4/1 · Q10 (1) ‖ Board 2026 · 65/5/1 · Q11 (1).

## §7.10 Some Properties of Definite Integrals

### Idea 7 · Odd and even functions on [−a, a]
- **Weight:** asked 2× in 1 of 1 years (2026) · 4 papers with the sets · 6 marks · **2027 watch: not estimated yet** (one mined year).
- **The board's words:** "then show that" ×1.
- **Twists:** proof ×1 (e.g. Board 2026 · 65/1/1 · Q28) · evaluate or solve ×1 (e.g. Board 2026 · 65/3/2 · Q31).
- **Traps (from the schemes):** no mark cut recorded in the mined schemes.
- **Model question** (Board 2026 · 65/1/1 · Q28 · 3 marks), then its value points as the scheme awards them:
  > If I_1 = int_(-pi/4)^(pi/4) dx/(1 + cos 2x) and I_2 = int_(-1/2)^(1/2) |x| dx, then show that I_1 - 4I_2 = 0.
  - I_1 = 2 int_0^(pi/4) dx/(1 + cos 2x), (1/(1 + cos 2x) is an even function) = 2 int_0^(pi/4) dx/(2cos^2 x) = int_0^(pi/4) sec^2 x dx = [tan x]_0^(pi/4) = 1 — **1.5** *(an alternative is accepted: see the Bank)*
  - I_2 = 2 int_0^(1/2) |x| dx, (|x| is an even function) — **0.5**
  - = 2 int_0^(1/2) x dx = [x^2]_0^(1/2) = 1/4 — **0.5**
  - I_1 - 4I_2 = 0 — **0.5**
- **Twin lineup (same pattern, compare in the Bank):** Board 2026 · 65/1/1 · Q28 (3) ‖ Board 2026 · 65/3/2 · Q31 (3).

### Idea 8 · The property ∫₀ᵃ f(x)dx = ∫₀ᵃ f(a−x)dx (and its use with sin and cos, and log)
- **Weight:** asked 5× in 1 of 1 years (2026) · 7 papers with the sets · 15 marks · +1 only in the VI paper · sample papers 1 · **2027 watch: not estimated yet** (one mined year; it is in the 2026-27 sample paper, the paper the board tends to follow).
- **The board's words:** "evaluate" ×5 · as an MCQ or assertion–reason stem ×2.
- **Twists:** evaluate or solve ×5 (e.g. Board 2026 · 65/3/3 · Q28) · MCQ ×2 (e.g. Board 2026 · 65/1/1 · Q9).
- **Traps (from the schemes):** no mark cut recorded in the mined schemes.
- **Model question** (SQP 2026-27 · Q33 · 5 marks), then its value points as the scheme awards them:
  > Evaluate int_(-a)^a sqrt((a - x)/(a + x)) dx
  - I = int_(-a)^a sqrt((a - x)/(a + x) x (a - x)/(a - x)) dx — **0.5** *(an alternative is accepted: see the Bank)*
  - = int_(-a)^a (a - x)/sqrt(a^2 - x^2) dx = int_(-a)^a a/sqrt(a^2 - x^2) dx - int_(-a)^a x/sqrt(a^2 - x^2) dx = I_1 - I_2 — **1**
  - I_1 = a int_(-a)^a 1/sqrt(a^2 - x^2) dx = 2a int_0^a 1/sqrt(a^2 - x^2) dx using int_(-a)^a f(x) dx = 2 int_0^a f(x) dx if f(-x) = f(x) — **1**
  - I_1 = 2a [sin^-1(x/a)]_0^a = 2a(pi/2) = pi*a — **1**
  - and I_2 = int_(-a)^a x/sqrt(a^2 - x^2) dx = 0 using int_(-a)^a f(x) dx = 0 if f(-x) = -f(x) — **1**
  - I = I_1 - I_2 = pi*a — **0.5**
- **Twin lineup (same pattern, compare in the Bank):** Compartment 2026 · 65/7/2 · Q32 (5) ‖ Compartment 2026 · 65/7/3 · Q32 (5) ‖ Board 2026 · 65/3/3 · Q28 (3).

### Idea 9 · Modulus and piecewise functions: splitting the interval
- **Weight:** asked 3× in 1 of 1 years (2026) · 6 papers with the sets · 4 marks · +1 only in the VI paper · sample papers 1 · **2027 watch: not estimated yet** (one mined year; it is in the 2026-27 sample paper, the paper the board tends to follow).
- **The board's words:** "evaluate" ×3 · as an MCQ or assertion–reason stem ×2.
- **Twists:** evaluate or solve ×3 (e.g. Board 2026 · 65/2/1 · Q27) · assertion–reason ×1 (e.g. SQP 2026-27 · Q19) · MCQ ×1.
- **Traps (from the schemes):** no mark cut recorded in the mined schemes.
- **Model question** (SQP 2026-27 · Q19 · 1 mark), then its value points as the scheme awards them:
  > Assertion: The value of the integral int_(-1)^1 |x - 2| dx is 4. Reason: If f(-x) = f(x) then int_(-a)^a f(x)dx = 2 int_0^a f(x)dx
  - (B) — **1**
- **Twin lineup (same pattern, compare in the Bank):** Board 2026 · 65/2/1 · Q27 (3) ‖ Board 2026 · 65/2/1 · Q27 OR (3) ‖ Board 2026 · 65/3/1 · Q11 (1).

### Idea 10 · Other properties of definite integrals
- **Weight:** asked 1× in 1 of 1 years (2026) · 1 paper with the sets · 3 marks · **2027 watch: not estimated yet** (one mined year).
- **The board's words:** "evaluate" ×1.
- **Twists:** evaluate or solve ×1 (e.g. Board 2026 · 65/3/1 · Q27).
- **Traps (from the schemes):** no mark cut recorded in the mined schemes.
- **Model question** (Board 2026 · 65/3/1 · Q27 · 3 marks), then its value points as the scheme awards them:
  > Evaluate : int_0^pi (sin^2026 x)/(sin^2026 x + cos^2026 x) dx
  - Let I = int_0^pi sin^2026 x/(sin^2026 x + cos^2026 x) dx = 2 int_0^(pi/2) sin^2026 x/(sin^2026 x + cos^2026 x) dx — **1**
  - Getting I = 2 int_0^(pi/2) cos^2026 x/(sin^2026 x + cos^2026 x) dx — **1**
  - On adding, we get 2I = 2 int_0^(pi/2) 1 dx => I = pi/2 — **1**

## The whole chapter
**Ideas ranked by regular-paper askings (2026):** Integration by substitution, and by trigonometric identities (11) · The special integrals: 1/(x²±a²), 1/√(x²±a²), and quadratics reduced to them (9) · Integration by parts, and ∫eˣ[f(x)+f′(x)]dx (9) · Evaluating definite integrals: the fundamental theorem, and substitution with new limits (6) · The property ∫₀ᵃ f(x)dx = ∫₀ᵃ f(a−x)dx (and its use with sin and cos, and log) (5) · Integration by partial fractions (3) · Modulus and piecewise functions: splitting the interval (3) · Odd and even functions on [−a, a] (2) · Other properties of definite integrals (1).

**MCQ and assertion–reason:** 22 board askings; the trap patterns (the wrong options the board favours) are written in the pattern phase, not yet run for Maths. Every one is in the Bank with its key.

**Syllabus limits for 2026-27:** Fundamental theorem of calculus: without proof.

**Question types, by the marks of the question they sat in (regular board askings; a part of a 5-mark question counts under 5):** MCQ in a 1-mark question ×22 · evaluate or solve in a 3-mark question ×20 · evaluate or solve in a 5-mark question ×5 · proof in a 3-mark question ×1 · evaluate or solve in a 4-mark question ×1.
