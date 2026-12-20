# Test · Maths · Ch 6 Application of Derivatives · 35 marks · 70 minutes (her order, Sun 20 Dec 2026)
# Her words: "build chapter 6 maths test. The difficulty should be medium, and the test should be like 70 minutes
# long, so 35 marks, which should have 1 mark questions and 2 mark and 3 mark and 1 or 2 5 mark, as you like."
# A custom test (MI-03 §7), built by instructor/tools/build_chapter_test.py. Board questions only.
# Pool, computed 20 Dec 2026 from MAT-VAULT-B05: Ch 6 questions of every regular board paper and sample paper, less
# the mock reserve (2024 and 2025 main papers), less copies, less served items; Maths Ch 6 has no Pack, so nothing in
# the pool has been printed for her Professor. Taken from the 2026 main and compartment papers and the 2026-27 sample
# paper (the source files used: MATHS-2026). Ch 6's only unreserved 5-mark questions are three sister versions of one
# question (65/2/1 Q33, 65/2/2 Q35, 65/2/3 Q32), so one 5-mark question is set, not two.
SUB = 'MAT'
CHAPTER = 6
CHAPTER_NAME = 'Application of Derivatives'
DATE = '2026-12-20'
NAME = '2026-12-20 Test Maths 35m'
TITLE = 'Test · Maths · Ch 6 Application of Derivatives'
KIND = 'test'
DAY_LINE = 'Built Sun 20 Dec 2026 · sit it in one sitting of 70 minutes'
TOTAL = 35
MINUTES = 70
SLIPS_LABEL = 'Slips to watch for, here (no red items of hers are on record for Ch 6).'
MIN_PER_MARK = 2.0        # her 70 minutes for 35 marks; the board's pace is about 2.25 minutes a mark (79 minutes)

SECTION_KIND = {'A': ' (multiple-choice questions)',
                'B': ' (Question 13 has an internal choice)',
                'D': ' (with an internal choice: answer (a) or (b))'}
EXTRA_INSTRUCTIONS = [
    'There is no internal choice except in Questions 13 and 18.',
    'Show every step: the derivative, the critical points, the sign of the derivative or the second-derivative test, and the conclusion in words.',
    'Use of calculators is not allowed.',
]
BLOCKS_BEFORE = {}

POOL = 'Ch 6 has no Pack; not served'

