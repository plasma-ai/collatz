---
name: theory/g1_tower/L3498_graded_source_ceiling/_proof
title: Graded full-source norms and bank exclusions — proof
desc: |
  The actual numerator gives a graded, submultiplicative norm and exact exclusions for one positive integer bank.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# Graded full-source norms and bank exclusions — proof

Write $C=\sum c_{i,k}q^i Z^k$. Evaluation at $q=2/p$ and the
triangle inequality give

$$
|p^L C(2/p,b)|\le\sum_{i,k}|c_{i,k}|2^ip^{L-i}b^k=W_{L,b}(C).
$$

The weights multiply exactly when two monomials are multiplied, using
$L_1+L_2$ for the product. The coefficient convolution triangle inequality
therefore proves submultiplicativity. At $b=0$ this is a seminorm; no gain
with zero denominator is defined.

For the specified literal source, $U_b=D_L(B)+\sum_k a_kb^k$.
Coefficientwise nonnegativity of $f$, followed by the triangle inequality
on the actual truncated numerator, gives

$$
D_L(B)\le\sum_k a_k F_L^k.
$$

This uses only the finite sum $F_L$, never its infinite real limit.
The binomial theorem gives $b^k+F_L^k\le(b+F_L)^k$ for $k\ge1$.
Neither step depends on the offset sign.

If $\alpha=N\in\mathbb Z_{>0}$ and $z(N)\ne0$, then $z(N)$ is a
nonzero ordinary integer divisible by $2^\kappa$. Consequently

$$
2^\kappa g\le |R(N)|\le U_N.
$$

The coefficients of $U_b$ are nonnegative, so $U_N\le U_b$ for $N\le b$.
This proves the exclusion. For $N\ge1$, each $N^k\le N^D$, giving
$U_N\le N^D U_1$. Set $r=(N+F_L)/(1+F_L)\ge1$; then

$$
V_N=\sum_k a_k(1+F_L)^k r^k\le r^D V_1.
$$

Combine this with the integer ceiling to obtain the last assertion.
The hypotheses $R\ne0$ and the displayed source form ensure $V_1>0$.

The ordinary integer and the nonzero value are essential. A 2-adic zero,
a changing finite realizer or a real series value cannot supply this
Archimedean lower bound. Integer cycles for either offset sign obey the
same ceiling whenever the certificate is nonzero at their bank; multiplier
five has exactly the same valid conditional identity. No orbit exclusion
is inferred merely from these algebraic inequalities.
