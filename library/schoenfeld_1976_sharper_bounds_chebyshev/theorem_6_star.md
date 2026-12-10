---
name: schoenfeld_1976_sharper_bounds_chebyshev/theorem_6_star
title: "Theorem 6*: explicit lower bound theta(x) >= 0.998697 x for x >= 1,155,901"
desc: |
  Theorem 6* / eq. (5.2*) (p. 356): explicit lower bound theta(x) >= 0.998697 x
  = (998697/10^6) x for all x >= 1,155,901. Statement cross-checked against
  BKLNW (2021) Table 1 and exact prime-sieve boundary check; proof not verified
  here.
tags: []
sources:
  - "Lowell Schoenfeld, Sharper bounds for the Chebyshev functions theta(x) and psi(x). II, Math. Comp. 30 (1976), no. 134, 337-360, Theorem 6* / eq. (5.2*), p. 356."
created: 2026-12-10T07:15:48Z
updated: 2026-12-10T07:15:48Z
---

# Theorem 6*: explicit lower bound theta(x) >= 0.998697 x for x >= 1,155,901

[[schoenfeld_1976_sharper_bounds_chebyshev/_index|Source digest]]

***

## Statement

With $\vartheta(x) := \sum_{p \le x} \ln p$, Schoenfeld (1976), Theorem 6\* /
eq. (5.2\*) (p. 356), establishes that for every real $x \ge 1{,}155{,}901$,

$$
\vartheta(x) \ge 0.998697\,x = \frac{998697}{10^6}\,x.
$$

The threshold $1{,}155{,}901$ is prime and exact: direct prime-sieve
evaluation gives $\vartheta(1{,}155{,}900)/1{,}155{,}900 = 0.9986960058...
< 0.998697$ and $\vartheta(1{,}155{,}901)/1{,}155{,}901 = 0.9987072193...
> 0.998697$.

## Proof and read status

**Read status: claims checked; proof not verified.** The bound and threshold
were cross-checked against Table 1 (p. 3) of
[[broadbent_kadiri_lumley_ng_wilk_2021_explicit_bounds_theta/_index|Broadbent–Kadiri–Lumley–Ng–Wilk (2021)]]
and the boundary transition was verified directly by exact prime summation.
The published analytic proof is not verified here.

## Corpus use

Supplies the lower endpoint bound $\vartheta(u N) \ge (998697/10^6) u N$ for
Kummer prime cells with $u N_0 \ge 1{,}155{,}901$ in
[[../wiki/theory/g1_tower/L13767_hypergeometric_pade_kummer_divisor_and_w1_w4_one_sided_headroom/_index|L13767]]
(Clauses `(b)` and `(c)`, covering 5,026 of the 5,122 cells in the 182-row
Triple A table and 32–38 cells per single-hop Triple B row) and in
[[../wiki/theory/g1_tower/L13768_two_hop_differencing_wall_bridge_through_three_fifths/_index|L13768]]
(Clause `(c)`, paired solely with BKLNW 2021 Corollary 2.1 to cross the
two-hop clearance wall at $c_* = 0.60$).
