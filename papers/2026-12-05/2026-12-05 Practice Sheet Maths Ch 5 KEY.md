---
title: "KEY · Practice Sheet · Maths · Ch 5 Continuity and Differentiability"
---

**Open only after pens down.**

*How to use it: tick each answer right or wrong. Nothing is totalled. An answer is right only if it would get full marks under the board's scheme: every step the scheme marks, the final answer in its simplest form.*

*"Scheme" lines below are the board's own marking scheme, word for word, with their marks. Where the board's scheme for that set is not in my records yet, the line says "key by the instructor, double-checked" (solved twice by two different routes, both agreeing).*

---

**1. (D) $0$** · Board 2026 · 65/3/1 · Q7

Since $\left|x^2\sin\dfrac1x\right|\le x^2\to0$, $\displaystyle\lim_{x\to0}f(x)=0$. And $f(0)=k(0+1)=k$. Continuity needs $k=0$.

Scheme: (D) · 1 mark.

Usual slip: putting $x=0$ into $x^2\sin\frac1x$ (undefined) instead of taking the limit.

**2. (B) At only two points** · Board 2026 · 65/4/1 · Q8

On $0<x<3$, $[x]$ jumps at $x=1$ and $x=2$, so it is not continuous there and hence not differentiable there. Everywhere else in $(0,3)$ it is constant, so differentiable.

Key by the instructor, double-checked (route 1: discontinuous ⇒ not differentiable at 1, 2; route 2: left and right derivatives at 1 and 2 are unequal, since one side jumps by 1).

Usual slip: counting $x=0$ or $x=3$, which are not inside the open interval.

**3. (C) $e^x\,e^{e^x}$** · Board 2026 · 65/4/1 · Q5

Chain rule: $\dfrac{d}{dx}e^{e^x}=e^{e^x}\cdot\dfrac{d}{dx}e^x=e^x\,e^{e^x}$.

Key by the instructor, double-checked (route 2: $\log y=e^x$, so $\frac1y\frac{dy}{dx}=e^x$, $\frac{dy}{dx}=e^x e^{e^x}$).

Usual slip: (B), forgetting the inner derivative.

**4. (A) $-1$** · Board 2026 · 65/5/1 · Q8

$\dfrac{\sin x+\cos x}{\sqrt2}=\cos\left(\dfrac{\pi}{4}-x\right)$, and for $-\frac{\pi}{4}<x<\frac{\pi}{4}$, $\frac{\pi}{4}-x\in\left(0,\frac{\pi}{2}\right)\subset[0,\pi]$. So the function is $\dfrac{\pi}{4}-x$, and its derivative is $-1$.

