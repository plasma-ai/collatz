---
name: theory/models_computation/burst_compression/L11450_constant_window_paid_spans/_proof
title: "Proof of L11450"
desc: "Exact argument and limits for paid full native spans on constant binary windows."
tags: []
sources: []
created: 2026-10-29T15:45:00Z
updated: 2026-10-29T15:45:00Z
---

# Proof of L11450

***

Put $w_k=\binom{k+1}2-ek$ and $W=2n^2+n$. The identity

$$q^{\binom{i-k}2+e(i-k)}
=q^{\binom i2+ei}q^{w_k}(q^{-i})^k$$

turns the row equations into polynomial evaluations. Write

$$p(X)=\prod_{i=1}^n(8^iX-9^i)=\sum_{j=0}^n p_jX^j.$$

For each $a=2,\ldots,n$, define an integral vector supported on
$a,\ldots,a+n$ by

$$r^{(a)}_{a+j}=p_j8^{W-w_{a+j}}9^{w_{a+j}}.$$

All exponents are nonnegative since $0\le w_k\le W$ for $2\le k\le2n$.
Its weighted polynomial is
$\sum_k r^{(a)}_k q^{w_k}X^k=8^WX^ap(X)$, which vanishes at $q^{-i}$
for every row. The first nonzero coordinates of these vectors occur at
distinct positions $a$, so they are independent. The row matrix has rank
$n$: after the displayed row and column scalings, its first $n$ columns
form a Vandermonde matrix at the distinct nonzero points $q^{-1},\ldots,q^{-n}$.
Consequently the vectors span its full rational kernel.

Since

$$\sum_j|p_j|=\prod_{i=1}^n(8^i+9^i)\le2^n9^{n(n+1)/2},$$

and $8^{W-w_k}9^{w_k}\le9^W$, each height is at most
$2^n9^{(5n^2+3n)/2}$. The inequality $\log_2 9<4$ gives

$$\log_2 H<10n^2+7n\le16n^2<\log_2 R_n\qquad(n\ge2).$$

A constant window is strict at cutoff two. If such windows occur at
unbounded orders at the allowed anchors of the same original binary word,
[[theory/models_computation/burst_compression/L11441_adaptive_native_consumers/_index|L11441's paid rational-span consumer]]
applies to the same fixed ordinary integer source. No other word is
substituted, and no condition asserts that arbitrary H2 orbits acquire
these windows.

The algebraic construction also works with $9$ replaced by $25$ and
$q=8/25$, retaining every power of $25$. That does not give the ternary
source margin: the denominator-five consumer has negative leading
precision-minus-height margin. Sign-independent lattice identities also
do not produce a nonzero centered source for the reflected-three cycles.
