---
name: theory/g0_cycles/L2510_stable_two_state_bound
desc: >-
  L2510: a nonintegral stable source with minimum above three can have two-state certificate equal to D.
tags: []
sources: []
id: L2510
statement: >-
  For every K>=2 and integer E with 3^K<2^E<4^K, let
  T_i=ceil(Ei/K), epsilon_i=T_(i+1)-T_i and M be the balanced cyclic
  matrix of L2507. For every nonzero integral stable forcing h with
  0<=h_i<2^epsilon_i, min(M^(-1)h)>=3, and
   g=gcd(2^E-3^K,P_h(3))<D=2^E-3^K,
  put h'=sigma(2h). Then gcd(B(h),A_+(h),B(h'),A_+(h'))<D.
status: refuted
tier: 0
depends_on: [L2507]
created: 2026-10-27T17:23:23Z
updated: 2026-12-04T02:12:50Z
---

# theory/g0_cycles/L2510_stable_two_state_bound

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2510_stable_two_state_bound/_refutation|_refutation]]: Argument and exact scope for L2510.

***

The [counterexample](_refutation.md) has reduced denominator seven
and C=D, despite quotient minimum above eleven. It is a relaxation
of the literal-entry statement, not a unit-word counterexample.


**Standing.** Author-recorded, tier 0; no independent verification is claimed.

## How to verify

The [[research/g0_cycles/shared_integer_values/paired_anchors/evidence/_index|exact evidence contract]] supplies the retained witnesses, full command and finite scope. Computation does not prove an unstated uniform bound.

## Roadmap

No mathematical gap remains in this stated result. The [[research/g0_cycles/shared_integer_values/paired_anchors/_index|whole-target sketch]] retains its open strict supplier.
