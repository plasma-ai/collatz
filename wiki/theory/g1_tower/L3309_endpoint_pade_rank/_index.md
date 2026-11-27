---
name: theory/g1_tower/L3309_endpoint_pade_rank
desc: |
  Formal continued fractions give cofinal contact-2D cuts with a
  two-dimensional full rational source and independent actual images.
tags: []
sources: []
id: L3309
statement: |
  If Phi is a formal power series over Q and is not rational, then cofinally many
  integers D admit two rational polynomial pairs (A_i,B_i), of degree
  at most D and contact B_i Phi-A_i=O(Z^(2D)), whose determinant is
  a nonzero constant times Z^(2D). They span the full rational
  degree-D contact-2D source, which has dimension two. After clearing
  rational coefficient denominators they are actual integral source
  rows and have independent evaluated images at every nonzero rational
  point. Any fixed invertible prefix map preserves this rank.
  The conclusion supplies neither a saturated integer basis, a bound
  on the locations of these cuts, nor a coefficient height estimate.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T19:50:00Z
updated: 2026-10-27T20:02:51Z
---

# theory/g1_tower/L3309_endpoint_pade_rank

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3309_endpoint_pade_rank/_proof|_proof]]: Consecutive formal convergents supply the endpoint monomial determinant and span the bounded-degree module.

***

**Standing.** Author-recorded, tier 0; not independently reviewed.
The [proof](_proof.md) re-derives the formal continued-fraction identities.
This sharpens the contact endpoint of the field rank argument in
[[theory/g1_tower/L3297_cofinal_numerator_character/_index|the literal-source rank result]];
it does not prove the original aligned coefficient-lattice hypothesis.

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/evidence/_index|Finite evidence]]
independently checks contact and the monomial determinant against a
longer literal prefix. The continued-fraction pair's finite price can
be poor, so its rank cannot be used as a height estimate.

## Roadmap

The endpoint rank statement is closed at author standing. The
[[research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/_index|whole-target sketch]]
still needs a cofinal bound in the complete source norm and, for a
moving-window construction, compatible quantitative cut selection.
