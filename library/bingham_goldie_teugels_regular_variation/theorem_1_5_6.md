---
name: bingham_goldie_teugels_regular_variation/theorem_1_5_6
title: "Theorem 1.5.6: Potter's Theorem"
desc: |
  Theorem 1.5.6 (page 25), Potter's Theorem: two-sided ratio bounds
  l(y)/l(x) <= A max{(y/x)^delta, (y/x)^{-delta}} for x, y >= X(A, delta)
  when l is slowly varying (i), globally under local boundedness (ii), and
  f(y)/f(x) <= A max{(y/x)^{rho+delta}, (y/x)^{rho-delta}} for f
  regularly varying of index rho (iii). The corpus's eventual lower bound
  l(x) >= C x^{-delta} is the y = X case of (i).
tags: []
sources: []
created: 2026-09-09T20:49:41Z
updated: 2026-10-07T19:22:33Z
---

# Theorem 1.5.6: Potter's Theorem

[[bingham_goldie_teugels_regular_variation/_index|Source digest]]

***

## Statement

Setting. ℓ is slowly varying in the sense of § 1.2 (page 6): positive,
measurable on a neighborhood of infinity, with ℓ(λx)/ℓ(x) → 1 for
every λ > 0 (see
[[bingham_goldie_teugels_regular_variation/theorem_1_2_1|Theorem 1.2.1]]);
f is regularly varying of index ρ in the sense of § 1.4 (pages 16–21,
not read here). Page 25 introduces the result as "global bounds for
f(y)/f(x), extending Potter (1942)", "actually equivalent to Theorem
1.5.3".

**Theorem 1.5.6** (Potter's Theorem) (page 25).
  (i) If ℓ is slowly varying then for any chosen constants A > 1, δ > 0
      there exists X = X(A, δ) such that

          ℓ(y)/ℓ(x) ≤ A max{(y/x)^δ, (y/x)^{−δ}}    (x ≥ X, y ≥ X).

  (ii) If, further, ℓ is bounded away from 0 and ∞ on every compact
       subset of [0, ∞), then for every δ > 0 there exists
       A′ = A′(δ) > 1 such that

          ℓ(y)/ℓ(x) ≤ A′ max{(y/x)^δ, (y/x)^{−δ}}    (x > 0, y > 0).

  (iii) If f is regularly varying of index ρ then for any chosen A > 1,
        δ > 0 there exists X = X(A, δ) such that

          f(y)/f(x) ≤ A max{(y/x)^{ρ+δ}, (y/x)^{ρ−δ}}  (x ≥ X, y ≥ X).

Printed proof (page 25): (i) "follows at once from the Representation
Theorem or Theorem 1.5.3"; (ii) combines (i) with local boundedness on
[0, X], A′ := AA*; (iii) is "Immediate from (i)".

## Proof and use

**Read status: claims checked; proof not verified.** The theorem and its
one-paragraph proof were read on the page image of page 25 of the held
publisher preview (paperback edition, digital printing 2001). Theorem
1.5.3 and the Representation Theorem (§ 1.3) on which (i) rests were
not read; nothing is verified here.

Use.
[[../wiki/theory/g2_divergence/L585_regular_variation_capacity_package/_index|L585]]
(clause 2a) and
[[../wiki/theory/g2_divergence/L585_regular_variation_capacity_package/_proof|its proof]]
cite Potter's lower bound, as BGT Theorem 1.5.6(i) in its y = X instance,
for L(x) ≥ Cx^{−η} eventually, with C > 0, when L is positive and slowly
varying, hence w(x) = x^{−ρ}L(x) ≥ Cx^{−(ρ+η)} and nonsummability for
ρ + η < 1; the same step stands on
[[../wiki/research/g2_divergence/ks_mass_closing_composite_l416/leads/ks_mass_duplication_tail/_index|ks_mass_duplication_tail]]
at tier 0, and the verification reports of L585 and
[[../wiki/theory/wall/foundations/L586_recorded_transport_pair_form/_index|L586]]
name the theorem as one of the two imported results. The print states
(i) as a two-sided bound on ratios; the consumer's "lower direction" is
its instance y = X: for x ≥ X, ℓ(X)/ℓ(x) ≤ A(x/X)^δ, that is
ℓ(x) ≥ (ℓ(X)X^δ/A) x^{−δ}, which is the eventual lower bound with
C = ℓ(X)X^δ/A and η = δ. Cautions: the constant C is not explicit in
the print and depends on X(A, δ); the theorem is for positive
measurable functions of a real variable, and L585's integer-indexed
weight needs an unstated extension; (ii) needs local boundedness on
[0, ∞) and is not what the corpus uses; (iii) is the regular-variation
form, also unused.