QUESTIONS = [
    # ---------------- Section A (1 mark each)
    {'n': 1, 'sec': 'A', 'paper': '2026-6542', 'q': 6, 'why': 'rate of change: velocity zero; ' + POOL,
     'key': {'answer': '(B) 6 seconds.',
             'model': r'''(B). $v = \dfrac{dS}{dt} = 72 + 6t - 3t^2$. At rest, $v = 0$: $t^2 - 2t - 24 = 0$, $(t - 6)(t + 4) = 0$, so $t = 6$ s ($t = -4$ is rejected).''',
             'loss': 'Option (A): a sign slip in the quadratic gives $t = 4$.',
             'slips': 'factorising: $t^2 - 2t - 24 = (t - 6)(t + 4)$; reject the negative time.'}},
    {'n': 2, 'sec': 'A', 'paper': '2026C-6571', 'q': 11, 'why': 'rate of change of f against rate of x; ' + POOL,
     'key': {'answer': r'(C) $3, \tfrac{1}{3}$.',
             'model': r'''(C). $\dfrac{df}{dt} = (3x^2 - 10x + 6)\dfrac{dx}{dt} = 3\dfrac{dx}{dt}$, so $3x^2 - 10x + 6 = 3$, $3x^2 - 10x + 3 = 0$, $(3x - 1)(x - 3) = 0$: $x = 3$ or $\tfrac{1}{3}$.''',
             'loss': 'Option (B) or (D): a sign slip in the roots.',
             'slips': 'subtract 3 before solving: the equation is $3x^2 - 10x + 3 = 0$.'}},
    {'n': 3, 'sec': 'A', 'paper': '2026-6543', 'q': 6, 'why': 'related rates: cylinder with fixed radius; ' + POOL,
     'key': {'answer': '(B) 1 m/h.',
             'model': r'''(B). $V = \pi r^2h$ with $r = 10$ m fixed: $\dfrac{dV}{dt} = 100\pi\dfrac{dh}{dt}$. So $314 = 100\pi\dfrac{dh}{dt}$, $\dfrac{dh}{dt} = \dfrac{314}{100\times3.14} = 1$ m/h.''',
             'loss': 'Option (C) $\\pi$ m/h: $\\pi$ left uncancelled.',
             'slips': '$314 = 100\\times3.14$: see it before dividing.'}},
    {'n': 4, 'sec': 'A', 'paper': '2026-6511', 'q': 7, 'why': 'absolute minimum on a closed interval; ' + POOL,
     'key': {'answer': '(A) −16.',
             'model': r'''(A). $f'(x) = 3x^2 - 12 = 0$ gives $x = 2$ in $[0, 3]$. $f(0) = 0$, $f(2) = 8 - 24 = -16$, $f(3) = 27 - 36 = -9$. Least value $-16$.''',
             'loss': 'Option (B) −9: only the end points checked.',
             'slips': 'compare the critical point and both end points.'}},
    {'n': 5, 'sec': 'A', 'paper': '2026-6551', 'q': 9, 'why': 'absolute minimum, critical point at an end point; ' + POOL,
     'key': {'answer': '(C) 5.',
             'model': r'''(C). $f'(x) = 2(x - 2) = 0$ at $x = 2$, the right end of $[-3, 2]$. $f(-3) = 25 + 5 = 30$, $f(2) = 0 + 5 = 5$. Absolute minimum $5$.''',
             'loss': 'Option (D) 30, the maximum.',
             'slips': 'reading "minimum" and the interval.'}},
    {'n': 6, 'sec': 'A', 'paper': '2026-6512', 'q': 18, 'why': 'absolute maximum, at an end point; ' + POOL,
     'key': {'answer': '(A) 26.',
             'model': r'''(A). $f'(x) = 2x = 0$ at $x = 0$. $f(-5) = 26$, $f(0) = 1$, $f(2) = 5$. Absolute maximum $26$, at $x = -5$.''',
             'loss': 'Option (C) 5: only the right end checked.',
             'slips': '$(-5)^2 = 25$, so $f(-5) = 26$.'}},
    {'n': 7, 'sec': 'A', 'paper': '2026-6521', 'q': 8, 'why': 'local maximum and minimum values; ' + POOL,
     'key': {'answer': '(C) local maximum value is −2.',
             'model': r'''(C). $f'(x) = 1 - \dfrac{1}{x^2} = 0$ at $x = \pm1$; $f''(x) = \dfrac{2}{x^3}$. At $x = -1$, $f'' < 0$: local maximum, value $f(-1) = -2$. At $x = 1$, $f'' > 0$: local minimum, value $f(1) = 2$. So the local maximum value $(-2)$ is less than the local minimum value $(2)$, and (D) is false.''',
             'loss': 'Option (A): the values of the maximum and minimum swapped.',
             'slips': 'the sign of $f\'\'$ at $x = -1$.'}},
    {'n': 8, 'sec': 'A', 'paper': '2026C-6571', 'q': 6, 'why': 'maximum value of a modulus function; ' + POOL,
     'key': {'answer': '(B) Max f(x) = 5 at x = −1.',
             'model': r'''(B). $|x + 1| \ge 0$, so $f(x) = 5 - |x + 1| \le 5$, with equality when $x + 1 = 0$, that is $x = -1$. Maximum value 5 at $x = -1$.''',
             'loss': 'Option (C): $x = 0$ put in by habit.',
             'slips': ''}},
    # ---------------- Section B (2 marks each)
    {'n': 9, 'sec': 'B', 'paper': '2026-6541', 'q': 23, 'why': 'increasing: derivative of x^x; ' + POOL,
     'key': {'answer': r'$f$ is increasing for $x > \dfrac{1}{e}$, that is on $\left(\dfrac{1}{e}, \infty\right)$ (or $\left[\dfrac{1}{e}, \infty\right)$).',
             'model': r'''Let $y = x^x$; $\log y = x\log x$; $\dfrac{1}{y}\dfrac{dy}{dx} = 1 + \log x$. So $f'(x) = x^x(1 + \log x)$.

$f'(x) = 0$: since $x^x > 0$ for $x > 0$, $1 + \log x = 0$, $x = \dfrac{1}{e}$.

For $x > \dfrac{1}{e}$, $\log x > -1$, so $f'(x) > 0$. Hence $f$ is increasing on $\left(\dfrac{1}{e}, \infty\right)$.''',
             'loss': 'The derivative of $x^x$ written as $x\\cdot x^{x-1}$ (power rule misused) loses the first mark.',
             'slips': 'logarithmic differentiation for a variable power.'}},
    {'n': 10, 'sec': 'B', 'paper': '2026-6531', 'q': 22, 'why': 'increasing on a sub-interval, trigonometric; ' + POOL,
     'key': {'answer': r'Increasing in $\left(\dfrac{\pi}{3}, \dfrac{\pi}{2}\right)$ (or $\left[\dfrac{\pi}{3}, \dfrac{\pi}{2}\right)$).',
             'model': r'''$f'(x) = \sec^2x - 4$. $f'(x) = 0$: $\sec^2x = 4$, $\sec x = 2$ in $\left(0, \dfrac{\pi}{2}\right)$, $x = \dfrac{\pi}{3}$.

For $0 < x < \dfrac{\pi}{3}$, $\sec^2x < 4$: $f' < 0$. For $\dfrac{\pi}{3} < x < \dfrac{\pi}{2}$, $\sec^2x > 4$: $f' > 0$. So $f$ is increasing in $\left(\dfrac{\pi}{3}, \dfrac{\pi}{2}\right)$.''',
             'loss': 'The sign chart left out, so the conclusion is not justified.',
             'slips': '$\\sec x = -2$ is not in the interval: say so.'}},
    {'n': 11, 'sec': 'B', 'paper': '2026-6552', 'q': 23, 'why': 'increasing: fractional powers; ' + POOL,
     'key': {'answer': r'Increasing in $(0, 1)$ (or $(0, 1]$).',
             'model': r'''$f'(x) = \dfrac{15}{2}x^{1/2} - \dfrac{15}{2}x^{3/2} = \dfrac{15}{2}x^{1/2}(1 - x)$.

$f'(x) = 0$ gives $x = 1$ (as $x > 0$). For $0 < x < 1$, $f'(x) > 0$; for $x > 1$, $f'(x) < 0$. So $f$ is increasing in $(0, 1)$.''',
             'loss': 'A wrong power in the derivative: $\\frac{d}{dx}x^{5/2} = \\frac{5}{2}x^{3/2}$.',
             'slips': 'take out the common factor $\\frac{15}{2}x^{1/2}$ before reading the sign.'}},
    {'n': 12, 'sec': 'B', 'paper': '2026-6511', 'q': 22, 'why': 'related rates: inverted cone, from a figure; ' + POOL,
     'key': {'answer': r'The level is dropping at $\dfrac{3}{100\pi}$ mm/min ($\dfrac{dh}{dt} = -\dfrac{3}{100\pi}$ mm/min).',
             'model': r'''Let $V$, $r$, $h$ be the volume, radius and height of the perfume at time $t$. $\dfrac{dV}{dt} = -1$ mm$^3$/min. Semi-vertical angle $\dfrac{\pi}{6}$: $\dfrac{r}{h} = \tan\dfrac{\pi}{6}$, $r = \dfrac{h}{\sqrt{3}}$.

$V = \dfrac{1}{3}\pi r^2h = \dfrac{1}{3}\pi\dfrac{h^2}{3}h = \dfrac{\pi}{9}h^3$.

$\dfrac{dV}{dt} = \dfrac{\pi}{9}\cdot3h^2\dfrac{dh}{dt} = \dfrac{\pi h^2}{3}\dfrac{dh}{dt}$, so $\dfrac{dh}{dt} = \dfrac{3}{\pi h^2}\dfrac{dV}{dt} = -\dfrac{3}{\pi h^2}$.

At $h = 10$ mm: $\dfrac{dh}{dt} = -\dfrac{3}{100\pi}$ mm/min. The level is dropping at $\dfrac{3}{100\pi}$ mm/min.''',
             'loss': '$r$ not written in terms of $h$ before differentiating; the minus sign of a decreasing volume lost; unit missing.',
             'slips': '$\\tan 30^\\circ = \\frac{1}{\\sqrt3}$; differentiate only after $V$ is in one variable.'}},
    {'n': 13, 'sec': 'B', 'paper': '2026-6521', 'q': 23, 'why': 'absolute maximum (trigonometric) / related rates, proof; ' + POOL,
     'key': {'answer': r'(a) $\dfrac{5}{4}$. OR (b) $\dfrac{dS}{dt} = \dfrac{3C}{r}$, so $S$ varies inversely as $r$.',
             'model': r'''**(a)** $f'(x) = -\sin x + 2\sin x\cos x = \sin x(2\cos x - 1)$. $f'(x) = 0$: $\sin x = 0$ ($x = 0, \pi$) or $\cos x = \dfrac{1}{2}$ ($x = \dfrac{\pi}{3}$).

$f(0) = 1$, $f\left(\dfrac{\pi}{3}\right) = \dfrac{1}{2} + \dfrac{3}{4} = \dfrac{5}{4}$, $f(\pi) = -1$. Absolute maximum value $\dfrac{5}{4}$.

**OR (b)** Solid hemisphere: $V = \dfrac{2}{3}\pi r^3$, $\dfrac{dV}{dt} = 2\pi r^2\dfrac{dr}{dt} = C$ (constant), so $\dfrac{dr}{dt} = \dfrac{C}{2\pi r^2}$.

Total surface area $S = 2\pi r^2 + \pi r^2 = 3\pi r^2$; $\dfrac{dS}{dt} = 6\pi r\dfrac{dr}{dt} = 6\pi r\cdot\dfrac{C}{2\pi r^2} = \dfrac{3C}{r}$. So the rate of change of $S$ varies inversely as the radius.''',
             'loss': '(a) an end point left out of the comparison; (b) $S = 2\\pi r^2$ (curved surface only) for a solid hemisphere.',
             'slips': 'a solid hemisphere has a flat face too: $S = 3\\pi r^2$; choose one side of the OR and answer it whole.'}},
    # ---------------- Section C (3 marks each)
    {'n': 14, 'sec': 'C', 'paper': '2026-6552', 'q': 26, 'why': 'related rates, show that; ' + POOL,
     'key': {'answer': r'$\dfrac{dC}{dt} = \dfrac{K}{r}$: the rate of change of the circumference varies inversely as the radius.',
             'model': r'''Let $r$ be the radius of the ring. Area $A = \pi r^2$; $\dfrac{dA}{dt} = 2\pi r\dfrac{dr}{dt} = K$ ($K > 0$ a constant) ... (i)

Circumference $C = 2\pi r$; $\dfrac{dC}{dt} = 2\pi\dfrac{dr}{dt} = 2\pi\cdot\dfrac{K}{2\pi r}$, using (i), $= \dfrac{K}{r}$.

Thus the rate of change of the circumference varies inversely as the radius.''',
             'loss': 'The constant rate not named and used; the final statement not written.',
             'slips': 'write the conclusion in words: the scheme marks it.'}},
    {'n': 15, 'sec': 'C', 'paper': 'SQP2627-041', 'q': 27, 'why': 'related rates in context (competency-based, sample paper 2026-27); ' + POOL,
     'key': {'answer': '12 m/s.',
             'model': r'''Let $A$ be the area of the circle seen, $r$ its radius and $h$ the height of the drone at time $t$. Given $\dfrac{dA}{dh} = 44$ m$^2$ per metre and $\dfrac{dr}{dt} = 6$ m/s; to find $\dfrac{dh}{dt}$ when $r = 14$ m.

$A = \pi r^2$, so $\dfrac{dA}{dt} = 2\pi r\dfrac{dr}{dt}$, and $\dfrac{dA}{dt} = \dfrac{dA}{dh}\cdot\dfrac{dh}{dt}$. Hence $44\dfrac{dh}{dt} = 2\pi r\dfrac{dr}{dt}$.

At $r = 14$: $44\dfrac{dh}{dt} = 2\times\dfrac{22}{7}\times14\times6 = 528$, so $\dfrac{dh}{dt} = 12$ m/s. The height increases at 12 m/s at that instant.''',
             'loss': 'The chain $\\frac{dA}{dt} = \\frac{dA}{dh}\\cdot\\frac{dh}{dt}$ not written (it carries 1.5 marks).',
             'slips': 'reading the data: 44 is $dA/dh$, not $dA/dt$.'}},
    {'n': 16, 'sec': 'C', 'paper': '2026C-6571', 'q': 28, 'why': 'critical point with unknown constants; ' + POOL,
     'key': {'answer': r'$a = 1$, $b = 5$.',
             'model': r'''(3, 1) lies on the curve: $1 = \dfrac{3a - b}{(3 - 1)(3 - 4)} = \dfrac{3a - b}{-2}$, so $3a - b = -2$ ... (i)

$\dfrac{dy}{dx} = \dfrac{(x - 1)(x - 4)\,a - (ax - b)(2x - 5)}{(x - 1)^2(x - 4)^2}$.

(3, 1) is a critical point: at $x = 3$ the numerator is 0: $(2)(-1)a - (3a - b)(1) = 0$, that is $-2a - 3a + b = 0$, $b = 5a$ ... (ii)

From (i) and (ii): $3a - 5a = -2$, $a = 1$, $b = 5$.''',
             'loss': 'Only the critical-point condition used (the point must also lie on the curve); a slip in the quotient rule.',
             'slips': '$(x - 1)(x - 4)$ at $x = 3$ is $(2)(-1) = -2$: the sign matters.'}},
    {'n': 17, 'sec': 'C', 'paper': '2026C-6572', 'q': 28, 'why': 'absolute maximum and minimum, trigonometric; ' + POOL,
     'key': {'answer': r'$\dfrac{3\sqrt{3}}{4}$ (maximum $\dfrac{3\sqrt{3}}{4}$ at $x = \dfrac{\pi}{3}$, minimum 0).',
             'model': r'''$f'(x) = \cos x(1 + \cos x) + \sin x(-\sin x) = \cos^2x - \sin^2x + \cos x = 2\cos^2x + \cos x - 1 = (\cos x + 1)(2\cos x - 1)$.

$f'(x) = 0$: $\cos x = -1$ ($x = \pi$) or $\cos x = \dfrac{1}{2}$ ($x = \dfrac{\pi}{3}$), in $[0, \pi]$.

$f(0) = 0$, $f\left(\dfrac{\pi}{3}\right) = \dfrac{\sqrt{3}}{2}\cdot\dfrac{3}{2} = \dfrac{3\sqrt{3}}{4}$, $f(\pi) = 0$.

Maximum $\dfrac{3\sqrt{3}}{4}$, minimum $0$; their sum is $\dfrac{3\sqrt{3}}{4}$.''',
             'loss': '$\\sin^2x$ not replaced by $1 - \\cos^2x$, so the quadratic in $\\cos x$ is missed.',
             'slips': 'the end points 0 and $\\pi$ are part of the comparison.'}},
    # ---------------- Section D (5 marks)
    {'n': 18, 'sec': 'D', 'paper': '2026-6521', 'q': 33, 'why': 'increasing and decreasing (inverse trigonometric) / maximum volume word problem; ' + POOL,
     'key': {'answer': r'(a) Increasing in $\left(\dfrac{\pi}{4}, \pi\right)$, decreasing in $\left(0, \dfrac{\pi}{4}\right)$. OR (b) 12 cm and 6 cm.',
             'model': r'''**(a)** $f'(x) = -\dfrac{\cos x - \sin x}{1 + (\sin x + \cos x)^2} = \dfrac{\sin x - \cos x}{1 + (\sin x + \cos x)^2}$.

The denominator is positive, so the sign of $f'$ is the sign of $\sin x - \cos x$. $f'(x) = 0$: $\sin x = \cos x$, $x = \dfrac{\pi}{4}$ in $(0, \pi)$.

For $0 < x < \dfrac{\pi}{4}$, $\sin x < \cos x$: $f' < 0$, so $f$ is decreasing in $\left(0, \dfrac{\pi}{4}\right)$.

For $\dfrac{\pi}{4} < x < \pi$, $\sin x > \cos x$: $f' > 0$, so $f$ is increasing in $\left(\dfrac{\pi}{4}, \pi\right)$.

**OR (b)** Perimeter 36 cm: let the sides be $x$ and $18 - x$, and let the rectangle revolve about the side $18 - x$, so the cylinder has radius $x$ and height $18 - x$.

$V = \pi x^2(18 - x) = \pi(18x^2 - x^3)$; $\dfrac{dV}{dx} = \pi(36x - 3x^2)$.

$\dfrac{dV}{dx} = 0$: $x = 12$ cm ($x \ne 0$). $\dfrac{d^2V}{dx^2} = \pi(36 - 6x)$; at $x = 12$, $= -36\pi < 0$: maximum.

The volume is maximum when the sides are 12 cm and 6 cm.''',
             'loss': '(a) the derivative of $\\cot^{-1}u$ taken with a + sign; the sign chart missing. (b) the second-derivative test (1 mark) left out; the answer given as $x = 12$ only, without both sides.',
             'slips': '$\\frac{d}{dx}\\cot^{-1}u = -\\frac{1}{1 + u^2}\\frac{du}{dx}$; choose one side of the OR and answer it whole.'}},
]

