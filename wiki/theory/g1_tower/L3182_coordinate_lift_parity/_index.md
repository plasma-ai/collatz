---
name: theory/g1_tower/L3182_coordinate_lift_parity
desc: Primitive coordinate-axis lifts of a rational Toeplitz kernel can all miss its minimum valuation bit, even on a formal H1 word.
tags: []
sources: []
id: L3182
statement: |
  For every formal gap-one shortcut-T H1 word, let f(q)=sum_j 2^j q^O_j,
  K={P in Z[q]: deg P<=n and [Pf]_k=0 for n<k<N}, and let
  nu be the finite minimum of v_2(3^n(Pf-[Pf]_(<=n))(2/3)) over K.
  Rational row reduction of these coefficient equations, followed by
  turning on each free coordinate separately, clearing denominators,
  and dividing the polynomial coefficient gcd, always gives at least
  one coordinate lift with evaluation valuation nu.
  [map: formal shortcut-T words]
status: refuted
tier: 0
depends_on: []
created: 2026-10-26T12:16:26Z
updated: 2026-10-26T12:16:26Z
---

# theory/g1_tower/L3182_coordinate_lift_parity

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3182_coordinate_lift_parity/_refutation|_refutation]]: A two-dimensional integer kernel has minimum bit on a half-sum of its primitive coordinate lifts, while both lifts have larger exact valuations.

***

**Standing.** Refuted, tier 0, by the explicit degree-three example in
the [refutation](_refutation.md). There is no positive integer realization
claim for its infinite formal H1 word.

The
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/valuation_lifts|valuation-lift repair]]
explains how two-saturation or centered representatives restore the
minimum bit without providing a height bound. The two rejected lifts
in this counterexample actually have better primitive surplus: a
minimum-bit test is sufficient, not an optimality principle.

## How to verify

The two linear equations and three polynomial remainders in the
refutation give a complete exact check by hand. The research evidence
also recomputes their full original-seed contents and exact valuations.

## Roadmap

The universal coordinate-lift assertion is false. A bound for a short
full rational basis, or for a suitable saturated basis, remains a
different open requirement.
