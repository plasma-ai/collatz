---
name: theory/g0_cycles/unit_support/L7850_integral_completion/_proof
desc: |
  Self-contained author proof with its exact scope and limitations.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/g0_cycles/unit_support/L7850_integral_completion/_proof

***

Put $d=b-a$. Direct calculation gives

\[
 t=a+\frac{a(a+1)}d=\frac{a(b+1)}d,\qquad
 t+1=\frac{b(a+1)}d.
\]

The first formula proves the divisibility equivalence. Positivity is immediate.
If $t$ is integral, each prime of $t$ divides $a(b+1)$ and each prime of
$t+1$ divides $b(a+1)$, proving the support assertion. Induction applies to any
finite sequence of integral completions.

For the cubic assertion, expand the three products in the stated identity and
use $1+\zeta+\zeta^2=0$. This is a polynomial identity in four independent
symbols for the radicals; it does not assume relations between the two pairs.
The product formulas are

\[
 \prod_{j=0}^2u_j=1,\quad \prod_{j=0}^2v_j=1,\quad
 \prod_{j=0}^2w_j=b-a.
\]

All $u_j,v_j$ are algebraic integers, and each has its inverse equal to the
product of the other two. They are therefore units. If $t$ is integral,
positivity of the chosen cube roots identifies

\[
 \frac{w_j}{d^{1/3}}=(t+1)^{1/3}-\zeta^j t^{1/3}.
\]

These three factors are also algebraic integer units, by the same product
argument. Their ratios are $w_j/w_l$, so every factor in the stated $x,y$
is a unit in the common number field. Divide the polynomial identity by the
nonzero $u_1v_1w_0$ to obtain $x+y=1$.

The third rational radical ratio satisfies

\[
 \frac{t+1}{t}=\frac{(a+1)/a}{(b+1)/b}.
\]

Thus completion makes a dependent cubic configuration. The construction is not
specific to multiplier $3$ or positive offset: the literal sign and multiplier
controls also have positive integer neighbor pairs. A target-specific consumer
must use additional source structure.
