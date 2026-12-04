---
name: theory/g1_tower/L8490_order_free_smooth_sum_loss
desc: Distinct smooth summands can express a difference of powers with unbounded binary exponent per summand.
tags: []
sources: []
id: L8490
statement: |
  For q in {3,5} and every A>0, there are positive integers N,t and
  pairwise distinct positive integers u_1,...,u_t with prime factors only in {2,q},
  such that 2^N-q=sum_j u_j and N/t>A. In particular the primitive relation
  2^N-q-sum_j u_j=0 has no vanishing proper nonempty subsum and all its
  {2,q}-free parts equal one. For every fixed 0<delta<1 and c>0, these relations
  violate any proposed lower bound product(outside parts)>=H^(1-delta)c^n
  for all such order-free relations, where H is their largest term and n their
  number of terms.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T03:52:05Z
updated: 2026-10-28T03:52:05Z
---

# theory/g1_tower/L8490_order_free_smooth_sum_loss

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L8490_order_free_smooth_sum_loss/_proof|_proof]]: Distinct smooth summands can express a difference of powers with unbounded binary exponent per summand.

***

**Standing.** Author-recorded proof, tier 0. No independent review or
Lean verification is recorded. The [argument](_proof.md) states its full scope.

The missing order in this relaxation matters: its counterexamples are not claimed to be generalized-cycle closure sums.

## How to verify

Read the argument and the
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/cycle_refinement/growing_path_transfer/evidence/_index|finite evidence and its limitations]].
From the repository root, run:

    uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/cycle_refinement/growing_path_transfer/evidence/main.py

The executable checks support finite instances; they do not replace the proof
of an infinite statement.

## Roadmap

This proposition is settled at author standing. The
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/cycle_refinement/growing_path_transfer/_index|cycle-to-path sketch]]
keeps the generalized-cycle and growing-path targets open.
