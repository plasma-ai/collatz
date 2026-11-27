---
name: al_jammas_kolpakov_luo_2026_ternary_residue_mixing/corollary_1_2
title: 'Corollary 1.2: an arbitrary divergent target in natural density'
desc: |
  For every f : N -> (0, infinity) with f(N) -> infinity, the N with
  orbmin(N) < f(N) have natural density one, hence logarithmic density one:
  Tao's Theorem 1.3 in natural density, with no time bound. Mazur's
  natural-density theorem states the same conclusion with a clock.
tags: []
sources:
- Humam al-Jammas, Alexander Kolpakov, Luo Yi Den, Ternary Residue Mixing
  and Natural Density Descent for the Collatz Map, HAL preprint
  hal-05716421, version 1, Corollary 1.2 and its proof.
created: 2026-11-25T05:15:13Z
updated: 2026-11-25T14:39:13Z
---

# Corollary 1.2: an arbitrary divergent target in natural density

[[al_jammas_kolpakov_luo_2026_ternary_residue_mixing/_index|Source digest]]

***

## Statement

With Col and orbmin as in
[[al_jammas_kolpakov_luo_2026_ternary_residue_mixing/theorem_1_1|Theorem 1.1]]
and d(E) the natural density of E where the limit exists: if
f : ℕ → (0, ∞) satisfies f(N) → ∞, then

    d{N ∈ ℕ : orbmin(N) < f(N)} = 1,

and consequently this set also has logarithmic density one (Corollary 1.2,
page 3). The inequality is strict, the hypothesis asks only that f tend to
infinity, and the density-one set may depend on f.

## Scope

Natural density one implies logarithmic density one, and the restriction to
positive f costs nothing, since a divergent f is positive from some point on and
finitely many starts do not change a density; so the corollary implies
[[tao_2019_almost_all_orbits/theorem_1_3|Tao's Theorem 1.3]].
[[mazur_2026_natural_density_log_time/theorem_1_1|Mazur's Theorem 1.1]] (ii)
states the same conclusion for every f : ℕ → ℝ tending to infinity, with a
witness within C_Coll log N < 436 log N ordinary steps, so it implies this
corollary; the corollary carries no time bound.
[[allikvere_2026_almost_bounded_natural_density/theorem_1_2|Allikvere's Theorem
1.2]], in a Zenodo preprint of July 13, 2026 that the paper does not cite,
states the same conclusion for every real f tending to infinity, and each
statement implies the other;
[[allikvere_2026_almost_bounded_natural_density/corollary_1_4|its Corollary
1.4]] (version 2, July 22, 2026) adds a witness within fewer than 12 ln N
ordinary steps for large N, so it implies this corollary. This is descent below
a threshold tending to infinity, not arrival at 1, and it concerns no single
orbit.

## Proof and read status

For fixed M, f(N) > 2M for all large N, so apart from finitely many N the set
{N : orbmin(N) ≥ f(N)} lies inside {N : orbmin(N) > 2M}, whose upper density
Theorem 1.1 bounds by C_A (log M)^{−A} + C_A M^{−c′}; letting M → ∞ gives
upper density zero, and partial summation passes from natural to
logarithmic density (page 3). Read on the page image; the paper derives the
corollary from Theorem 1.1, whose proof is not verified here. Claims checked
against the print.

## Corpus use

No corpus page consumes this corollary.
