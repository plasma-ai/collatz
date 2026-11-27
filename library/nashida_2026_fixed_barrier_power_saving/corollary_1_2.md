---
name: nashida_2026_fixed_barrier_power_saving/corollary_1_2
title: 'Corollary 1.2: upper density, natural density one and the barrier X^θ'
desc: |
  From Theorem 1.1: the upper density of the starts whose ordinary orbit
  stays above N0 is at most K N0^(-c'); for every f tending to infinity the
  N with Col_min(N) < f(N) have natural density one; and at most
  2^(c') K X^(1 - θc') starts up to X stay above X^θ.
tags: []
sources:
- Hiroyuki Nashida, A power-saving bound, uniform in the endpoint, for Collatz
  orbits that stay above a fixed barrier, revision r8, Corollary 1.2 and its
  Lean correspondence note.
created: 2026-11-25T05:12:37Z
updated: 2026-11-25T09:21:16Z
---

# Corollary 1.2: upper density, natural density one and the barrier X^θ

[[nashida_2026_fixed_barrier_power_saving/_index|Source digest]]

***

## Statement

Conventions and the constants K and c' as on
[[nashida_2026_fixed_barrier_power_saving/theorem_1_1|the Theorem 1.1
page]]: col is the ordinary map, Col_min(N) the least value of its orbit
from N, the start included, and E(X, N_0) = #{1 ≤ N ≤ X : Col_min(N) > N_0}.

**Corollary 1.2** (page 2).

- (i) lim sup_{X→∞} E(X, N_0)/X ≤ K N_0^{−c'} for every N_0 ≥ 1.
- (ii) If f(N) → ∞, then {N : Col_min(N) < f(N)} has natural density 1.
- (iii) For every θ in (0, 1] and every X ≥ 1,
  #{1 ≤ N ≤ X : Col_min(N) > X^θ} ≤ 2^{c'} K X^{1 − θc'}.

The proof on page 2 is short: (i) is immediate from Theorem 1.1; (iii)
takes N_0 = ⌊X^θ⌋ ≥ X^θ/2; for (ii), every N with f(N) > N_0 and
Col_min(N) ≥ f(N) has Col_min(N) > N_0, so for each N_0 the complement has
upper density at most K N_0^{−c'}, and N_0 → ∞.

**Formal forms** (page 2 and the repository's README).
`Collatz.nd_collatz_corollaries` states Theorem 1.1 together with (i) and
(iii) for one constant K > 0 and the exponent c': (i) as boundedness of the
ratio E(X, N_0)/X over natural X with lim sup at most K N_0^{−c'}, and
(iii) for every θ > 0 and every real X ≥ 1, counting 1 ≤ N ≤ ⌊X⌋, which
contains the printed range. `Collatz.nd_density_one` states (ii) for
f : ℕ → ℝ tending to infinity, as convergence to 1 of the proportion of
1 ≤ N ≤ X having some m with col^m(N) < f(N), which
`Collatz.colMin_lt_iff` identifies with Col_min(N) < f(N).

## Scope

Statement (ii) is the natural-density form of
[[tao_2019_almost_all_orbits/theorem_1_3|Tao's Theorem 1.3]], with no time
bound on the descent. [[mazur_2026_natural_density_log_time/theorem_1_1|Mazur's
Theorem 1.1]] (ii) claims the same density-one conclusion with the clock
C_Coll log N, so (ii) adds nothing to it as a statement; what is new is the
rate of (i) and (iii), a power of N_0, against the power of log N_0 of
[[mazur_2026_natural_density_log_time/theorem_1_2|Mazur's Theorem 1.2]] for
its timed set of odd starts. None of the three statements says anything about a
single orbit, and density zero is not emptiness (Remark 1.3).

## Proof and read status

**Read status: claims checked; proof not verified here.** The three
statements and the proof were read clause by clause on the page image of
page 2, and the formal forms were compared with the statements in the
repository's README and its 2026-09-27 log at tag r8, as
[[nashida_2026_fixed_barrier_power_saving/formalization|the formalization
page]] records. The corollary inherits every limit of Theorem 1.1, the
ineffective K included.

## Corpus use

No corpus page consumes the corollary;
[[../wiki/problems/collatz/collatz_conjecture/claims/2026_09_27_nashida|the
claim page on the Collatz conjecture]] records it with Theorem 1.1.
