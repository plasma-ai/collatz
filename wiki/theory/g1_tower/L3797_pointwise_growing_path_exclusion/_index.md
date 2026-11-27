---
name: theory/g1_tower/L3797_pointwise_growing_path_exclusion
desc: Open exclusion of one-source generalized paths with increasing clocks, a pointwise toll floor and bounded real growth.
tags: []
sources: []
id: L3797
statement: |
  There exists an integer h>=2 such that no positive integer M prime
  to six starts an infinite sequence of positive integer banks m_0=M,m_1,...
  and positive integer tolls C_i, all prime to six, with integers D_i,K_i>=h,
  2^K_i m_(i+1)=3^D_i m_i+C_i, K_i tending to infinity,
  (99/100)K_i-log_2 C_i>=(39/1000)K_i for every i, and
  log_2 m_j-log_2 M<=(log_2(3)-1)sum_(i<j)K_i+c for all j>=0
  for some finite real c. [generalized positive integer reset paths]
status: open
depends_on: []
created: 2026-10-27T21:19:21Z
updated: 2026-10-27T21:24:56Z
---

# theory/g1_tower/L3797_pointwise_growing_path_exclusion

[[theory/g1_tower/_index|..]]

***

This claim is part of the [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/separated_loss/pointwise_paths/_index|pointwise path approach to L527]].

**Standing.** Open; no proof, refutation or tier is asserted. [[theory/g1_tower/L3789_uniform_separated_cycle_loss/_index|L3789]] implies this claim, and [[theory/g1_tower/L3794_pointwise_normalized_path_reduction/_index|L3794]] gives its implication to L527. Neither reverse implication is established. There is no strictly weaker keystone classification.

## Roadmap

The infinite-path exclusion and the uniform cycle-loss estimate remain open. Complete word restrictions and fully paid arithmetic potentials are live alternatives; finite controls do not settle them.
