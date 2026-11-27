---
name: theory/g1_tower/L3493_fiber_correction_area_law
title: Exact coefficient-fiber correction and cumulative area accounting
desc: |
  An actual zero-image lift repairs one residual; selected transported bodies obey an exact cumulative law.
tags: []
sources: []
id: L3493
statement: |
  Let K be a finite rational coefficient kernel with rank-two image E and weighted
  l1 norm W. Let ell impose one additional residual equation and F=ker(E|K).
  If ell is nonzero on F, a rational h in F with ell(h)=1 gives
  P_h(x)=x-ell(x)h in K intersect ker ell and E(P_h(x))=E(x).
  If ell vanishes on F but not on K, the new rational image has rank one.
  For a weighted-coordinate extension u of ell and weighted h, the full ambient
  l1 operator norm is max_j(|1-u_j h_j|+|u_j|(sum_i|h_i|-|h_j|)), at most
  1+||u||_infinity ||h||_1. Hence the new quotient body contains the old body
  divided by that bound. For positive constructed inner areas I_(j-1), transported T_j
  and renewed I_j>=T_j, put loss_j=(1/2)log2(I_(j-1)/T_j),
  renewal_j=(1/2)log2(I_j/T_j). If S_j^2=2^(2 kappa_j-h_j) I_j/(4(1+F_j)^4),
  then log2(S_m/S_0)=Delta kappa-Delta h/2-sum loss+sum renewal
  -2 log2((1+F_m)/(1+F_0)). For canonical retained h_j=kappa_j=r_j,
  the first two terms reduce to Delta r/2.
status: proved
tier: 0
depends_on: [L3491]
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T23:25:50Z
---

# Exact coefficient-fiber correction and cumulative area accounting

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3493_fiber_correction_area_law/_proof|_proof]]: Complete author-recorded argument with explicit hypotheses and scope.

***

The [proof](_proof.md) establishes the stated standing at author-recorded tier 0. No independent review or Lean proof is claimed.

**Dependency roles.** [[theory/g1_tower/L3491_quotient_body_certificate/_index|L3491]] supplies the full quotient body, rational lifts and scalar conventions.

The [[research/spine_potential/g1_tower_kill_l527/nonlinear_values/coefficient_bodies/_index|coefficient-body argument]] explains its role in the L527 sketch. Its [[research/spine_potential/g1_tower_kill_l527/nonlinear_values/coefficient_bodies/evidence/_index|portable evidence]] reconstructs the stated finite witnesses and controls. It does not prove a cofinal H1 estimate.

**Verification record.** The mathematical argument and the finite checks are author-recorded. The checker uses exact integer and rational arithmetic; this is not independent verification.

## Roadmap

The stated finite or conditional result is proved at the recorded standing. The remaining arbitrary-H1 selection and cumulative height estimate are identified in the linked research argument.
