---
name: theory/models_computation/burst_compression/L9954_cofinal_two_prime_last_minimum/consumer
title: "The complete price for a two-prime last-direction bound"
desc: "A quadratic entry-height estimate leaves positive surplus while retaining the original source and prefix."
tags: []
sources: []
created: 2026-10-28T17:00:00Z
updated: 2026-10-28T17:00:00Z
---

# The complete price for a two-prime last-direction bound

***

Assume [L9954](_index.md). For $0\le h\le n$,
$\Phi(h)\le h(h+1)/2$. For $h=-m$, $0\le m\le2n-1$,
$\Phi(-m)\le m(m+1)/2$. All exponents are nonnegative, hence

$$0\le\Phi(h)\le2n^2-n,\qquad H_n\le9^{2n^2-n}.$$

Each selected integer row therefore has norm at most
$9^{2n^2-n}2^{h_n}$. With the original
[[theory/models_computation/burst_compression/L4470_uniform_rectangular_certificate/_index|L4470 precision and prefix denominator]], its margin is at least

$$
(120-72\log_2 3)n^2+(75-44\log_2 3)n
+7-\log_2 5-h_n.
$$

The leading coefficient is positive. For example
$3^3<2^5$ implies $\log_2 3<5/3$, so $72\log_2 3<120$.
Since $h_n=o(n^2)$, the margin tends to infinity along the selected
unbounded orders. By
[[theory/models_computation/burst_compression/L4471_rectangular_evaluation_rank/_index|L4471 full dimension and rank-two evaluation]],
the family is a full rational span and contains two independent original
pairs. The
[[theory/models_computation/burst_compression/L9947_paid_polynomial_span_supplier/consumer|fixed-source integer-divisibility argument]]
then excludes every fixed rational $F_2(z)$.

The use of an ordinary integer is exactly at the source identity
$F_2(z)=1+b_0$ from L4467, or its reflected $1-b_0$. It is the same
integer for every selected order. These finite forms do not identify
real and two-adic infinite sums, and a different source at each order
would not give this contradiction.

The implication excludes the restricted binary-ramp class. It does not
supply arbitrary-no33 or actual-H2 coverage, or GE_bin's separate
same-source nonvanishing. The quinary analogue pays the full $5^E$
prefix, already exceeding $2^V$, before any vector height is charged.
