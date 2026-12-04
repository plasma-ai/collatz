---
name: theory/g1_tower/L8480_paid_three_edge_cycle
desc: A three-edge generalized cycle has exponent floor nine and mean loss greater than 29/2.
tags: []
sources: []
id: L8480
statement: |
  Put M=(1703*2^411-2234576599)/3^33 and C=2^49*M-3^264.
  The three edges (m,n,D,K,C_i)=(1,M,264,49,C),
  (M,1703,33,411,2234576599),(1703,1,9,25,34283) form a
  positive integer generalized 3x+1 cycle. Every bank and toll is
  coprime to 6, every D_i,K_i is at least 9, and its mean
  ((99/100)*sum K_i-sum log2 C_i)/3 lies strictly between
  14.521766119 and 14.521766120, hence exceeds 29/2.
  The first toll C exceeds 2^49.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T23:44:25Z
updated: 2026-10-27T23:44:25Z
---

# theory/g1_tower/L8480_paid_three_edge_cycle

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L8480_paid_three_edge_cycle/_proof|_proof]]: A three-edge generalized cycle has exponent floor nine and mean loss greater than 29/2.

***

**Standing.** Author-recorded proof, tier 0. The [argument](_proof.md)
and its finite computational checks have no independent verification recorded.

The [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/cycle_refinement/_index|generalized-cycle construction sketch]]
explains the target, the remaining period-growth gap, and the scope of this result.

## How to verify

Read the argument and the [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/cycle_refinement/evidence/_index|exact finite coverage and controls]].
From the repository root, run:

    uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/cycle_refinement/evidence/main.py

## Roadmap

The stated result is complete at its fixed scope.
The period-uniform generalized-cycle question remains open; no higher tier is claimed.
