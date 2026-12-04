---
name: theory/g1_tower/L8492_pointwise_boundary_preservation
desc: The canonical closing edge of a legal finite growing-path prefix need not preserve its pointwise toll floor.
tags: []
sources: []
id: L8492
statement: |
  For every finite path from m_0=1 of positive integers coprime to 6,
  2^K_i m_(i+1)=3^D_i m_i+C_i, with D_i,K_i>=2 and C_i^1000<=2^(951 K_i),
  and with log2 m_j<=(log2 3-1)sum_(i<j)K_i+20 at every prefix,
  let m be its last bank, k=floor(log2(9m))+1 and c=2^k-9m.
  The canonical closing edge 2^k=9m+c also satisfies c^1000<=2^(951 k).
status: refuted
tier: 0
depends_on: []
created: 2026-10-28T03:52:05Z
updated: 2026-10-28T03:52:05Z
---

# theory/g1_tower/L8492_pointwise_boundary_preservation

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L8492_pointwise_boundary_preservation/_proof|_proof]]: The canonical closing edge of a legal finite growing-path prefix need not preserve its pointwise toll floor.

***

**Standing.** Author-recorded refutation, tier 0. No independent review or
Lean verification is recorded. The [argument](_proof.md) states its full scope.

The unrestricted path/cycle equivalence does not automatically extend to a path class with a pointwise toll restriction.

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
