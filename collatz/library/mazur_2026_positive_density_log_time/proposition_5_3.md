---
name: library/mazur_2026_positive_density_log_time/proposition_5_3
title: 'Proposition 5.3: removal of the residue weight with both restrictions retained'
desc: |
  A comparison of fixed coarse and growing ternary moduli turns positive
  residue-weighted terminal mass into positive history mass while retaining
  central and terminal-depth predicates in the useful term.
tags: []
sources:
- Lech Mazur, Explicit Positive-Density Collatz Convergence in Logarithmic Time,
  version 2, Section 5, Proposition 5.3.
created: 2026-09-06T22:00:00Z
updated: 2026-09-06T22:00:00Z
---

# Proposition 5.3: removal of the residue weight with both restrictions retained

[[library/mazur_2026_positive_density_log_time/_index|Source digest]]

***

## Objects and statement

Fix the seed `M` and the central histories of
[[library/mazur_2026_positive_density_log_time/proposition_4_2|Proposition 4.2]],
with `P = M` and `k_n = floor(b_n/4)`. Use the barrier `H_(b,u)`, shift
radius `r_b`, and terminal first-crossing construction of Sections 3 and 5.
For every generation-`n` endpoint `R`, a common admissible scale `X` belongs to

    (L_b(R), U_b(R)],
    L_b(R) = 4^b R / (4 · 2^(r_b) · 3^b),
    U_b(R) = 2^(2r_b) L_b(R),    b = b_n.

The terminal shift is the least `u` such that `2^u L_b(R) >= X`. Its
word length `s` must additionally satisfy equation (5.2),

    2s <= H_(b,u)(s) + floor(b/8).

Let `M_(n,X)` be the terminal sum with overshoot cap `K_n`, weighted by
both the original history weight and `rho_(k_n)` at the source. It retains
every earlier central restriction and this terminal depth restriction.

Let `U_(n,X)` use terminal overshoot cap **1**, with both of those predicates
still retained, but without the factor `rho_(k_n)`. It still uses the
original weights `3^d 2^(-A)` and is **not a count**. It permits nonunit
terminal sources as well as unit sources.

For a constant `C2 >= 0` from the exponent-2 mixing estimate, whenever
`M_(n,X) > 0`, `1 <= m <= k_n`, and `n` is sufficiently large,

    M_(n,X) <= (8/9) 3^m U_(n,X) + 44 P C2 / m^2.

Proposition 5.2 supplies `a > 0` with `M_(n,X) >= a` uniformly for all
large generations and their common admissible scales. Choose a **fixed**
integer `m >= 1` with `m^2 >= 88 P C2/a`. For every sufficiently large `n`,

    U_(n,X) >= eta,    eta = 9a/(16 · 3^m) > 0.

Neither `m` nor `eta` is chosen afresh for the external scale `X`.

## Proof interface and reading status

**Read status: claims checked; proof not independently verified here.** The
definitions, quantifiers, and factors are from pages 6-7 of the
[version 2 paper](https://www.proofatlas.ai/papers/positive-density-log-time-collatz/Mazur_Explicit_Positive_Density_Collatz_Convergence_in_Logarithmic_Time_v2.pdf).

The argument reduces the final valuation by even amounts, leaving overshoot
0 or 1. This preserves the earlier history and the terminal length. The
unreduced sources have the affine form `4^j x + (4^j-1)/3`, with relative
weights `4^(-j)`. A coarse residue-density bound controls the useful sum, and
mixing controls the error on the full residue group.

The central mask and terminal-depth mask remain in the coarse sum. They are
dropped only when bounding a nonnegative error. Consequently the conclusion
still concerns the same short histories needed by
[[library/mazur_2026_positive_density_log_time/lemma_7_3|the time estimate]].
The proof also establishes that the residue modulus fits below the physical
scale before applying a residue census; neither independence of an actual
orbit nor unrestricted typicality is assumed.
