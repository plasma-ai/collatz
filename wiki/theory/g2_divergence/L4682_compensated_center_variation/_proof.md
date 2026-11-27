---
name: theory/g2_divergence/L4682_compensated_center_variation/_proof
title: Compensated center variation detects the same output divergence proof
desc: Bounded real local centers have finite bare pullback variation, while compensation retains the unresolved output comparison.
tags: []
sources: []
created: 2026-10-27T23:40:00Z
updated: 2026-10-27T23:40:00Z
---

# Compensated center variation detects the same output divergence proof

***

Use the notation and author-recorded completion theorem of
[[theory/g2_divergence/L4676_completed_carry_excess/_index|L4676]].
For any prescribed $K\ge1$, put $r=x\bmod 2^K$. The rational

$$
\xi=-\frac{2^K-r}{2^K+1}
$$

lies in $(-1,0)$ and is congruent to $x$ modulo $2^K$.
Primitive reduction preserves its odd denominator and contact, with
height at most $2^{K+1}+1$. This demonstrates availability of bounded
real centers. It does not control their arithmetic heights or their
later real signs.

For a divergent input, L4676 gives bounded $L_n(t)$, finite
$\Lambda(n)$ and $P_n(t)\to\infty$. Its distinct-integer reciprocal
argument also gives $\sum_t1/(x_t+1)<\infty$; hence

$$
\sum_t\frac1{P_n(t)}
=\sum_t\frac{L_n(t)}{x_t+1}<\infty.
$$

Equivalently, this follows from the finite sum of positive even
deposits in L4676 by grouping consecutive odd runs, on which $1/P_n$
decreases geometrically with ratio $2/3$.

Set $r_i=-\xi_i/P_n(t_i)>0$. The original pullback is
$\zeta_i=-\beta_{t_i}-r_i$. For every finite sequence of cuts,

$$
\sum_i|\zeta_{i+1}-\zeta_i|
\le\beta_{\rm last}-\beta_{\rm first}
  +\sum_i(r_i+r_{i+1}).
$$

The nondecreasing $\beta_t=L_n(t)-n-1/P_n(t)$ tends to
$\Lambda(n)-n$. The $r_i$ are summable by the uniform real bound.
Thus the bare variation is finite.

For the same output original the shifted deposit satisfies

$$
C_m(t)=\frac{E_m(t)}{a_0 3^{O_m(t)}}
      =\frac{L_m(t)-(m+1)}{a_0}.
$$

This function is nonnegative and nondecreasing. If $m$ diverges,
L4676 makes it bounded, so adding it to $\zeta$ preserves finite
variation. Conversely, finite variation of $\chi$ makes it bounded.
The already bounded $\zeta$ then bounds $C_m(t_i)$ on cofinal cuts.
Monotonicity bounds all $C_m(t)$, so $\Lambda(m)<\infty$, and L4676
implies divergence of that same $m$. Taking limits gives

$$
\lim_i\chi_i
=n-\Lambda(n)+\frac{\Lambda(m)-(m+1)}{a_0}
=q_0+\frac{\Lambda(m)-a_0\Lambda(n)}{a_0}.
$$

The summability premise concerns one ordinary divergent integer and
inherits L4676's use of L6000. The signed map has a different even
deposit; a quinary version would need its own completion theorem.
The equivalence does not give H2, a boundary cancellation rate, or a
favorable comparison for any paid original. It identifies exactly
what the proposed real-variation repair would still have to prove.
