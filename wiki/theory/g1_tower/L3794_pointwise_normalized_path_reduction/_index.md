---
name: theory/g1_tower/L3794_pointwise_normalized_path_reduction
desc: Every hypothetical H1 integer orbit yields a compatible separated infinite path with a strict pointwise floor.
tags: []
sources: []
id: L3794
statement: |
  For every fixed integer h>=2, a divergent positive integer shortcut-T orbit
  whose checkpoint depths tend to infinity along pd times yields one positive
  integer source M prime to six and an infinite path
  2^K_i m_(i+1)=3^D_i m_i+C_i, m_0=M, with all banks and C_i positive
  and prime to six, D_i,K_i>=h, K_i tending to infinity,
  (99/100)K_i-log_2 C_i>=(39/1000)K_i for every i, and
  log_2 m_j-log_2 M<=(log_2(3)-1)sum_(i<j)K_i+c for one finite c
  independent of j. The path has increasing complete raw block boundaries
  on that one orbit after a bounded original-source absorption. In particular
  L3797 implies L527. [map: shortcut T]
status: proved
tier: 0
depends_on: [L577, L1453, L3780, L3786, L3787]
created: 2026-10-27T21:19:21Z
updated: 2026-10-27T21:24:56Z
---

# theory/g1_tower/L3794_pointwise_normalized_path_reduction

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3794_pointwise_normalized_path_reduction/_proof|_proof]]: Every hypothetical H1 integer orbit yields a compatible separated infinite path with a strict pointwise floor.

***

This claim is part of the [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/separated_loss/pointwise_paths/_index|pointwise path approach to L527]].

**Standing.** Author-recorded proof, tier 0; no independent review or formal verification is claimed.

**How to verify.** Read the [complete proof](_proof.md) and the linked [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/separated_loss/pointwise_paths/evidence/_index|finite controls and their exact scope]].

**Dependency roles.** [[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577]] supplies the anchor reduction; [[theory/g1_tower/L1453_pd_exit_mass_uniformity/_index|L1453]] supplies clearance. [[theory/g1_tower/L3780_original_source_normal_form/_index|L3780]] supplies complete positive tolls and heights; [[theory/g1_tower/L3786_paid_h_separated_normal_form/_index|L3786]] pays normalization; [[theory/g1_tower/L3787_separated_loss_cycle_equivalence/_index|L3787]] identifies the generalized edges. The open [[theory/g1_tower/L3797_pointwise_growing_path_exclusion/_index|exclusion L3797]] would imply [[theory/spine_potential/L527_g1_tower_kill/_index|L527]]; it is not a premise of this conditional construction.

## Roadmap

The infinite-path exclusion and the uniform cycle-loss estimate remain open. Complete word restrictions and fully paid arithmetic potentials are live alternatives; finite controls do not settle them.
