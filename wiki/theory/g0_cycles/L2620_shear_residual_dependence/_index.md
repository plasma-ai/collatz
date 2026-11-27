---
name: theory/g0_cycles/L2620_shear_residual_dependence
desc: A finite growing family of positive unimodular shears has dependent binary and ternary residuals exactly at full divisibility.
tags: []
sources: []
id: L2620
statement: |
  Let K>=2, a in Z_>=0^K, d>=1 and B be an invertible real K by K
  matrix. Set L_s(v)=floor(v/s) componentwise. For p=2,3 stack B*L_(pd)(a)
  and B*T^(-1)*L_(pd)(T*a) over all T=I+n*e_i*e_j^T with i!=j and
  0<=n<=12d. The two stacked vectors are linearly dependent if and only
  if every coordinate of a is divisible by 6d. Each block has the exact
  forcing identity (B*a-B*T^(-1)*rho_(pd)(T*a))/(pd).
  A fixed shear budget n<=R has zero ternary block whenever 3d>(R+1)*sum(a).
status: proved
tier: 0
depends_on: []
created: 2026-10-28T02:23:43Z
updated: 2026-10-28T02:23:43Z
---

# theory/g0_cycles/L2620_shear_residual_dependence

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2620_shear_residual_dependence/_proof|_proof]]: A finite growing family of positive unimodular shears has dependent binary and ternary residuals exactly at full divisibility.

***

**Standing.** Author-recorded proof, tier 0. No independent review or formal verification is claimed.

The [argument](_proof.md) gives the exact statement, evidence and limitations.

[[research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/mixed_residual_area/cyclic_intervals/unit_cuts/evidence/_index|Executable evidence]] reconstructs the relevant witnesses using exact arithmetic. It awards no independent tier.

## Roadmap

The divisibility characterization is proved at author standing. Fixed budgets still absorb, while growing budgets lack a forced loss and retain the controls; a whole-target argument needs a separate unit-sensitive inequality.
