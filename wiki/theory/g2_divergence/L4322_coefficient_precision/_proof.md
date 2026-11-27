---
name: theory/g2_divergence/L4322_coefficient_precision/_proof
title: Coefficient precision at a fixed integer bank — proof
desc: |
  Coefficient precision at a fixed integer bank.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# Coefficient precision at a fixed integer bank — proof

***

Let R=u0*F+v0*G and K=bF-aG. Then R(z)=E and K(z)=0.
Since E divides F_A*G(z)-G_A*F(z)=det(F,G), lambda is an integer.
The leading coefficient of K is lambda. Therefore

$$
J_j=2^jR+K,\qquad J_j(z)=2^jE,\qquad
(J_j)_A=2^jA_0+\lambda.
$$

For j>=1 the last quantity is odd. The full content g_j is consequently
odd and divides odd(E), giving the stated exact primitive precision.
The nonzero evaluation R(z)=E implies R!=0. For sufficiently large j,
the triangle inequality gives ||J_j||_1>=2^{j-1}||R||_1. Hence

$$
Q(J_j)=\frac{2^{v_2(E)+j}g_j}{\|J_j\|_1}
\le\frac{2^{v_2(E)+1}\operatorname{odd}(E)}{\|R\|_1}.
$$

The finitely many smaller j have finite ratios. This proves boundedness,
without pretending that J_j is a common scalar multiple of one row:
it also contains the fixed nonzero kernel row K.

For the actual first and second failures of the source-704 bank,
[[theory/g2_divergence/L4316_two_failure_fork_precision/_index|L4316
supplies the original-prefix row convention]]. Direct reconstruction gives

```text
E=21522702619203600384, v2(E)=52,
lambda=-13051712542780163277.
```

The evidence checks j=1,8,32,128, giving primitive precisions
53,60,84,180 and full content 81 in each case. The raw cost is
|u_j|+|v_j|; even the first of these examples costs 6041. There is no
unbounded-ratio conclusion, and no argument here restricts every possible
moving-bank coefficient choice to this construction.
