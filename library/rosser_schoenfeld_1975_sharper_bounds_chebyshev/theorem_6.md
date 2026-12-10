---
name: rosser_schoenfeld_1975_sharper_bounds_chebyshev/theorem_6
title: "Theorem 6: explicit lower bound theta(x) >= 0.998 x for x >= 487,381"
desc: |
  Theorem 6 / eq. (5.2): explicit lower bound theta(x) >= 0.998 x = (499/500) x
  for all x >= 487,381. Statement cross-checked against BKLNW (2021) Table 1
  and exact prime-sieve boundary check; proof not verified here.
tags: []
sources:
  - "J. Barkley Rosser and Lowell Schoenfeld, Sharper bounds for the Chebyshev functions theta(x) and psi(x), Math. Comp. 29 (1975), no. 129, 243-269, Theorem 6 / eq. (5.2)."
created: 2026-12-10T07:15:48Z
updated: 2026-12-10T07:15:48Z
---

# Theorem 6: explicit lower bound theta(x) >= 0.998 x for x >= 487,381

[[rosser_schoenfeld_1975_sharper_bounds_chebyshev/_index|Source digest]]

***

## Statement

With $\vartheta(x) := \sum_{p \le x} \ln p$, Rosser and Schoenfeld (1975),
Theorem 6 / eq. (5.2), establishes that for every real $x \ge 487{,}381$,

$$
\vartheta(x) \ge 0.998\,x = \frac{499}{500}\,x.
$$

The threshold $487{,}381$ is prime and exact: direct prime-sieve evaluation
gives $\vartheta(487{,}380)/487{,}380 = 0.9979999424... < 0.998$ and
$\vartheta(487{,}381)/487{,}381 = 0.9980247665... > 0.998$.

## Proof and read status

**Read status: claims checked; proof not verified.** The bound and threshold
were cross-checked against Table 1 (p. 3) of
[[broadbent_kadiri_lumley_ng_wilk_2021_explicit_bounds_theta/_index|Broadbent–Kadiri–Lumley–Ng–Wilk (2021)]]
and the boundary transition was verified directly by exact prime summation.
The published analytic proof is not verified here.

## Corpus use

Supplies the intermediate-scale lower bound $\vartheta(u N) \ge (499/500) u N$
for Kummer prime cells with $487{,}381 \le u N_0 < 1{,}155{,}901$ in Clause
`(b)` (Chebyshev Triple B) of
[[../wiki/theory/g1_tower/L13767_hypergeometric_pade_kummer_divisor_and_w1_w4_one_sided_headroom/_index|L13767]],
where ablation confirms it is load-bearing at $N_0 = 6.25 \times 10^7$ for
all three single-hop headroom rows and the $77$-cell analytic divisor. Neither
`L13767(c)` nor
[[../wiki/theory/g1_tower/L13768_two_hop_differencing_wall_bridge_through_three_fifths/_index|L13768]]
consumes this theorem.
