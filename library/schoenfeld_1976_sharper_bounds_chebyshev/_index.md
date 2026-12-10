---
name: schoenfeld_1976_sharper_bounds_chebyshev
title: "Schoenfeld (1976): Sharper bounds for the Chebyshev functions theta(x) and psi(x). II"
desc: |
  Explicit sharpened bounds for Chebyshev's functions theta(x) and psi(x),
  including Theorem 6* / eq. (5.2*) (p. 356): theta(x) >= 0.998697 x for all
  x >= 1,155,901. Citation-only record; no file of this source is held.
tags: []
sources: []
license: reserved
created: 2026-12-10T07:15:48Z
updated: 2026-12-10T07:15:48Z
---

# Schoenfeld (1976): Sharper bounds for the Chebyshev functions theta(x) and psi(x). II

[[_index|..]]

[[schoenfeld_1976_sharper_bounds_chebyshev/theorem_6_star|theorem_6_star]]: Theorem 6* / eq. (5.2*) (p. 356): explicit lower bound theta(x) >= 0.998697 x = (998697/10^6) x for all x >= 1,155,901. Statement cross-checked against BKLNW (2021) Table 1 and exact prime-sieve boundary check; proof not verified here.

***

## Source

Lowell Schoenfeld, *Sharper bounds for the Chebyshev functions $\theta(x)$
and $\psi(x)$. II*, *Mathematics of Computation* **30** (1976), no. 134,
337–360,
[AMS journal record](https://www.ams.org/mcom/1976-30-134/S0025-5718-1976-0457374-X/S0025-5718-1976-0457374-X.pdf).

The journal prints American Mathematical Society copyright; terms are recorded
as `reserved` (checked on 2026-12-10). No file of this source is held: no
license on record permits its redistribution, and the card cites the journal
edition named above.

## Digest and reading status

**Read status: claims checked; proof not verified.** The Theorem 6\* /
eq. (5.2\*) constant and threshold ($m_0 = 0.001303$, $X_0 = 1{,}155{,}901$,
p. 356) were cross-checked against Table 1 (p. 3) of
[[broadbent_kadiri_lumley_ng_wilk_2021_explicit_bounds_theta/_index|Broadbent–Kadiri–Lumley–Ng–Wilk (2021)]]
and confirmed sharp at the boundary by an exact prime sieve in 256-bit ball
arithmetic ($\vartheta(1{,}155{,}900)/1{,}155{,}900 = 0.9986960058... <
0.998697 < 0.9987072193... = \vartheta(1{,}155{,}901)/1{,}155{,}901$, with
$1{,}155{,}901$ prime). The published proof of Theorem 6\* is not verified
here.

## Extracted result

- [[schoenfeld_1976_sharper_bounds_chebyshev/theorem_6_star|Theorem 6*]]: explicit lower bound $\vartheta(x) \ge 0.998697\,x$ for all $x \ge 1{,}155{,}901$.

## Use

Consumed in every Chebyshev-conditional Padé Kummer prime-cell bound in the
`G1` tower:
[[../wiki/theory/g1_tower/L13767_hypergeometric_pade_kummer_divisor_and_w1_w4_one_sided_headroom/_index|L13767]]
uses Theorem 6\* across Clauses `(b)` (Triple B, 32–38 cells per single-hop
row and the $77$-cell analytic divisor) and `(c)` (Triple A, 5,026 of the
5,122 Kummer cells across the 182 rate rows);
[[../wiki/theory/g1_tower/L13768_two_hop_differencing_wall_bridge_through_three_fifths/_index|L13768]]
uses Theorem 6\* (paired solely with BKLNW 2021 Corollary 2.1, without
Rosser–Schoenfeld 1975) in Clause `(c)` to cross the two-hop clearance wall
at $c_* = 0.60$.
