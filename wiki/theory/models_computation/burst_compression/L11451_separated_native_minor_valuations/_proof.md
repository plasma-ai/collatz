---
name: theory/models_computation/burst_compression/L11451_separated_native_minor_valuations/_proof
title: "Proof of L11451"
desc: "Exact argument and limits for separated native minors have exact extremal valuations."
tags: []
sources: []
created: 2026-10-29T15:45:00Z
updated: 2026-10-29T15:45:00Z
---

# Proof of L11451

***

The forward differences are

$$U(t+1)-U(t)=t+\epsilon_{M+t},\qquad
\Delta^2U(t)=1+\epsilon_{M+t+1}-\epsilon_{M+t}\in\{0,1,2\}.$$

A zero second difference is a descent $10$ in the binary word, so two
zero second differences cannot be adjacent. Convexity gives the Monge
inequality for $U(i-k)$. If two columns are separated by at least two,
the difference between crossed and uncrossed assignments is a sum of
second differences over a rectangle whose width is at least two. This
sum is strictly positive. Every nonidentity permutation admits an
uncrossing, so the sorted pairing uniquely minimizes the exponent sum;
similarly the reversed pairing uniquely maximizes it.

The determinant polynomial has coefficient $+1$ at the unique smallest
exponent $s$ and coefficient $\pm1$ at the unique largest exponent $a$.
At $q=8/9$, every term above the minimum has strictly greater two-adic
valuation, and every term below the maximum has strictly greater
three-adic valuation. The two exact formulas follow, and either proves
nonvanishing. Allowing Laurent exponents changes no argument after
factoring a common monomial.

Every remaining prime can occur only in the numerator of the rational
determinant. Consequently

$$\det A_T=\pm2^{3s}3^{-2a}b,\qquad b\in\mathbb Z_{>0},\quad\gcd(b,6)=1,$$

which proves the real lower bound without assuming $b=1$.
For comparison the triangle inequality gives $|\det A_T|\le n!q^s$.

For columns $(2,3,5,\ldots,2n-1)$, every distinct column pair except
$(2,3)$ is separated by at least two. Any nonidentity permutation involving
another pair therefore has strictly larger cost than the sorted pairing.
The remaining adjacent transposition in the first two rows has cost
difference $U(-2)+U(0)-2U(-1)=1+\epsilon_{M-1}-\epsilon_{M-2}>0$ under
strictness. Thus the sorted minimizer remains unique. [[theory/models_computation/burst_compression/L11449_native_flag_shortcut_counterexamples/_index|L11449 gives the three-adic counterexample]]; the reversed pairing has no corresponding
strictness guarantee.

On the zero word, $U(t)=\binom t2$ and $t_j=2j$. The fixed row-square
and column-square sums cancel between the two assignments, leaving

$$a-s=4\sum_{i=1}^n i^2-2(n+1)\sum_{i=1}^n i
=\frac{n(n^2-1)}3.$$

Thus the ratio between the elementary upper and lower bounds is
$n!9^{n(n^2-1)/3}$. Removing all extremal ties does not remove the
cubic loss in this real estimate. The claim supplies local valuations,
not a sharp real determinant bound or a cofinal native span.
