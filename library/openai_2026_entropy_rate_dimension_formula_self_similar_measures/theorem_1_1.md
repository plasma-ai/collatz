---
name: openai_2026_entropy_rate_dimension_formula_self_similar_measures/theorem_1_1
title: "Theorem 1.1: the entropy-rate dimension formula"
desc: |
  For every finite indexed family of real affine contractions with signed,
  possibly unequal ratios and every strictly positive weight vector, the
  self-similar measure has Hausdorff dimension min{1, h_RW/chi}; exact
  overlaps and repeated generators allowed, no separation hypothesis.
  Claims checked; proof not verified; archimedean, no effective scale bound.
tags: []
sources: []
created: 2026-10-06T00:00:00Z
updated: 2026-10-07T06:54:40Z
---

# Theorem 1.1: the entropy-rate dimension formula

[[openai_2026_entropy_rate_dimension_formula_self_similar_measures/_index|Source digest]]

***

## Conventions and statement

Let Λ be a finite nonempty alphabet and Φ = (φ_i)_{i∈Λ} an indexed family of
real affine maps φ_i(x) = r_i x + t_i with t_i ∈ R and 0 < |r_i| < 1; the
ratios may be negative and unequal, and distinct symbols may name the same
map. Let p = (p_i)_{i∈Λ} be a probability vector with every p_i > 0. The
self-similar measure μ_{Φ,p} is the unique Borel probability measure on R
with μ = Σ_i p_i (φ_i)_* μ, equivalently the law of the coding limit
lim_n φ_{I_1} ∘ ⋯ ∘ φ_{I_n}(0) for independent symbols I_j with law p.

Write G_n = φ_{I_1} ∘ ⋯ ∘ φ_{I_n} for the random composed affine map and
H for Shannon entropy to base two. The random-walk entropy rate is
h_RW(Φ, p) = lim_{n→∞} H(G_n)/n = inf_{n≥1} H(G_n)/n, a limit that exists by
subadditivity and satisfies 0 ≤ h_RW ≤ H(p); it counts distinct maps, so
two words defining the same affine map contribute one atom. The Lyapunov
exponent is χ(Φ, p) = −Σ_i p_i log|r_i| > 0. The Hausdorff dimension of a
measure is dim_H ν = inf{dim_H E : E ⊂ R Borel, ν(E) > 0}; the source notes
that μ_{Φ,p} is exact dimensional (Feng–Hu), so this agrees with
inf{dim_H E : ν(E) = 1} and with the almost-sure local dimension.

An exact overlap is an equality φ_u = φ_v of complete affine maps, signed
slope and translation both equal, for two distinct words u ≠ v of the same
length; by the source's Lemma 6.1 an equality between words of different
lengths produces one of equal length. No hypothesis excludes overlaps.

**Theorem 1.1.** For every finite nonempty indexed family φ_i(x) = r_i x + t_i
on R with 0 < |r_i| < 1 and every strictly positive probability vector p,

  dim_H μ_{Φ,p} = min{1, h_RW(Φ, p)/χ(Φ, p)}.

No separation assumption is required; exact overlaps and repeated
generators are allowed, and the critical and supercritical cases h_RW = χ
and h_RW > χ are included. The theorem asserts dimension only; it makes no
assertion of absolute continuity.

Specializations recorded in the source's Section 6: without exact overlaps
h_RW = H(p) and dim_H μ = min{1, H(p)/χ} (Corollary 6.2); the attractor then
has dim_H K_Φ = min{1, s_*}, where Σ_i |r_i|^{s_*} = 1 (Corollary 6.3); for
m ≥ 2 maps x ↦ λx + t_i with a common ratio λ ∈ (0, 1) and no exact
overlaps, dim_H μ = min{1, H(p)/log(1/λ)} (Corollary 6.4).

## Proof and role

**Read status: claims checked; proof not verified.** The statement, the
definitions of h_RW, χ and dim_H and the exact-overlap convention were read
clause by clause on the page images of the held PDF: Section 1, Theorem 1.1,
page 2, with displays (1.1)–(1.4) on pages 2 and 4, and Section 6,
pages 19–20. The source is an unrefereed release preprint.

Proof pointer. The upper bound is the covering argument of Section 1.2
(page 4). The lower bound (Sections 2–5, pages 5–19) argues by
contradiction from d < 1 and dχ < h: uniform nonsaturation (Lemma 2.3)
gives a one-bit entropy deficit δ > 0 at every scale; the finite-law pair
bound (Lemma 3.2, with an admissible constant C_k = 60000 k^4 independent
of the smallest separation) converts the deficit of a conditional coding
law into fair-pair mass in finite bands of dyadic scales (Proposition 4.2);
and disjoint windows of two-point gain (Lemma 2.4, Lemmas 5.1–5.2) sum to
a total that exceeds the bounded gain available, a contradiction. None of
these steps is verified here. The deficit δ exists by contradiction and
has no explicit value, and the band endpoints have no asserted effective
bound (page 20), so the proof yields no quantitative scale information.

Role. Prospective only: no corpus claim or research page consumes this
theorem, and the
[[openai_2026_entropy_rate_dimension_formula_self_similar_measures/_index|source digest]]
names the pages it could serve with the transfer gap stated there. The
statement is archimedean and dimension-theoretic; the corpus's self-similar
objects are 2-adic or 3-adic, and its kills need explicit constants, so any
use begins with an archimedean model and an explicit bridge, neither of
which this page supplies.
