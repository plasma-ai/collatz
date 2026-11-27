---
name: theory/g1_tower/L3979_guarded_image_value_rank
desc: A fixed polynomial image has arbitrarily large guarded nonzero value gain exactly when its specialized value rank is at least two.
tags: []
sources: []
id: L3979
statement: |
  Let L be a fixed saturated rank-r sublattice of Z[X] of bounded degree,
  let xi belong to Z_2, and suppose L contains a polynomial whose reduction
  modulo three has no root in F_3. Put s=dim_Q span_Q{P(xi):P in L}.
  Primitive polynomials P in L with no root modulo three, P(xi) nonzero,
  and v2(P(xi))-log2||P||_1 tending to infinity exist if and only if s>=2.
  The norm is the direct coefficient norm in this fixed image, not a
  coefficient-lift norm. Full independence of all r specialized values
  is not necessary. No value-rank assertion for the Thue-Morse Collatz
  source, and no arbitrary-H1 selection, is a conclusion of this claim.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T23:44:50Z
updated: 2026-10-28T23:44:50Z
---

# theory/g1_tower/L3979_guarded_image_value_rank

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3979_guarded_image_value_rank/_proof|_proof]]: Exact-zero rank controls the penultimate congruence-basis length, while an odd modular class supplies the integer-root guard.

[[theory/g1_tower/L3979_guarded_image_value_rank/evidence/_index|evidence/]]: Exact finite image witnesses, relation-height certificates, value-rank controls and literal-source replay.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) gives
the lattice argument and its exact-value obstruction. No independent
verification or special-value irrationality theorem is claimed.

The [evidence](evidence/_index.md) checks finite original-source images,
their complete primitive witnesses, a quadratic relation-height bound,
and a value-rank-two example in a rank-three image. It checks interfaces
and controls; the infinite conclusion is the written theorem.

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/primitive_content/bounded_defect_lift/source_arithmetic/value_rank|The source-arithmetic application]]
explains why increasing the number of image directions does not supply
the specialized-value hypothesis. In the full quadratic image that
hypothesis is exactly irrationality of the source, which remains open
for the specified Thue-Morse word.

## Roadmap

The stated criterion has no open proof step. Its arithmetic premise and
selection on arbitrary H1 remain gaps toward L527.
