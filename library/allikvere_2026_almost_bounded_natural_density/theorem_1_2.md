---
name: allikvere_2026_almost_bounded_natural_density/theorem_1_2
title: 'Theorem 1.2: almost bounded values in natural density'
desc: |
  For every f : N+1 -> R with f(N) -> infinity, Col_min(N) < f(N) for all N
  outside a set of natural density zero: Tao's Theorem 1.3 with natural in
  place of logarithmic density, with no time bound. It reads the same in
  versions 1 and 2. Mazur's Theorem 1.1 (ii) and Corollary 1.4 imply it.
tags: []
sources:
- Jaan Allikvere, Almost all Collatz orbits attain almost bounded values in
  natural density, Zenodo preprint, version 1 (July 13, 2026) and version 2
  (July 22, 2026), Theorem 1.2 and Section 7.
created: 2026-11-25T08:35:25Z
updated: 2026-11-25T09:17:38Z
---

# Theorem 1.2: almost bounded values in natural density

[[allikvere_2026_almost_bounded_natural_density/_index|Source digest]]

***

## Statement

Let Col(N) = 3N + 1 for odd N and N/2 for even N on ℕ + 1, the positive
integers, and let Col_min(N) = inf_{n∈ℕ} Col^n(N); since ℕ + 1 is the
positive integers, ℕ contains 0 and the infimum includes the start
(page 1). If f : ℕ + 1 → ℝ satisfies lim_{N→∞} f(N) = +∞, then
Col_min(N) < f(N) for almost all N in the sense of natural density:

    lim_{x→∞} (1/x) #{N ≤ x : Col_min(N) < f(N)} = 1

(Theorem 1.2, the paper's main theorem, page 1 of version 1 and of version
2, where it reads the same). The function is arbitrary subject to its
limit, the inequality is strict, the density-one set may depend on f, and
the statement bounds no time at which the orbit attains the value. The
paper calls it an ensemble statement that says nothing about individual
orbits (Section 1.2, page 3 of both versions).

## Scope

[[tao_2019_almost_all_orbits/theorem_1_3|Tao's Theorem 1.3]] states the
same conclusion for the same class of f in logarithmic density. Natural
density one implies logarithmic density one, so Theorem 1.2 implies it, and
the paper presents Theorem 1.2 as the answer to the question of Tao's
Remark 1.16 whether logarithmic density can be replaced by natural density
(page 1).
[[al_jammas_kolpakov_luo_2026_ternary_residue_mixing/corollary_1_2|Al-Jammas,
Kolpakov and Luo's Corollary 1.2]] states the same conclusion for
f : ℕ → (0, ∞); each statement implies the other, since a real f tending to
infinity is positive from some point on and finitely many N do not change a
density. [[nashida_2026_fixed_barrier_power_saving/corollary_1_2|Nashida's
Corollary 1.2]] (ii) states the same density-one conclusion.
[[mazur_2026_natural_density_log_time/theorem_1_1|Mazur's Theorem 1.1]]
(ii) gives the conclusion with a witness within C_Coll log N < 436 log N
ordinary steps, so it implies this theorem, as does
[[allikvere_2026_almost_bounded_natural_density/corollary_1_4|Corollary
1.4]] of version 2, with fewer than 12 ln N ordinary steps for large N;
this theorem gives neither clock. Descent below a threshold tending to
infinity is not arrival at 1.

## Proof and read status

Section 7 (version 1, pages 22–23) takes the stabilization estimate of
Theorem 6.1 for the uniform measure as the two inputs of Tao's Section 3
iteration and runs that iteration. A monotonicity step across scales and a
telescoping sum give, for N_0 ≥ 2 and x ≥ 2, that a uniform odd integer in
[x, x^α] has a Syracuse iterate at most N_0 with probability at least
1 − O((log N_0)^{−c}), display (25). The top window carries all but
O(x^{−0.0009}) of the uniform mass on the odd integers up to x, so the same
holds on [1, x] with the extra error O(x^{−0.0009}). Choosing the integer
N_0 just below the infimum of f over the odd N ≥ x^{1/α} gives the
statement for odd N, and the identity Col_min(N) = Syr_min(N/2^{ν_2(N)}),
applied on the classes ν_2(N) = a of density 2^{−a−1}, gives it for all N.
These steps were read on the page images and are not verified here;
Theorem 6.1 and the estimates of Sections 3–6 behind it were not read.
Claims checked against the print.

## Corpus use

No corpus page consumes this theorem.
