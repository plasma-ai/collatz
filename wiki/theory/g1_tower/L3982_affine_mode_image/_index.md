---
name: theory/g1_tower/L3982_affine_mode_image
desc: Exact affine mode faces and saturation away from six reduce unbounded guarded nonzero image gain to specialized irrationality.
tags: []
sources: []
id: L3982
statement: |
  For the complete pair-balanced source after 1110 with defect
  epsilon_(2k)=eta_k, epsilon_(2k+1)=1-eta_k for any binary eta,
  let D_(N,a)(X) have rows k=a,...,a+N-1, first column A_k(X),
  and the first N-1 actual tail modes T_(k,l) defined in the proof,
  where N>=2,a>=1. Its primitive affine form has odd coefficients,
  constant coefficient a three-unit, slope three-valuation J_a=16a^2+37a+3,
  and nonzero source value of exact binary valuation
  H_(N,a)=sum_(i<N)v(a+i,N-1-i)-sum_(i<N-1)v(a+i,N-2-i),
  where v(k,l)=20k^2+(10l+67)k+B_l+delta(k,floor(l/2)), with
  B_l and delta as specified in the proof. H_(N,a+1)>H_(N,a)
  and H_(N,a)=(105/4)N^2+O_a(N). The saturation away from six
  of the integer span of the forms at a,a+1 is exactly
  Lambda_(H,J)={(u,v):u+v xi=0 mod 2^H,3^J divides v},
  where H=H_(N,a),J=J_a. Its index over the original two-form span
  is the six-free part of their coefficient determinant. At fixed a,
  primitive vectors from these lattices with three-unit constant
  coefficient supply actual-nonzero forms of unbounded gain
  v2(P(xi))-log2||P||_1 if and only if xi is irrational.
  Optimal local index alone does not imply this gain. This is a
  calibrated source statement, not arbitrary-H1 selection.
status: proved
tier: 0
depends_on: [L3969, L3979]
created: 2026-10-29T03:14:08Z
updated: 2026-10-29T03:14:08Z
---

# theory/g1_tower/L3982_affine_mode_image

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3982_affine_mode_image/_proof|_proof]]: Strict assignment faces, saturation away from six and the exact specialized irrationality condition.

[[theory/g1_tower/L3982_affine_mode_image/evidence/_index|evidence/]]: Rebuild the complete finite subject with exact primitive coefficients, literal values and explicit controls.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md)
states the full scope and remaining gaps. No independent review or
whole-pillar conclusion is claimed.

**Dependency roles.** [[theory/g1_tower/L3969_bounded_defect_coefficient_lift/_index|L3969 supplies the complete coefficient lift]]. Its pair-balanced specialization is derived in the proof. [[theory/g1_tower/L3979_guarded_image_value_rank/_index|L3979 supplies the specialized-value interpretation]]; the rank-two proof is included here.

The [evidence](evidence/_index.md) rebuilds the exact finite tests and
controls. The infinite statements follow from the written argument,
not extrapolation from those tests.

## Roadmap

The stated result has no open proof step. Cofinal primitive height for
the actual source and acquisition on arbitrary H1 integer orbits remain
open in the [whole-source sketch](../../../research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/primitive_content/bounded_defect_lift/source_arithmetic/_index.md).
