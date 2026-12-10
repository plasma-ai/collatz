---
name: broadbent_kadiri_lumley_ng_wilk_2021_explicit_bounds_theta
title: "Broadbent–Kadiri–Lumley–Ng–Wilk (2021): Sharper bounds for the Chebyshev function theta(x)"
desc: |
  Explicit upper and lower bounds for Chebyshev's prime-counting function
  theta(x) across all ranges of x, including Corollary 2.1
  (theta(x) <= (1 + 1.93378e-8) x for all x >= 0) and Theorem 1 / Table 14
  (theta(x) >= (1 - 9.1639e-5) x for all x > e^20). Citation-only record;
  no file of this source is held.
tags: []
sources: []
license: reserved
created: 2026-12-10T07:15:48Z
updated: 2026-12-10T07:15:48Z
---

# Broadbent–Kadiri–Lumley–Ng–Wilk (2021): Sharper bounds for the Chebyshev function theta(x)

[[_index|..]]

[[broadbent_kadiri_lumley_ng_wilk_2021_explicit_bounds_theta/corollary_2_1|corollary_2_1]]: Corollary 2.1 (p. 3): uniform upper bound theta(x) <= (1 + 1.93378 * 10^(-8)) x for all x >= 0, combining Buthe's bound below 10^19 with M_0 = eps(19 log 10). Claims checked on arXiv:2002.11068v2; proof not verified here.

[[broadbent_kadiri_lumley_ng_wilk_2021_explicit_bounds_theta/theorem_1_table_14|theorem_1_table_14]]: Theorem 1 (p. 2) and Table 14 (p. 31, k = 0, log X_0 = 20): explicit lower bound theta(x) >= (1 - 9.1639 * 10^(-5)) x for all x > e^20. Claims checked on arXiv:2002.11068v2; proof not verified here.

***

## Source

Samuel Broadbent, Habiba Kadiri, Allysa Lumley, Nathan Ng, and Kirsten Wilk,
*Sharper bounds for the Chebyshev function $\theta(x)$*, *Mathematics of
Computation* **90** (2021), no. 331, 2281–2315; preprint
[arXiv:2002.11068v2](https://arxiv.org/abs/2002.11068) (27 Jan 2021).

The journal edition carries American Mathematical Society copyright and the
arXiv preprint carries arXiv's non-exclusive distribution license; both are
recorded as `reserved` (terms checked on 2026-12-10). No file of this source
is held: no license on record permits its redistribution, and the card cites
the edition named above.

## Digest and reading status

**Read status: claims checked; proofs not verified.** The statements of
Theorem 1 (p. 2), Table 1 (p. 3), Corollary 2.1 (p. 3), and Table 14
(Appendix B.5.1, p. 31) were checked against arXiv:2002.11068v2. The proofs
in Section 3 and the numerical zero-verification tables in Appendices A–B
were not verified here.

With $\vartheta(x) = \sum_{p \le x} \ln p$, the paper establishes explicit
bounds of the form $(1 - m_k / (\ln x)^k) x \le \vartheta(x) \le
(1 + M_k / (\ln x)^k) x$ for $k = 0, 1, \ldots, 5$, deriving $\vartheta$
estimates from explicit bounds $|\psi(x) - x| \le \varepsilon(b) x$
($x \ge e^b$) and explicit estimates for $\psi(x) - \vartheta(x)$. Table 1
(p. 3) also tabulates the classical $k = 0$ bounds of
[[rosser_schoenfeld_1975_sharper_bounds_chebyshev/_index|Rosser–Schoenfeld (1975)]]
and [[schoenfeld_1976_sharper_bounds_chebyshev/_index|Schoenfeld (1976)]].

## Extracted results

- [[broadbent_kadiri_lumley_ng_wilk_2021_explicit_bounds_theta/corollary_2_1|Corollary 2.1]]: uniform upper bound $\vartheta(x) \le (1 + 1.93378 \times 10^{-8}) x$ for all $x \ge 0$.
- [[broadbent_kadiri_lumley_ng_wilk_2021_explicit_bounds_theta/theorem_1_table_14|Theorem 1 and Table 14]]: explicit lower bound $\vartheta(x) \ge (1 - 9.1639 \times 10^{-5}) x$ for all $x > e^{20}$.

## Use

Consumed in the `G1` tower's hypergeometric Padé Kummer prime-cell divisor
estimates:
[[../wiki/theory/g1_tower/L13767_hypergeometric_pade_kummer_divisor_and_w1_w4_one_sided_headroom/_index|L13767]]
uses Corollary 2.1 across all Chebyshev-strengthened Padé bounds (Clauses
`(b)` and `(c)`) and Theorem 1 / Table 14 at $\ln X_0 = 20$ on 96 of the
182 rate rows in Clause `(c)` (arbitrary-orbit growth $\mu = 1.4409$ and
simultaneous `W1`–`W4` linear floors);
[[../wiki/theory/g1_tower/L13768_two_hop_differencing_wall_bridge_through_three_fifths/_index|L13768]]
uses Corollary 2.1 (paired only with Schoenfeld 1976 Theorem 6\*) in Clause
`(c)` to bridge the two-hop clearance wall through $c_* = 0.60$.
