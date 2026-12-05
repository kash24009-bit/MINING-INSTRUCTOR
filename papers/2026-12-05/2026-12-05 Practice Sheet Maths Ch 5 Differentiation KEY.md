---
title: "KEY · Practice Sheet · Maths · Ch 5 Differentiation"
---

**Open only after pens down.**

*How to use it: tick each answer right or wrong. Nothing is totalled. An answer is right only if it would get full marks under the board's scheme: every step the scheme marks, the final answer in its simplest form.*

*"Scheme" lines below are the board's own marking scheme, word for word, with their marks. Where the board's scheme for that set is not in my records yet, the line says "key by the instructor, double-checked" (solved twice by two different routes, both agreeing).*

---

**1. (C) $e^x\,e^{e^x}$** · Board 2026 · 65/4/1 · Q5

Chain rule: $\dfrac{d}{dx}e^{e^x}=e^{e^x}\cdot\dfrac{d}{dx}e^x=e^x\,e^{e^x}$.

Key by the instructor, double-checked (route 2: $\log y=e^x$, so $\frac1y\frac{dy}{dx}=e^x$, $\frac{dy}{dx}=e^x e^{e^x}$).

Usual slip: (B), forgetting the inner derivative.

**2. (A) $-1$** · Board 2026 · 65/5/1 · Q8

$\dfrac{\sin x+\cos x}{\sqrt2}=\cos\left(\dfrac{\pi}{4}-x\right)$, and for $-\frac{\pi}{4}<x<\frac{\pi}{4}$, $\frac{\pi}{4}-x\in\left(0,\frac{\pi}{2}\right)\subset[0,\pi]$. So the function is $\dfrac{\pi}{4}-x$, and its derivative is $-1$.

