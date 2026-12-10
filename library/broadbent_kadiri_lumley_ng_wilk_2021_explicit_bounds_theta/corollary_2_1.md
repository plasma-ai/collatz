---
name: broadbent_kadiri_lumley_ng_wilk_2021_explicit_bounds_theta/corollary_2_1
title: "Corollary 2.1: uniform upper bound for Chebyshev's theta(x)"
desc: |
  Corollary 2.1 (p. 3): uniform upper bound theta(x) <= (1 + 1.93378 * 10^(-8)) x
  for all x >= 0, combining Buthe's bound below 10^19 with M_0 = eps(19 log 10).
  Claims checked on arXiv:2002.11068v2; proof not verified here.
tags: []
sources:
  - "Samuel Broadbent, Habiba Kadiri, Allysa Lumley, Nathan Ng, and Kirsten Wilk, Sharper bounds for the Chebyshev function theta(x), Math. Comp. 90 (2021), no. 331, 2281-2315 (arXiv:2002.11068v2), Corollary 2.1, p. 3."
created: 2026-12-10T07:15:48Z
updated: 2026-12-10T07:15:48Z
---

# Corollary 2.1: uniform upper bound for Chebyshev's theta(x)

[[broadbent_kadiri_lumley_ng_wilk_2021_explicit_bounds_theta/_index|Source digest]]

***

## Statement

With Chebyshev's first prime-counting function
$\vartheta(x) := \sum_{p \le x} \ln p$, Broadbent–Kadiri–Lumley–Ng–Wilk
(2021), Corollary 2.1 (arXiv:2002.11068v2, p. 3), states that for every real
$x \ge 0$,

$$
\vartheta(x) \le \left(1 + 1.93378 \times 10^{-8}\right) x
= \left(1 + \frac{193378}{10^{13}}\right) x.
$$

The bound combines Büthe's bound $\vartheta(x) < x$ for $0 < x \le 10^{19}$
with the $k = 0$, $X_1 = 10^{19}$ entry
$M_0 = \varepsilon(19 \ln 10) = 1.93378 \times 10^{-8}$ of Table 8 in
Appendix B.

## Proof and read status

**Read status: claims checked; proof not verified.** The statement and its
two-line proof sketch were checked directly on p. 3 of arXiv:2002.11068v2.
Neither Büthe's range verification up to $10^{19}$ nor the Table 8 explicit
formula computation of $\varepsilon(19 \ln 10)$ is verified here.

## Corpus use

Supplies the upper endpoint bound $-\vartheta(\ell N) \ge -(1 + 193378/10^{13}) \ell N$
for every disjoint defect-$2$ Kummer prime cell $(\ell N, u N]$ in
[[../wiki/theory/g1_tower/L13767_hypergeometric_pade_kummer_divisor_and_w1_w4_one_sided_headroom/_index|L13767]]
(Clauses `(b)` and `(c)`, where Clause `(b)`'s $77$-cell analytic divisor
also verifies the weaker upper coefficient $10001/10000$) and in
[[../wiki/theory/g1_tower/L13768_two_hop_differencing_wall_bridge_through_three_fifths/_index|L13768]]
(Clause `(c)`, paired solely with Schoenfeld 1976 Theorem 6\*).
