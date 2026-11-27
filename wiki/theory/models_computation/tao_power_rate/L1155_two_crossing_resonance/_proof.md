---
name: theory/models_computation/tao_power_rate/L1155_two_crossing_resonance/_proof
title: "Proof of L1155"
desc: "A genuine one-frequency stopped chain defeats the n log_2 3 plus bounded entry-cost strengthening, while leaving a linear margin open."
tags: []
sources: []
created: "2026-10-24T13:04:26Z"
updated: 2026-10-24T13:14:24Z
---

# Proof of L1155

***

Put $\alpha=\log_2 3$. Its irrationality and Dirichlet approximation give
infinitely many positive integer pairs $(D,n)$ with $|D-\alpha n|<1/n$.
Let $q=3^n$ and $r=2^D-q$. For all sufficiently large such pairs,

$$0<|r|\leq 2q/n.$$

The integer $r$ is odd and prime to three. Define

$$d_1=\left\lfloor\log_2\frac{\epsilon q}{|r|}\right\rfloor,\qquad
d_2=\left\lfloor\log_2(\epsilon3^{n-4})\right\rfloor,$$

$$l_1=3+d_1,\qquad l_2=l_1+D,\qquad e_2=l_2-d_2,\qquad
\xi=r2^{l_1-1}\pmod q.$$

For large $n$, both depths are nonnegative and $D-d_2>10$.
At $(1,3)$ the centered numerator is $r2^{d_1}$, so the point is black.
Its top is $l_1$, with odd numerator $r$; the point immediately above is
white. As column one is the left boundary, this is a maximal corner.

The identity $r=2^D-q$ shows that the numerator at $(1,l_2)$ is one.
This is a second maximal corner in column one. At $(3,e_2)$ the
conductor is $n-4$ and the centered numerator is $2^{d_2}$.
Thus this is a black point with remaining depth $d_2$ and top $l_2$.
Also $e_2>l_1$, so the two entries are successive under the stopped rule.

To realize them, take

$$b_1=3,\quad b_2=e_2-6,\quad b_3=3,\quad
b_j=2\quad(4\leq j\leq\lfloor n/2\rfloor).$$

For large $n$, $b_2\geq2$ and $b_2\ne3$. The only marked points are
therefore exactly $(1,3)$ and $(3,e_2)$. Both are black, and the second
lies above the first top. This proves actual one-frequency realizability,
not just membership in a relaxed family. Every letter has positive Pascal
probability, although no uniform probability lower bound is asserted.

The depth estimates are

$$d_1\geq\log_2 n+\log_2\epsilon-2,\qquad
d_2\geq(n-4)\alpha+\log_2\epsilon-1.$$

They give the claim with $C_\epsilon=4\alpha-2\log_2\epsilon+3$.
The top span is $D<2n$ eventually. Since $|r|\geq1$,
$d_1\leq\alpha n+\log_2\epsilon$ and hence
$l_2\leq2\alpha n+O_\epsilon(1)<4n$.

The corner relation is

$$r-2^D=-3^n.$$

Here the corner-column difference is zero, while $D\asymp n$ and
$|r|/3^n\to0$. Thus a test based on
$|D-\log_2(9)\,\Delta_{\rm column}|>C\log n$ does not exclude
strong cancellation: it is cancellation between $2^D$ and $3^n$.

The result leaves a fixed linear margin
$\log_2 3<\beta<2$ available. With two entries it remains compatible
with the fixed-number budget, whose allowed error is $\eta n$.
Changing the sign of $\xi$ preserves the construction's black sets.
It concerns integer residues and a finite possible word, not an
individual positive orbit. No density or convergence conclusion follows
from this example alone. The argument is author-recorded, without
independent review.