Key by the instructor, double-checked (route 2: chain rule with $u=\sin\left(x+\frac{\pi}{4}\right)$: $-\dfrac{u'}{\sqrt{1-u^2}}=-\dfrac{\cos\left(x+\frac{\pi}{4}\right)}{\cos\left(x+\frac{\pi}{4}\right)}=-1$, the cosine being positive on this interval).

Usual slip: (B), writing it as $\sin^{-1}$ of the same thing, or ignoring the interval.

**3. (A) $2$** · SQP 2026-27 · Q7

Put $\theta=\cos^{-1}x$, so $x=\cos\theta$ and $2x^2-1=\cos2\theta$; for $0\le x\le1$, $2\theta\in[0,\pi]$, so $\cos^{-1}\left(2x^2-1\right)=2\theta=2\cos^{-1}x$. Its derivative with respect to $\cos^{-1}x$ is $2$.

Scheme: (A) · 1 mark.

Usual slip: (B) or (C), dividing the two derivatives the wrong way round.

**4. (D) $-e^{y-x}$** · Board 2026 · 65/2/1 · Q7

$-e^{-x}-e^{-y}\dfrac{dy}{dx}=0\Rightarrow\dfrac{dy}{dx}=-\dfrac{e^{-x}}{e^{-y}}=-e^{y-x}$.

Scheme: (D) · 1 mark.

Usual slip: (C), flipping the exponent when dividing.

**5. (D) $\dfrac{3-e^{x+y}}{e^{x+y}}$** · Board 2026 · 65/2/2 · Q18

$e^{x+y}\left(1+\dfrac{dy}{dx}\right)=3\Rightarrow\dfrac{dy}{dx}=\dfrac{3}{e^{x+y}}-1=\dfrac{3-e^{x+y}}{e^{x+y}}$.

Scheme: (D) · 1 mark.

Usual slip: (A), forgetting the $1$ from $\frac{d}{dx}(x+y)$.

**6. (A) $-2\sqrt{\cos x}\cdot\cot x\cdot\operatorname{cosec}x$** · Board 2026 (compartment) · 65/7/3 · Q14

$\dfrac{d}{dx}\log\sin x=\cot x$; $\dfrac{d}{dx}\sqrt{\cos x}=\dfrac{-\sin x}{2\sqrt{\cos x}}$. Dividing: $\cot x\cdot\dfrac{2\sqrt{\cos x}}{-\sin x}=-2\sqrt{\cos x}\cdot\cot x\cdot\operatorname{cosec}x$.

Key by the instructor, double-checked (route 2: put $u=\sqrt{\cos x}$, so $\log\sin x=\frac12\log\left(1-u^4\right)$ and $\frac{d}{du}=\frac{-2u^3}{1-u^4}=\frac{-2\cos x\sqrt{\cos x}}{\sin^2x}$, the same).

Usual slip: (B), losing the minus sign from $\frac{d}{dx}\cos x$, or the 2.

**7. $\dfrac{dy}{dx}=-\dfrac{b}{a}$ at $t=\dfrac{\pi}{4}$** · Board 2026 · 65/2/1 · Q22

| Scheme (board's words) | Marks |
|---|---|
| $\dfrac{dx}{dt}=3a\sin^2t\cos t$, $\dfrac{dy}{dt}=-3b\cos^2t\sin t$ | 1 |
| $\dfrac{dy}{dx}=-\dfrac{b}{a}\cot t$ | ½ |
| $\left(\dfrac{dy}{dx}\right)_{t=\pi/4}=-\dfrac{b}{a}$ | ½ |

Usual slip: dropping the minus sign in $\frac{d}{dt}\cos^3t$.

**8. Proved: $y=\pm1$** · SQP 2026-27 · Q22

| Scheme (board's words) | Marks |
|---|---|
| $y=\sin(x+y)\Rightarrow\sin^{-1}y=x+y\Rightarrow\dfrac{1}{\sqrt{1-y^2}}=\dfrac{dx}{dy}+1\Rightarrow\dfrac{dx}{dy}=\dfrac{1-\sqrt{1-y^2}}{\sqrt{1-y^2}}$ | 1 |
| $\Rightarrow\dfrac{dy}{dx}=\dfrac{\sqrt{1-y^2}}{1-\sqrt{1-y^2}}$; so, $\dfrac{dy}{dx}=0\Rightarrow y=\pm1$ | 1 |

Usual slip: stopping at $\frac{dy}{dx}=\frac{\cos(x+y)}{1-\cos(x+y)}$ without turning $\cos(x+y)=0$ into $y=\pm1$ (since $y=\sin(x+y)$, $\cos(x+y)=0$ gives $y^2=1$).

**9. (a) $x^x$ · (b) shown** · Board 2026 · 65/5/1 · Q22

Key by the instructor, double-checked (the board's scheme for this set is not in my records yet).

\(a) Let $u=x^x$, $v=x\log x$. $\log u=x\log x\Rightarrow\dfrac{du}{dx}=x^x(1+\log x)$. $\dfrac{dv}{dx}=1+\log x$. So $\dfrac{du}{dv}=\dfrac{x^x(1+\log x)}{1+\log x}=x^x$.
Route 2: $u=x^x=e^{x\log x}=e^{v}$, so $\dfrac{du}{dv}=e^v=x^x$. Both agree.

\(b) $\dfrac{dy}{dx}=-Pu\sin ux+Qu\cos ux$; $\dfrac{d^2y}{dx^2}=-Pu^2\cos ux-Qu^2\sin ux=-u^2\left(P\cos ux+Q\sin ux\right)=-u^2y$. Hence $\dfrac{d^2y}{dx^2}+u^2y=0$.
Route 2 (check): $y$ is a combination of $\cos ux$ and $\sin ux$, each of which satisfies $f''=-u^2f$; so does $y$. Both agree.

Usual slips: (a) differentiating $x^x$ as $x\cdot x^{x-1}$; (b) losing the factor $u$ at each differentiation.

**10. ★ (A) $\dfrac{4\sqrt2}{3}$ · (B) $\dfrac{dy}{dx}=\dfrac{2}{x}\,x^{\log x}\log x+(\log x)^x\left(\log(\log x)+\dfrac{1}{\log x}\right)$** · SQP 2026-27 · Q28

\(A)

| Scheme (board's words) | Marks |
|---|---|
| $\dfrac{dx}{dt}=3\sin^2t\cos t$ and $\dfrac{dy}{dt}=-3\cos^2t\sin t$; $\dfrac{dy}{dx}=\dfrac{dy/dt}{dx/dt}=-\cot t$ | 1 |
| $\dfrac{d^2y}{dx^2}=\dfrac{d}{dt}\left(\dfrac{dy}{dx}\right)\cdot\dfrac{dt}{dx}=\operatorname{cosec}^2t\left(\dfrac{1}{3\sin^2t\cos t}\right)=\dfrac13\left(\sec t\cdot\operatorname{cosec}^4t\right)$ | 1 |
| At the point $\left(\dfrac{1}{2\sqrt2},\dfrac{1}{2\sqrt2}\right)$, $\sin^3t=\dfrac{1}{2\sqrt2}\Rightarrow t=\dfrac{\pi}{4}$; $\left.\dfrac{d^2y}{dx^2}\right\rvert_{t=\pi/4}=\dfrac{4\sqrt2}{3}$ | 1 |

\(B)

| Scheme (board's words) | Marks |
|---|---|
| Let $y=x^{\log x}+(\log x)^x=u+v$ where $u=x^{\log x}$ and $v=(\log x)^x$; $\log u=(\log x)^2$ and $\log v=x\cdot\log(\log x)$; $\dfrac1u\dfrac{du}{dx}=2(\log x)\cdot\dfrac1x$ and $\dfrac1v\dfrac{dv}{dx}=\log(\log x)+\dfrac{1}{\log x}$ | 1 |
| $\dfrac{du}{dx}=x^{\log x}\left(2(\log x)\cdot\dfrac1x\right)$ and $\dfrac{dv}{dx}=(\log x)^x\left(\log(\log x)+\dfrac{1}{\log x}\right)$ | 1 |
| $\dfrac{dy}{dx}=\dfrac{du}{dx}+\dfrac{dv}{dx}\Rightarrow\dfrac{dy}{dx}=\dfrac{2}{x}\,x^{\log x}\log x+(\log x)^x\left(\log(\log x)+\dfrac{1}{\log x}\right)$ | 1 |

Usual slips: (A) writing $\frac{d^2y}{dx^2}=\frac{d}{dt}\left(\frac{dy}{dx}\right)$ and forgetting to multiply by $\frac{dt}{dx}$; (B) taking the log of the whole sum at once (log of a sum is not a sum of logs: split into $u+v$ first).
