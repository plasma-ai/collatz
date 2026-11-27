---
name: theory/g1_tower/L3492_two_lift_body_reduction
title: Two actual lifts retain half the quotient-body area
desc: |
  A maximum determinant diamond loses at most half a bit of geometric gain; exact dual extensions bound the full body.
tags: []
sources: []
id: L3492
statement: |
  For the rank-two rational quotient body B_K of L3491, there are rational unit
  image vectors u,v with rational minimum coefficient lifts such that, writing
  delta=|det(u,v)|, conv{+-u,+-v} is contained in B_K, B_K is contained in
  {a u+b v:|a|,|b|<=1}, and 2 delta<=area B_K<=4 delta.
  Thus two actual lifts retain the area-based scalar 2^kappa/(2 sqrt(D/area))
  to a factor sqrt(2); root exclusion at the enlarged radius remains separate.
  For any full weighted coefficient row basis R with image rows Y_i and
  w_i=||R_i||_1, Q=conv{+-Y_i/w_i} satisfies Q subset B_K subset C Q,
  C=max_j sum_i w_i|((R R^t)^(-1)R)_(ij)|.
  For any independent unit image pair u,v, exact extensions of its two coordinate
  functionals to the weighted coefficient space give bounds beta_a,beta_b and
  area B_K<=4|det(u,v)| beta_a beta_b.
status: proved
tier: 0
depends_on: [L3491]
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T23:25:50Z
---

# Two actual lifts retain half the quotient-body area

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3492_two_lift_body_reduction/_proof|_proof]]: Complete author-recorded argument with explicit hypotheses and scope.

***

The [proof](_proof.md) establishes the stated standing at author-recorded tier 0. No independent review or Lean proof is claimed.

**Dependency roles.** [[theory/g1_tower/L3491_quotient_body_certificate/_index|L3491]] supplies the full quotient body, rational lifts and scalar conventions.

The [[research/spine_potential/g1_tower_kill_l527/nonlinear_values/coefficient_bodies/_index|coefficient-body argument]] explains its role in the L527 sketch. Its [[research/spine_potential/g1_tower_kill_l527/nonlinear_values/coefficient_bodies/evidence/_index|portable evidence]] reconstructs the stated finite witnesses and controls. It does not prove a cofinal H1 estimate.

**Verification record.** The mathematical argument and the finite checks are author-recorded. The checker uses exact integer and rational arithmetic; this is not independent verification.

## Roadmap

The stated finite or conditional result is proved at the recorded standing. The remaining arbitrary-H1 selection and cumulative height estimate are identified in the linked research argument.
