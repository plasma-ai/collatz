---
name: theory/g1_tower/L3494_body_potential_not_monotone
title: One added equation can decrease the normalized body certificate
desc: |
  An actual seed-15663 prefix gives an exact scalar decrease despite canonical precision and passing root barriers.
tags: []
sources: []
id: L3494
statement: |
  For every formal H1 parity word, if two consecutive full quadratic windows
  (L,M) and (L,M+1) have rank-two canonical normalized images, certified common
  orders equal to their index exponents, and both pass the root barrier of L3491,
  then their normalized scalar S=2^kappa/(2 sqrt(det Lambda/area B_K)(1+F_L)^2)
  is nondecreasing after retaining the maximum certified order.
status: refuted
tier: 0
depends_on: [L3491]
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T23:25:50Z
---

# One added equation can decrease the normalized body certificate

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3494_body_potential_not_monotone/_refutation|_refutation]]: Complete author-recorded argument with explicit hypotheses and scope.

***

The [counterexample](_refutation.md) establishes the stated standing at author-recorded tier 0. No independent review or Lean proof is claimed.

**Dependency roles.** [[theory/g1_tower/L3491_quotient_body_certificate/_index|L3491]] supplies the full quotient body, rational lifts and scalar conventions.

The [[research/spine_potential/g1_tower_kill_l527/nonlinear_values/coefficient_bodies/_index|coefficient-body argument]] explains its role in the L527 sketch. Its [[research/spine_potential/g1_tower_kill_l527/nonlinear_values/coefficient_bodies/evidence/_index|portable evidence]] reconstructs the stated finite witnesses and controls. It does not prove a cofinal H1 estimate.

**Verification record.** The mathematical argument and the finite checks are author-recorded. The checker uses exact integer and rational arithmetic; this is not independent verification.

## Roadmap

The stated universal assertion is refuted. The remaining arbitrary-H1 selection and cumulative height estimate are identified in the linked research argument.
