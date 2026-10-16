---
name: tan_zhang_2026_sharp_diameter_bounds_nonnegative_cyclotomic_multiples
title: "Tan–Zhang (2026): Sharp Diameter Bounds for Nonnegative Cyclotomic Multiples"
desc: |
  Proves Steinberger's conjecture: a nonzero polynomial with nonnegative
  coefficients divisible by Phi_N has support diameter at least (p-1)N/p, p
  the least prime factor of N, with equality only for shifted p-term
  geometric sums. A speculative constraint for the cyclotomic branch of the
  cycle question's small-order sieve; not consumed.
tags: []
sources: []
license: CC-BY-4.0
created: 2026-09-18T02:43:17Z
updated: 2026-10-15T23:40:39Z
---

# Tan–Zhang (2026): Sharp Diameter Bounds for Nonnegative Cyclotomic Multiples

[[_index|..]]

[[tan_zhang_2026_sharp_diameter_bounds_nonnegative_cyclotomic_multiples/tan_zhang_2026_sharp_diameter_bounds_nonnegative_cyclotomic_multiples.pdf|tan_zhang_2026_sharp_diameter_bounds_nonnegative_cyclotomic_multiples.pdf]]: ...

***

Hu Tan, Ying Zhang, "Sharp Diameter Bounds for Nonnegative Cyclotomic Multiples," arXiv:2609.07646 (2026).
The copy read for this card is v1 [math.NT], dated 7 September 2026.

**Local reading copy.** A Markdown reading copy sits beside the PDF. The arXiv
record (https://arxiv.org/abs/2609.07646, read 2026-10-02) names the Creative
Commons Attribution 4.0 license.

## Research digest

Tan and Zhang prove sharp support-diameter bounds for polynomials with
nonnegative real coefficients divisible by a cyclotomic polynomial. Their
Theorem 1.1 (p. 2): for $N\ge2$ with least prime divisor $p$, every nonzero
$F\in\mathbb R[X]$ with nonnegative coefficients and $\Phi_N\mid F$ has
$\max\operatorname{supp}F-\min\operatorname{supp}F\ge(p-1)N/p$, with
equality exactly for $F=cX^b(1+X^{N/p}+\cdots+X^{(p-1)N/p})$, $c>0$,
$b\in\mathbb Z_{\ge0}$; this proves Steinberger's conjecture, which
Steinberger had proved for even $N$, for prime powers, and when the distinct
prime factors $p=p_1<\cdots<p_s$ of $N$ satisfy
$2/p_1>\sum_{i=2}^s1/p_i$ (1.4).
Evaluated at a primitive $N$th root of unity, such a polynomial gives a
vanishing sum of $N$th roots of unity with nonnegative weights, its exponent
support recording where the mass lies.  The extremal constructions and sharp
bounds provide another way to constrain the geometry of positive relations.

## Bears on

**Bears on.** A speculative possible technique, not a consumed result. In
[[../wiki/research/spine_potential/no_nontrivial_t_cycles_l526/routes/small_order_strata_sieve/_index|L526's small-order strata sieve]]
the third, degenerate branch of each stratum, $R_d\ne0$ with $\Phi_d\mid R_d$,
is exactly a vanishing sum of $d$th roots of unity, which the route sends to
the Mann, Conway–Jones and Dvornicich–Zannier classification. Theorem 1.1
bounds the support diameter of such a relation from below when its
coefficients are nonnegative, completing the cases that
[[steinberger_2012_lowest_degree_polynomial_nonnegative_coefficients_divisible_by_n_th_cyclotomic_polynomial/_index|Steinberger (2012)]]
proved. The route's relation polynomials are signed (its smallest witness is
$R_6=(T-1)(T^3+1)$), and the paper gives no bound for signed relations, so a
reduction to the nonnegative case would have to come first. The paper proves
nothing about $2^n-3^k$ or the Collatz map, and no claim or lead cites it.
