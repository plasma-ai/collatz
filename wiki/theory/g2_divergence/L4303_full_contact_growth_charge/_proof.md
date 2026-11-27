---
name: theory/g2_divergence/L4303_full_contact_growth_charge/_proof
title: Proof of L4303
desc: |
  Author-recorded proof of L4303, including its hypotheses and scope.
tags: []
sources: []
created: 2026-10-26T11:47:25Z
updated: 2026-10-26T11:47:25Z
---

# Proof of L4303

***

**Verification.** Complete author-recorded argument; no independent whole-statement review is retained.

The exact pullback identity is

\[
A_0z_0+B_0=2^s\delta.
\]

Its gcd $g3^c$ is odd, so it divides $\delta$. It is coprime to
$2^v$, proving $2^vg3^c\mid\delta$ and
$|\delta|\ge2^vg3^c$. Since

\[
z_t=P_t(z_0+C_t),\qquad P_t=3^r/2^t,
\]

division proves the asserted ratio. If $c=r$ and $2^t>z_0+C_*$, its
right side exceeds one. A negative difference between positive endpoints
has absolute value less than $z_t$; it is impossible. The positive
difference gives the lower ratio bound. Both shifted shortcut branches
on $z\ge2$ are at most $3z/2$, proving the upper ratio bound.

Here is the uniform bound used in the last clause. Let $Y_t$ be the affine
trajectory on the same word from initial value one. Positivity gives
$Y_t\le z_t\le z_0Y_t$. L683 implies $\sum1/x_t<\infty$, hence
$\sum1/Y_t<\infty$. Directly from the two branches,

\[
1+C_t=Y_t/P_t=\prod_{\substack{i<t\\\text{bit }i=0}}(1+1/Y_i).
\]

The product is bounded by $\exp(\sum_i1/Y_i)$. Thus $C_t\le C_*$
for a finite orbit-dependent constant.

In particular full-content contacts at late cuts require

\[
s-t\ge\frac{t+v+\log_2g}{\log_2(3/2)}-O_{z_0,C_*}(1).
\]

If the entire orbit has one-runs of length at most $V\ge2$, its word
multiplier is at most $3^V2^{\gamma_V(s-t)}$, where
$\gamma_V=V\log_2(3)/(V+1)-1>0$. The bounded zero-branch correction
product then strengthens the denominator in this lower bound to
$\gamma_V$. Cofinal bounded-depth pd returns do not give this global
depth ceiling. Neither lower bound contradicts arbitrary H2 gaps.

This is an integer argument: the nonzero integral difference has magnitude
at least its divisor. A two-adic or rational evaluation supplies no such
Archimedean lower bound. The signed control's periodic zero evaluation fails
the nonzero hypothesis, and the quinary map has different growth and lattice
conditions.
