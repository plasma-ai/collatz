---
name: theory/g0_cycles/L2607_cyclic_interval_loss_scale
desc: Full cyclic interval residuals force any noncentral loss on an ordinary positive-unit cycle to occur below scale 8K.
tags: []
sources: []
id: L2607
statement: |
  Let K>=2 distinct odd integers y_i>1 form one connected cycle
  2^e_i*y_(i+1)=3*y_i+1. In actual increasing order sigma define
  h0_sigma(j)=3+2j, a0=(y_sigma(0)-3)/2,
  aj=(y_sigma(j)-y_sigma(j-1))/2-1, A by the cyclic rows,
  Q by (Qv)_sigma(j)=v_j, C by (Cv)_j=sum_(l<=j)v_l, and B=AQC.
  For an integer s>=1 put L_s(a)=(a-rho_s(a))/s, with least residues.
  Let R_r cyclically rotate the rank coordinates and T_r=CR_r. For d>=1
  define W_(p,d) as the concatenation of B*L_(pd)(a) and
  B*T_r^(-1)*L_(pd)(T_r*a) for every r=0,...,K-1, where p=2,3.
  These vectors are integral. They are independent at d=1, and at least one
  of the two vectors vanishes exactly when sum(a)<3d. Their central relation
  W_(2,d)=(3/2)*W_(3,d) is equivalent to sum rho_(6d)(a)<2d.
  If both vectors are nonzero and W_(2,d)=lambda*W_(3,d) with
  lambda!=3/2, then d<8K and min(y)<68K+8.
status: proved
tier: 0
depends_on: [L2602, L2606]
created: 2026-10-27T23:35:00Z
updated: 2026-10-28T02:23:43Z
---

# theory/g0_cycles/L2607_cyclic_interval_loss_scale

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2607_cyclic_interval_loss_scale/_proof|_proof]]: Full cyclic interval residuals force any noncentral loss on an ordinary positive-unit cycle to occur below scale 8K.

***

The [proof](_proof.md) gives the exact argument and its scope.

**Standing.** Complete author-recorded proof, tier 0. No independent
review, formal verification or weaker-keystone ruling is claimed.

[[research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/mixed_residual_area/cyclic_intervals/evidence/_index|Exact executable evidence]] checks the retained
identities and witnesses; its finite tests do not replace the symbolic argument.

## Roadmap

The scale bound is strengthened by
[[theory/g0_cycles/L2612_cyclic_interval_noncentral_exclusion/_index|L2612's ordinary noncentral exclusion]],
which combines these normal forms with mod-three gap runs and exact
integer pattern packing. The central relation and terminal zero branch
remain open in the first-loss route. The direct
[[theory/g0_cycles/L2618_uniform_sharp_profile_dual/_index|sharp unit-profile supplier]]
is a separate sufficient route that includes zero tails and does not need
to preserve the residual area at absorption.