KEY_FRONT = [
    '**What this test is made of.** Real CBSE board questions on Ch 6 only, each printed as the board printed it (cropped from the board\'s own paper, nothing retyped): the 2026 main papers, the 2026 compartment papers and the 2026-27 sample paper. The 2024 and 2025 main papers are the Maths mock reserve and are not used.',
    '**Seen before?** None of these 18 has been served to her, and Maths Ch 6 has no Pack, so none was printed for her Professor. If any was worked in class, tell the instructor and it will be swapped for its twin.',
    '**Level.** Medium, as she asked: the board\'s standard forms of every Ch 6 idea (rate of change, related rates, increasing and decreasing, local and absolute maxima and minima, a word problem), no case study.',
    '**One 5-mark question, not two.** The only unreserved 5-mark questions on Ch 6 are three sister versions of the same question (2026 series 65/2), so a second one would repeat the first. The marks are carried by the 2- and 3-mark sections.',
    '**Time.** 70 minutes for 35 marks, her order: 2 minutes a mark. The board\'s pace is about 2¼ minutes a mark (79 minutes for 35), so this test is about 9 minutes tighter than the board.',
    '**Scheme lines.** From the official marking scheme of each paper, word for word.',
]
KEY_END = [
    '**Coverage.** Rate of change: Q1, Q2. Related rates: Q3, Q12, Q13(b), Q14, Q15. Increasing and decreasing: Q9, Q10, Q11, Q18(a). Local maxima and minima: Q7. Absolute maxima and minima: Q4, Q5, Q6, Q8, Q13(a), Q16, Q17. Word problem (maximum volume): Q18(b).',
]
