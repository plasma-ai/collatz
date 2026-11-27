---
name: theory/g1_tower/L3490_free_gauge_not_prescribed
title: The free endpoint gauge is not the prescribed quadratic norm
desc: |
  The seed-193 prefix has free cost 1 but exact constrained cost 25/16 for the same pair.
tags: []
sources: []
id: L3490
statement: |
  For every actual parity prefix, every L>=1 and M>L for which the rational kernel
  A1 f+(3q-2)C f^2-B=O(q^(M+1)), deg A1,deg B<=L, deg C<L, has rank-two
  image E=3^L(A1(2/3),B(2/3)), its quotient norm for W=D_L(A1)+D_L(C),
  D_L(P)=sum_i |P_i|2^i3^(L-i), equals the free linear quotient norm of
  P -> 3^L(P(2/3),[Pf]_(<=L)(2/3)) at every image pair.
status: refuted
tier: 0
depends_on: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T23:25:50Z
---

# The free endpoint gauge is not the prescribed quadratic norm

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3490_free_gauge_not_prescribed/_refutation|_refutation]]: Complete author-recorded argument with explicit hypotheses and scope.

***

The [counterexample](_refutation.md) establishes the stated standing at author-recorded tier 0. No independent review or Lean proof is claimed.

The [[research/spine_potential/g1_tower_kill_l527/nonlinear_values/coefficient_bodies/_index|coefficient-body argument]] explains its role in the L527 sketch. Its [[research/spine_potential/g1_tower_kill_l527/nonlinear_values/coefficient_bodies/evidence/_index|portable evidence]] reconstructs the stated finite witnesses and controls. It does not prove a cofinal H1 estimate.

**Verification record.** The mathematical argument and the finite checks are author-recorded. The checker uses exact integer and rational arithmetic; this is not independent verification.

## Roadmap

The stated universal assertion is refuted. The remaining arbitrary-H1 selection and cumulative height estimate are identified in the linked research argument.
