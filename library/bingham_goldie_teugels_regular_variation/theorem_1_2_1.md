---
name: bingham_goldie_teugels_regular_variation/theorem_1_2_1
title: "Theorem 1.2.1: the Uniform Convergence Theorem"
desc: |
  Theorem 1.2.1 (page 6), the Uniform Convergence Theorem: if l is
  slowly varying (positive, measurable on a neighborhood of infinity,
  l(lambda x)/l(x) -> 1 for every lambda > 0) then the convergence is
  uniform on each compact lambda-set in (0, infinity); Theorem 1.2.1B
  (page 8) is the Baire version.
tags: []
sources: []
created: 2026-09-09T20:49:41Z
updated: 2026-10-07T09:07:09Z
---

# Theorem 1.2.1: the Uniform Convergence Theorem

[[bingham_goldie_teugels_regular_variation/_index|Source digest]]

***

## Statement

Definition (§ 1.2, page 6). Let ℓ be a positive measurable function,
defined on some neighborhood [X, ∞) of infinity, and satisfying

    ℓ(λx)/ℓ(x) → 1    (x → ∞)    ∀λ > 0;    (1.2.1)

then ℓ is said to be *slowly varying* (in Karamata's sense). The
neighborhood [X, ∞) "is of little importance; we may (and often
shall) suppose ℓ defined on (0, ∞) — for instance, by taking
ℓ(x) ≡ ℓ(X) on (0, X)."

**Theorem 1.2.1** (Uniform Convergence Theorem, or UCT) (page 6). If
ℓ is slowly varying then

    ℓ(λx)/ℓ(x) → 1  (x → ∞), uniformly on each compact λ-set in (0, ∞).
                                                          (1.2.2)

The text adds: "It is actually *local uniformity* that is being proved
— uniformity in each compact subset of the set of λ."

Theorem 1.2.1B (page 8). If ℓ is Baire, then (1.2.1) implies (1.2.2).
(The book keeps measurability in the definition of slow variation and
calls Baire functions satisfying (1.2.1) "Baire slowly varying".)

## Proof and use

**Read status: claims checked; proof not read.** The definition, the
theorem and Theorem 1.2.1B were read on the page images of pages 6 and
8 of the held publisher preview (paperback edition, digital printing
2001). The book gives several proofs (pages 6–10: Delange's first proof
by dominated convergence, a qualitative second proof through Theorem
1.1.1, and indirect proofs), attributing the theorem to Karamata (1930)
in the continuous case and Korevaar et al. (1949) in the measurable
case; none was verified here.

Use.
[[../wiki/theory/g2_divergence/L585_regular_variation_capacity_package/_index|L585]]
(clause 2a) and
[[../wiki/theory/g2_divergence/L585_regular_variation_capacity_package/_proof|its proof]]
apply the theorem to w(x) = x^{−ρ}L(x) with L positive and slowly
varying, "on a compact neighborhood of {2, 2/3}", to conclude
[w(2x) + w(y_x)]/w(x) → 2^{−ρ} + (3/2)^ρ with y_x/x → 2/3; the same
step stands on
[[../wiki/research/g2_divergence/ks_mass_closing_composite_l416/leads/ks_mass_duplication_tail/_index|ks_mass_duplication_tail]]
at tier 0, and the verification reports of L585 and
[[../wiki/theory/wall/foundations/L586_recorded_transport_pair_form/_index|L586]]
list the theorem as one of the two imported results. The compact λ-set
is what makes the ratio with the moving λ_x = y_x/x converge, which is
the point of citing the UCT rather than (1.2.1). Cautions: the print
requires ℓ positive and measurable (or Baire) on a neighborhood of
infinity, a function of a real variable; L585's weight is indexed by
integers, and the consumer pages do not say how L is extended to a
real variable or which sequence version is meant. The theorem gives
convergence, not a rate.
