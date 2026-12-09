---
name: theory/g2_divergence/L13598_wtm_mahler_and_q2_difference_obstruction
desc: |
  Structural obstruction for the Thue-Morse perturbed ramp auxiliary
  series F(Q, z) = sum e_n Q^(n^2) z^n and S(Q, z) = Theta(Q, z) - 2
  F(Q, z): exact decoupling S = S o T_1 - Q z (S o T_2), non-commuting
  {T_1, T_2}-orbit of infinite dimension over Q(Q, z) for both S and F,
  and nonexistence of any nontrivial linear Q^2-difference equation over
  Q(Q, z) for S or F. Completely self-contained with zero dependencies.
tags: []
sources: []
id: L13598
statement: |
  Let e_n = s_2(n) mod 2 be the Thue-Morse parity of the binary digit sum
  of n >= 0, and define formal power series in Q and z over Z:
  Theta(Q, z) = sum_(n >= 0) Q^(n^2) z^n,
  F(Q, z) = sum_(n >= 0) e_n Q^(n^2) z^n, and
  S(Q, z) = Theta(Q, z) - 2 F(Q, z) = sum_(n >= 0) (-1)^(e_n) Q^(n^2) z^n.
  Define the monomial endomorphisms T_1(Q, z) = (Q^4, z^2) and
  T_2(Q, z) = (Q^4, Q^4 z^2).
  (a) EXACT DECOUPLING AND H-FOLD NON-COMMUTING ITERATION: S(Q, z)
  satisfies S(Q, z) = S(Q^4, z^2) - Q z S(Q^4, Q^4 z^2), and for every
  integer h >= 1,
  S(Q, z) = sum_(r = 0)^(2^h - 1) (-1)^(e_r) Q^(r^2) z^r
  S(Q^(4^h), Q^(2^(h+1) r) z^(2^h)).
  The 2^h length-h compositions in {T_1, T_2} are pairwise distinct
  (T_1 o T_2(Q, z) = (Q^16, Q^8 z^4) != (Q^16, Q^16 z^4) = T_2 o T_1(Q, z))
  and biject onto {(Q^(4^h), Q^(2^(h+1) r) z^(2^h)) : 0 <= r < 2^h}.
  For q = 2/3, Q = q^2, and integer d >= 4, the w_tm run series
  Psi = (Theta(Q, 4 q^(2d)) - 1)/2 + q^d Theta(Q, 4 q^(2d+2)) +
  q^d (q - 1) F(Q, 4 q^(2d+2)) equals
  (Theta(Q, 4 q^(2d)) - 1)/2 + ((q + 1)/2) q^d Theta(Q, 4 q^(2d+2)) -
  ((q - 1)/2) q^d S(Q, 4 q^(2d+2)).
  (b) INFINITE-DIMENSIONAL MAHLER ORBIT: for every h >= 1, the 2^h
  iterates f_(h,r)(Q, z) = S(Q^(4^h), Q^(2^(h+1) r) z^(2^h))
  (0 <= r < 2^h) are linearly independent over Q(Q, z). Hence the
  Q(Q, z)-vector spaces spanned by the {T_1, T_2}-orbit of S(Q, z) and
  by the {T_1, T_2}-orbit of F(Q, z) are both infinite-dimensional over
  Q(Q, z).
  (c) NONEXISTENCE OF LINEAR Q^2-DIFFERENCE EQUATIONS: neither S(Q, z)
  nor F(Q, z) satisfies any nontrivial linear Q^2-difference equation
  sum_(j = 0)^D A_j(Q, z) H(Q, Q^(2j) z) = B(Q, z) with A_j, B in Q(Q, z)
  not all A_j = 0. [map: formal power series in Q and z]
status: proved
tier: 0
depends_on: []
created: 2026-12-07T09:15:13Z
updated: 2026-12-09T08:08:24Z
---

# theory/g2_divergence/L13598_wtm_mahler_and_q2_difference_obstruction

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13598_wtm_mahler_and_q2_difference_obstruction/_proof|_proof]]: Self-contained proof of L13598: decoupling S = Theta - 2 F, non-commuting
h-fold iteration bijection, Q-adic valuation separation proving infinite
Q(Q, z)-dimension of the {T_1, T_2}-orbits of S and F, and Thue-Morse
aperiodicity ruling out any linear Q^2-difference equation for S or F.

[[theory/g2_divergence/L13598_wtm_mahler_and_q2_difference_obstruction/evidence/_index|evidence/]]: Exact integer and rational checks for L13598: h-fold decoupling of S,
non-commuting {T_1, T_2}^h bijection, F-to-S orbit span and Theta
elimination identities, w_tm run-series Psi decoupling, valuation
separation injectivity, and Thue-Morse aperiodicity for P = 1..200.

***

**Exact decoupling of the `w_tm` auxiliary series into `S = Theta - 2 F`,
proof that the non-commuting `{T_1, T_2}`-orbits of both `S` and `F` are
infinite-dimensional over `Q(Q, z)`, and proof that neither `S` nor `F`
satisfies any nontrivial linear `Q^2`-difference equation over `Q(Q, z)`.**

## Statement

