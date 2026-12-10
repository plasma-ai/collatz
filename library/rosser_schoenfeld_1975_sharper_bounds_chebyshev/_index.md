---
name: rosser_schoenfeld_1975_sharper_bounds_chebyshev
title: "Rosser–Schoenfeld (1975): Sharper bounds for the Chebyshev functions theta(x) and psi(x)"
desc: |
  Explicit bounds for Chebyshev's functions theta(x) and psi(x), including
  Theorem 6 / eq. (5.2): theta(x) >= 0.998 x for all x >= 487,381.
  Citation-only record; no file of this source is held.
tags: []
sources: []
license: reserved
created: 2026-12-10T07:15:48Z
updated: 2026-12-10T07:15:48Z
---

# Rosser–Schoenfeld (1975): Sharper bounds for the Chebyshev functions theta(x) and psi(x)

[[_index|..]]

[[rosser_schoenfeld_1975_sharper_bounds_chebyshev/theorem_6|theorem_6]]: Theorem 6 / eq. (5.2): explicit lower bound theta(x) >= 0.998 x = (499/500) x for all x >= 487,381. Statement cross-checked against BKLNW (2021) Table 1 and exact prime-sieve boundary check; proof not verified here.

***

## Source

J. Barkley Rosser and Lowell Schoenfeld, *Sharper bounds for the Chebyshev
functions $\theta(x)$ and $\psi(x)$*, *Mathematics of Computation* **29**
(1975), no. 129, 243–269,
[AMS journal record](https://www.ams.org/journals/mcom/1975-29-129/S0025-5718-1975-0457373-7/S0025-5718-1975-0457373-7.pdf).

The journal prints American Mathematical Society copyright; terms are recorded
as `reserved` (checked on 2026-12-10). No file of this source is held: no
license on record permits its redistribution, and the card cites the journal
edition named above.

## Digest and reading status

**Read status: claims checked; proof not verified.** The Theorem 6 / eq. (5.2)
constant and threshold ($m_0 = 0.002$, $X_0 = 487{,}381$) were cross-checked
against Table 1 (p. 3) of
[[broadbent_kadiri_lumley_ng_wilk_2021_explicit_bounds_theta/_index|Broadbent–Kadiri–Lumley–Ng–Wilk (2021)]]
and confirmed sharp at the boundary by an exact prime sieve in 256-bit ball
arithmetic ($\vartheta(487{,}380)/487{,}380 = 0.9979999424... < 0.998 <
0.9980247665... = \vartheta(487{,}381)/487{,}381$, with $487{,}381$ prime).
The published proof of Theorem 6 is not verified here.

## Extracted result

- [[rosser_schoenfeld_1975_sharper_bounds_chebyshev/theorem_6|Theorem 6]]: explicit lower bound $\vartheta(x) \ge 0.998\,x$ for all $x \ge 487{,}381$.

## Use

Consumed solely in Clause `(b)` (Chebyshev Triple B) of
[[../wiki/theory/g1_tower/L13767_hypergeometric_pade_kummer_divisor_and_w1_w4_one_sided_headroom/_index|L13767]]
for Kummer prime cells whose upper endpoint falls in
$[487{,}381, 1{,}155{,}901)$ at scale $N_0 = 6.25 \times 10^7$ (the $77$-cell
analytic divisor $\sigma_{\mathrm{new}} > 0.32866$ and all three single-hop
headroom rows). It is not consumed by `L13767(c)` or by
[[../wiki/theory/g1_tower/L13768_two_hop_differencing_wall_bridge_through_three_fifths/_index|L13768]].
