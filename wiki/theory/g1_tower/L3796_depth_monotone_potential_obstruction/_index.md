---
name: theory/g1_tower/L3796_depth_monotone_potential_obstruction
desc: No bank-monotone potential with a uniform local constant covers all deep actual pd-anchor edges.
tags: []
sources: []
id: L3796
statement: |
  Fix h>=2 and epsilon=1/100. For every real A and every real-valued
  function Phi(m,d), defined for positive m prime to six and integers d>=h
  and nondecreasing in m for each fixed d, there is a terminating positive
  integer shortcut-T orbit with two consecutive disjoint pd anchors of
  common depth s>=h, one even stretch letter between them, and banks M<n
  prime to six, satisfying 2^(s+1)n=3^s M+1 and
  (1-epsilon)(s+1)+epsilon log_2 M-epsilon log_2 n
  >A+Phi(M,s)-Phi(n,s). Consecutive disjoint anchors use the first pd
  time at or after the preceding exit, as in L577. [map: shortcut T]
status: proved
tier: 0
depends_on: [L577]
created: 2026-10-27T21:19:21Z
updated: 2026-10-27T21:24:56Z
---

# theory/g1_tower/L3796_depth_monotone_potential_obstruction

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3796_depth_monotone_potential_obstruction/_proof|_proof]]: No bank-monotone potential with a uniform local constant covers all deep actual pd-anchor edges.

***

This claim is part of the [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/separated_loss/pointwise_paths/_index|pointwise path approach to L527]].

**Standing.** Author-recorded proof, tier 0; no independent review or formal verification is claimed.

**How to verify.** Read the [complete proof](_proof.md) and the linked [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/separated_loss/pointwise_paths/evidence/_index|finite controls and their exact scope]].

**Dependency role.** [[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577]] supplies the disjoint pd-anchor convention. The counterfamily verifies its scores directly on a terminating orbit.

## Roadmap

The infinite-path exclusion and the uniform cycle-loss estimate remain open. Complete word restrictions and fully paid arithmetic potentials are live alternatives; finite controls do not settle them.
