---
name: theory/g1_tower/L8489_unit_toll_cycle_inclusion
desc: Constant-depth unit-toll generalized cycles are accelerated multiplier cycles with an exact mean lower bound.
tags: []
sources: []
id: L8489
statement: |
  Let (q,s) belong to {(3,1),(3,-1),(5,1)} and let d>=1 be an integer.
  Positive integer natural-unit cycles 2^K_i m_(i+1)=q^d m_i+s,
  with K_i>=1 and m_t=m_0, are exactly periodic trajectories of
  T_(q,s,d)(m)=(q^d m+s)/2^v2(q^d m+s) on positive integers coprime to 2q.
  If N=sum K_i and t is the period, then 2^N=product_i(q^d+s/m_i).
  For s=1, N/t>d log2 q; for (q,s)=(3,-1), N/t>=log2(3^d-1).
  Consequently, a native uniform generalized-cycle bound (.99 N-sum log2 C_i)/t<=A
  at a floor h excludes every such native unit-toll cycle with d>=h,
  all K_i>=h, and .99 d log2 3>=A.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T03:52:05Z
updated: 2026-10-28T03:52:05Z
---

# theory/g1_tower/L8489_unit_toll_cycle_inclusion

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L8489_unit_toll_cycle_inclusion/_proof|_proof]]: Constant-depth unit-toll generalized cycles are accelerated multiplier cycles with an exact mean lower bound.

***

**Standing.** Author-recorded proof, tier 0. No independent review or
Lean verification is recorded. The [argument](_proof.md) states its full scope.

This identifies an included arithmetic family, not a proof of its eventual absence or a construction of an unbounded family.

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
