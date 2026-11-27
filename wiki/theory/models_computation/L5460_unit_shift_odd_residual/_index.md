---
name: theory/models_computation/L5460_unit_shift_odd_residual
desc: "A literal unit relation converts a nonzero residual with even coefficient sum below two into an odd residual below one, with explicit coefficient cost."
tags: []
sources: []
id: L5460
statement: |
  Let D be a positive odd integer, let x_j=r_j/D with all r_j odd,
  and suppose u in Z^N satisfies u dot x=1. The existence of h in
  Z^N with sum h_j odd and 0<abs(h dot x)<1 is equivalent to the
  existence of v in Z^N with sum v_j even and 0<abs(v dot x)<2.
  Given the latter, h=sign(v dot x)*u-v works; conversely v=u-h works.
  The construction has norm_infinity(h)<=norm_infinity(v)+norm_infinity(u),
  norm_1(h)<=norm_1(v)+norm_1(u), and support(h) contained in the union
  of the supports of u and v. For an odd 3x+1 cyclic word with positive
  full conductor and every rotation greater than one, an exponent-one
  edge exists and supplies u=(-3,2) on its two endpoints, with zeros
  elsewhere. Thus the forward cost is at most three in maximum
  coefficient and five in coefficient mass, also on the extended
  rotation/block-quotient list. An exact zero relation does not satisfy
  the hypothesis, and neither strict small-residual condition can hold
  on an odd integral coordinate list.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T14:42:23Z
updated: 2026-10-26T14:42:23Z
---

# theory/models_computation/L5460_unit_shift_odd_residual

[[theory/models_computation/_index|..]]

[[theory/models_computation/L5460_unit_shift_odd_residual/_proof|_proof]]: Parity of the full numerator, the unit translation, and its bounded exponent-one realization.

***

The [proof](_proof.md) supplies a consumer for a nonzero close difference
of two subset sums of the same cardinality parity. It does not supply
that difference. An additive theorem need not itself return opposite
subset parities: the literal
unit forcing can perform that conversion at the stated coefficient cost.

**Standing.** Author-recorded, tier 0. No independent review or Lean proof
is claimed. No external theorem is used.

The
[[research/models_computation/odd_coset_residuals/_index|concentration-interface analysis]]
keeps the missing nonzero-gap premise, the published theorem hypotheses,
and the cousin-map controls. Its [exact first tests](../../../research/models_computation/odd_coset_residuals/evidence/_index.md)
reconstruct the example and check both directions on bounded coefficient
boxes. The infinite equivalence is the proof, not those boxes.

## Roadmap

The stated conversion is proved. Constructing its nonzero even-sum input
uniformly remains open in the linked concentration-interface analysis.