Key by the instructor, double-checked (route 2: chain rule with $u=\sin\left(x+\frac{\pi}{4}\right)$: $-\dfrac{u'}{\sqrt{1-u^2}}=-\dfrac{\cos\left(x+\frac{\pi}{4}\right)}{\cos\left(x+\frac{\pi}{4}\right)}=-1$, the cosine being positive on this interval).

Usual slip: (B), writing it as $\sin^{-1}$ of the same thing, or ignoring the interval.

**5. (D) $-e^{y-x}$** · Board 2026 · 65/2/1 · Q7

$-e^{-x}-e^{-y}\dfrac{dy}{dx}=0\Rightarrow\dfrac{dy}{dx}=-\dfrac{e^{-x}}{e^{-y}}=-e^{y-x}$.

Scheme: (D) · 1 mark.

Usual slip: (C), flipping the exponent when dividing.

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

**8. (a) Continuous at $x=3$ · (b) $\dfrac{dy}{dx}=\sqrt3$** · Board 2026 · 65/1/1 · Q21

\(a)

| Scheme (board's words) | Marks |
|---|---|
| $f(x)=\begin{cases}-\dfrac{(x-3)}{2(x-3)}, & x<3\\ \dfrac{x-6}{6}, & x\ge3\end{cases}\Rightarrow f(x)=\begin{cases}-\dfrac12, & x<3\\ \dfrac{x-6}{6}, & x\ge3\end{cases}$; $f(3)=-\dfrac12$; LHL $=\displaystyle\lim_{x\to3^-}f(x)=\lim_{x\to3^-}\left(-\dfrac12\right)=-\dfrac12$ | 1 |
| RHL $=\displaystyle\lim_{x\to3^+}f(x)=\lim_{x\to3^+}\dfrac{x-6}{6}=-\dfrac12$ | ½ |
| LHL = RHL = $f(3)$, hence the function $f(x)$ is continuous at $x=3$ | ½ |

\(b)

| Scheme (board's words) | Marks |
|---|---|
| Differentiating both sides w.r.to $x$, we get $\sqrt3\left(2x+2y\dfrac{dy}{dx}\right)=4\left(x\dfrac{dy}{dx}+y\right)$ | 1 |
| $\Rightarrow\dfrac{dy}{dx}=\dfrac{2y-\sqrt3x}{\sqrt3y-2x}$ | ½ |
| $\Rightarrow\left(\dfrac{dy}{dx}\right)_{\left(\frac12,\frac{\sqrt3}{2}\right)}=\sqrt3$ | ½ |

Usual slips: (a) writing $|x-3|=x-3$ for $x<3$ (it is $3-x$); missing the final sentence "LHL = RHL = $f(3)$, hence continuous", which carries its own ½. (b) forgetting $\frac{dy}{dx}$ on the $xy$ term (product rule).

**9. (a) $x^x$ · (b) shown** · Board 2026 · 65/5/1 · Q22

Key by the instructor, double-checked (the board's scheme for this set is not in my records yet).

\(a) Let $u=x^x$, $v=x\log x$. $\log u=x\log x\Rightarrow\dfrac{du}{dx}=x^x(1+\log x)$. $\dfrac{dv}{dx}=1+\log x$. So $\dfrac{du}{dv}=\dfrac{x^x(1+\log x)}{1+\log x}=x^x$.
Route 2: $u=x^x=e^{x\log x}=e^{v}$, so $\dfrac{du}{dv}=e^v=x^x$. Both agree.

\(b) $\dfrac{dy}{dx}=-Pu\sin ux+Qu\cos ux$; $\dfrac{d^2y}{dx^2}=-Pu^2\cos ux-Qu^2\sin ux=-u^2\left(P\cos ux+Q\sin ux\right)=-u^2y$. Hence $\dfrac{d^2y}{dx^2}+u^2y=0$.
Route 2 (check): $y$ is a combination of $\cos ux$ and $\sin ux$, each of which satisfies $f''=-u^2f$; so does $y$. Both agree.

Usual slips: (a) differentiating $x^x$ as $x\cdot x^{x-1}$; (b) losing the factor $u$ at each differentiation.

**10. ★ $\dfrac{dy}{dx}=\dfrac{y\left(y\cos x+\log y\cdot\sin^2x\right)}{\sin x\left(\cos x-y\log\sin x\right)}$** · Board 2026 · 65/3/1 · Q30

| Scheme (board's words) | Marks |
|---|---|
| $(\sin x)^y=y^{\cos x}\Rightarrow y\log\sin x=\cos x\log y$ | 1 |
| On diff. wrt $x$ both sides, we get $\dfrac{y\cos x}{\sin x}+\log\sin x\,\dfrac{dy}{dx}=\dfrac{\cos x}{y}\dfrac{dy}{dx}-\log y\cdot\sin x$ | 1½ |
| $\Rightarrow\dfrac{dy}{dx}=\dfrac{y\left(y\cos x+\log y\cdot\sin^2x\right)}{\sin x\left(\cos x-y\log\sin x\right)}$ or $\dfrac{\left(y\cot x+\sin x\cdot\log y\right)y}{\cos x-y\log\sin x}$ | ½ |

Usual slips: forgetting $\frac{dy}{dx}$ on $\log y$ (it is $\frac1y\frac{dy}{dx}$); a sign slip in $\frac{d}{dx}\cos x$ on the right side.
