---
name: theory/g1_tower/L3795_polynomial_full_tree_price
desc: A sparse source-one polynomial family has a linear minimum full weighted tree price and fails the pointwise floor.
tags: []
sources: []
id: L3795
statement: |
  Put k=24+162j, j>=0, z=2^k and let the positive leaves be
  729, 16z^2-16z-873, 144, 16z, with total 2^N=16z^2 and N=2k+4.
  For every rooted full binary sum tree on these four leaves, let each
  internal node with children u,v have H=(u+v)/gcd(u,v) and
  Q=out(u)out(v)/out(gcd(u,v))^2, where out removes all factors 2 and 3.
  Write S=sum_internal log_2 H and J=sum_internal log_2 Q
  minus sum_leaves log_2 out(x). Then min_T J=k+O(1) and
  min_T[(1/100)S+J]=(103/100)k+O(1), so the latter minimum divided
  by N tends to 103/200 as j tends to infinity. The minima range over
  all binary sum trees, without an interval-order restriction.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T21:19:21Z
updated: 2026-10-27T21:24:56Z
---

# theory/g1_tower/L3795_polynomial_full_tree_price

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3795_polynomial_full_tree_price/_proof|_proof]]: A sparse source-one polynomial family has a linear minimum full weighted tree price and fails the pointwise floor.

***

This claim is part of the [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/separated_loss/pointwise_paths/_index|pointwise path approach to L527]].

**Standing.** Author-recorded proof, tier 0; no independent review or formal verification is claimed.

**How to verify.** Read the [complete proof](_proof.md) and the linked [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/separated_loss/pointwise_paths/evidence/_index|finite controls and their exact scope]].

## Roadmap

The infinite-path exclusion and the uniform cycle-loss estimate remain open. Complete word restrictions and fully paid arithmetic potentials are live alternatives; finite controls do not settle them.
