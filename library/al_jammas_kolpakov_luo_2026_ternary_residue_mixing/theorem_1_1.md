---
name: al_jammas_kolpakov_luo_2026_ternary_residue_mixing/theorem_1_1
title: 'Theorem 1.1: descent to a fixed target in natural density'
desc: |
  There is an absolute c' > 0 such that for every A > 0 the N with
  orbmin(N) > 2M have upper natural density at most
  C_A (log M)^(-A) + C_A M^(-c') for all sufficiently large M: for the fixed
  threshold N_0 = 2M, faster than every power of 1/log N_0. Untimed; the
  constants are existential.
tags: []
sources:
- Humam al-Jammas, Alexander Kolpakov, Luo Yi Den, Ternary Residue Mixing
  and Natural Density Descent for the Collatz Map, HAL preprint
  hal-05716421, version 1, Theorem 1.1, Theorem 8.1 and Section 8.
created: 2026-11-25T05:15:13Z
updated: 2026-11-25T14:39:13Z
---

# Theorem 1.1: descent to a fixed target in natural density

[[al_jammas_kolpakov_luo_2026_ternary_residue_mixing/_index|Source digest]]

***

## Statement

Let Col(N) = 3N + 1 for odd N and N/2 for even N (the corpus's C), let
orbmin(N) = min_{j≥0} Col^j(N), and for E ⊆ ℕ let
d̄(E) = limsup_{X→∞} #(E ∩ [1, X])/X be its upper natural density (page 2);
log is natural (page 4). There is an absolute constant c′ > 0 with the
following property: for every A > 0 there is a constant C_A < ∞ such that,
for all sufficiently large M,

    d̄{N ∈ ℕ : orbmin(N) > 2M} ≤ C_A (log M)^{−A} + C_A M^{−c′}    (1)

(Theorem 1.1, page 2). The threshold is 2M, twice M; the paper says the
factor 2 only eases the passage from odd integers to all integers, and that
what matters is that the right side tends to zero with M and that the density
is upper natural density (page 2).

The odd form is Theorem 8.1 (page 32): with E_M^odd the odd u ≥ 1 whose
Syracuse orbit Syr^j(u), Syr(u) = (3u + 1)/2^{ν_2(3u+1)}, stays above 2M for
every j ≥ 0, the upper density of E_M^odd among the odd integers is at most
the same right side, for all sufficiently large M.

## Scope

In terms of the fixed threshold N_0 = 2M, the bound is O_A((log N_0)^{−A})
for every A > 0, since M^{−c′} is smaller than every power of 1/log M: the
stated bound on the exceptional upper density decays faster than every power
of 1/log N_0.
[[mazur_2026_natural_density_log_time/theorem_1_2|Mazur's Theorem 1.2]]
bounds a larger event, the odd N ≤ x whose Syracuse orbit takes no value at
most N_0 within C_Syr log N steps, by C_d (log N_0)^{−d} x, for each
0 < d < 5/143 and every x ≥ 2. On the untimed event of Theorem 8.1, the
bound here is the stronger one; Mazur's holds at each finite x and with a
clock, and neither implies the other. The constants c′, C_A and the range of
M are existential, so (1) gives no estimate at any stated M, and it is a
statement about upper density, a limit in X, not a count at each X. The
paper gives no time at which the orbit comes below 2M (page 4).

## Proof and read status

Theorem 7.4 (page 31) bounds, uniformly in Y ≥ M, the probability that a
uniform odd integer in (Y, 2Y] has no Syracuse iterate at most 2M by the
right side of (1). Theorem 8.1 sums the dyadic intervals (X/2^{j+1}, X/2^j],
with O(log X) endpoint terms, and the proof of Theorem 1.1 (page 33) writes
N = 2^t u with u odd, notes that the ordinary orbit of N reaches u after t
halvings, bounds the first T terms of the sum over t by the odd density
times 1 − 2^{−T} and the rest by X/2^T, and lets X and then T tend to
infinity. These final steps were read on the page images and are not
verified here; Theorem 7.4 and the Fourier, mixing and transfer theorems
behind it were read for their statements only. Claims checked against the
print; proof not verified here.

## Corpus use

No corpus page consumes this theorem. A start that never reaches 1 has
orbmin(N) > 2M whenever every integer up to 2M is known to reach 1, but the
range of M in (1) and its constants are existential and that verified range
is finite, so no bound on the set of such starts follows.
