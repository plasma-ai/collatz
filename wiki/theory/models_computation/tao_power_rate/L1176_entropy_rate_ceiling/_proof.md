---
name: theory/models_computation/tao_power_rate/L1176_entropy_rate_ceiling/_proof
title: "Entropy tilts and the necessary exponent"
desc: "A low-entropy geometric tilt has nonvanishing digit entropy; likelihood comparison transfers its obstruction to a variational ceiling for the original entropy rate."
tags: []
sources: []
created: '2026-10-24T22:56:41Z'
updated: '2026-10-24T22:56:41Z'
---

# Entropy tilts and the necessary exponent

***

This is an author-recorded proof of
[[theory/models_computation/tao_power_rate/L1176_entropy_rate_ceiling/_index|the necessary entropy-rate ceiling]].
It uses no finite computation.

For $h\geq n$, put

$$d_{n,h}=\log3-H(D\mid L,A_n=h),\qquad0\leq d_{n,h}\leq\log3.$$

Under any geometric letter law
$\Pr_s(a=j)=p(1-p)^{j-1}$, $p=1/s$, conditioning on total height $h$
gives the uniform law on positive compositions. Hence $d_{n,h}$ does
not depend on the tilt. The tilted letter entropy is

$$\mathfrak h(s)=s\log s-(s-1)\log(s-1).$$

First-letter injectivity gives
$H_s(X_n)=\mathfrak h(s)+H_s(X_{n-1})-H_s(a_1\mid X_n)$.
Conditioning on size can only reduce top-digit conditional entropy.
Consequently the tilted joint quantity satisfies

$$D_n^{A,(s)}
 =\sum_h\Pr_s(A_n=h)d_{n,h}
 \geq\log3-\mathfrak h(s). \tag{1}$$

This is the tilted form of
[[theory/models_computation/tao_power_rate/L1174_exact_size_entropy/_index|the first-letter and size-conditioning identities]].
It is an averaged assertion, not a lower bound on each height fiber.

Since $\mathfrak h'(s)=\log(s/(s-1))>0$,
$\mathfrak h(1+)=0$, and $\mathfrak h(2)=\log4$, there is a unique
$s_*\in(1,2)$ with $\mathfrak h(s_*)=\log3$.
Write $I(s)=s\log2-\mathfrak h(s)$. This is the relative entropy of
one tilted geometric letter with respect to the original law, and is
strictly positive except at $s=2$.

Fix $1<s<s_*$ and a small $\varepsilon>0$. The geometric Chernoff
bound gives exponentially small tilted probability outside
$|A_n-sn|\leq\varepsilon n$. Boundedness of $d_{n,h}$ and (1) imply
that for all sufficiently large $n$,

$$\sum_{|h-sn|\leq\varepsilon n}\Pr_s(A_n=h)d_{n,h}
 \geq\frac12(\log3-\mathfrak h(s)). \tag{2}$$

For each exact height, the original-to-tilted likelihood ratio is

$$\frac{\Pr(A_n=h)}{\Pr_s(A_n=h)}
 =\frac{2^{-h}}{p^n(1-p)^{h-n}}
 =\exp\!\left[-nI(s)-(h-sn)\log(2(1-1/s))\right]. \tag{3}$$

On the interval in (2), its minimum is at least
$\exp[-n(I(s)+\varepsilon|\log(2(1-1/s))|)]$.
Multiplying (2) by this value proves the lower bound stated on the card.

If $D_n^A\leq Ce^{-rn}$, first let $\varepsilon$ decrease to zero for
each fixed $s$, obtaining $r\leq I(s)$. Then let $s$ increase to $s_*$:

$$r\leq I(s_*)=s_*\log2-\log3
 =0.0393926772052\ldots. \tag{4}$$

This order of limits uses no uniformity in a moving tilt.
The decimal is illustrative; the exact expression is the conclusion.
Because $s_*\ne2$, this is a positive ceiling, not a disproof of
all positive rates.

An eventual contraction $D_{k+m}^A\leq(1-c)D_k^A$ gives the upper
rate $-\log(1-c)/m$; finite initial values are absorbed into its
constant. Equation (4) therefore forces

$$c\leq1-e^{-mI(s_*)}.$$

For $m=2$ the right side is approximately $0.07576$; for $m=4$ it is
approximately $0.14578$. No finite observed gain proves the same gain
eventually.

The same argument forbids a uniform exponentially small $d_{n,h}$
on a window $s_0n\leq h\leq Rn$ with $s_0<s_*$ and $R>2$:
choose a tilted mean strictly between $s_0$ and $s_*$; its typical
height lies in the window, contradicting (1).
It does not decide the window beginning above $s_*$.

For the base-five random law with the original mean two, (1) instead
gives $D_n^{A,(5)}\geq\log5-\log4>0$.
Offset negation preserves every entropy. These are law-level
statements; the positive-integer input for a density application is
separate.