Let `e_n = s_2(n) mod 2` be the Thue-Morse sequence, and define
`Theta(Q, z) = sum_(n >= 0) Q^(n^2) z^n`,
`F(Q, z) = sum_(n >= 0) e_n Q^(n^2) z^n`,
`S(Q, z) = Theta(Q, z) - 2 F(Q, z) = sum_(n >= 0) (-1)^(e_n) Q^(n^2) z^n`,
`T_1(Q, z) = (Q^4, z^2)`, and `T_2(Q, z) = (Q^4, Q^4 z^2)`.

- **(a) Exact decoupling and `h`-fold non-commuting iteration.**
  `S(Q, z) = S(Q^4, z^2) - Q z S(Q^4, Q^4 z^2)`, and for every `h >= 1`,
  `S(Q, z) = sum_(r = 0)^(2^h - 1) (-1)^(e_r) Q^(r^2) z^r S(Q^(4^h), Q^(2^(h+1) r) z^(2^h))`.
  The `2^h` length-`h` compositions in `{T_1, T_2}` are pairwise distinct
  (`T_1 o T_2 != T_2 o T_1`) and biject onto
  `{(Q^(4^h), Q^(2^(h+1) r) z^(2^h)) : 0 <= r < 2^h}`. At `q = 2/3`,
  `Q = q^2`, and integer `d >= 4`, the `w_tm` run series satisfies
  `Psi = (Theta(Q, 4 q^(2d)) - 1)/2 + ((q + 1)/2) q^d Theta(Q, 4 q^(2d+2)) - ((q - 1)/2) q^d S(Q, 4 q^(2d+2))`.
- **(b) Infinite-dimensional Mahler orbit.** For every `h >= 1`, the
  `2^h` depth-`h` iterates
  `f_(h,r)(Q, z) = S(Q^(4^h), Q^(2^(h+1) r) z^(2^h))` (`0 <= r < 2^h`)
  are linearly independent over `Q(Q, z)`. Hence the `{T_1, T_2}`-orbits
  of both `S(Q, z)` and `F(Q, z)` span infinite-dimensional vector spaces
  over `Q(Q, z)`.
- **(c) Nonexistence of linear `Q^2`-difference equations.** Neither
  `S(Q, z)` nor `F(Q, z)` satisfies any nontrivial linear
  `Q^2`-difference equation
  `sum_(j = 0)^D A_j(Q, z) H(Q, Q^(2j) z) = B(Q, z)` with
  `A_j, B in Q(Q, z)` not all `A_j = 0`.

The complete self-contained proof is on [the proof page](_proof.md).

## What it says

In the surviving-class investigation of the Thue-Morse perturbed ramp
`w_tm` (`d_i = d + i + e_i`, `g_i = 1`, `d >= 4`) on
[[research/g2_divergence/growth_ceiling_l984/surviving_class|the surviving-class page]]
and
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/run_series/charged_modules/positive_prices/auxiliary_series|the auxiliary-series page]],
the run series `Psi` reduces to the two-variable system (6) for `F(Q, z)`
and `Theta(Q, z)`. This card settles the algebraic status of that system
at the formal-series level:

- Passing from `F` to `S = Theta - 2 F` cleanly decouples the system,
  but the two substitution maps `T_1(Q, z) = (Q^4, z^2)` and
  `T_2(Q, z) = (Q^4, Q^4 z^2)` do not commute, and their `2^h` iterates
  at depth `h` remain linearly independent over `Q(Q, z)` for every `h >= 1`.
  No finite-rank Mahler system over `Q(Q, z)` closes on `S` or `F`.
- Equally, Thue-Morse aperiodicity blocks any linear `Q^2`-difference
  equation over `Q(Q, z)` for `S` or `F`, preventing direct reduction to
  Tschakaloff-Pade or Rochev `q`-difference irrationality machinery at
  the bivariate series level.

## Standing

**Proved, tier 0.** Completely self-contained with zero corpus
dependencies (`depends_on: []`).

## Scope

This claim is a structural obstruction for finite-rank Mahler systems
and linear `Q^2`-difference equations over `Q(Q, z)` for the bivariate
series `S(Q, z)` and `F(Q, z)`. It does not resolve whether the
specialized real value `Psi` of `w_tm` at `Q = 4/9` is rational or
irrational, and does not decide whether `w_tm` is realized by a positive
integer orbit.

## Evidence

[The evidence script](evidence/main.py) runs exact integer and rational
checks (zero floating point) on: the `h`-fold decoupling identity for
`h = 1..4` through `z`-degree `127` (`63` under `--quick`), exact
non-commutation and bijection of `{T_1, T_2}^h` for `h = 1..5`
(`h = 1..4` under `--quick`), exact identity
`Q z (S o T_2) = F - F o T_1 - Q z (F o T_2)` and
`(Q z sigma - 1)(Theta) = -1`, exact `Psi` decoupling for `d in {4, 6, 8}`,
injectivity of `(r, j) -> 2^h j - r`, and non-periodicity of the
Thue-Morse sequence for all periods `P = 1..200` (`P = 1..50` under
`--quick`).

## Roadmap

- [ ] Independent adversarial verification under `docs/verification.md` for tier-1 promotion (zero-import).
- [ ] Resolve irrationality of the specialized value `Psi` of `w_tm` at `Q = 4/9` (and positive-integer non-realizability of `w_tm`) via methods beyond finite-rank Mahler or linear `Q^2`-difference systems.
