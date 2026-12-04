---
name: theory/g1_tower/L8481_endpoint_tree_completeness
desc: Endpoint-only binary refinement trees do not always minimize the full toll product.
tags: []
sources: []
id: L8481
statement: |
  For every ordered list of positive integer exponents D_i,K_i admitting a
  positive integer cycle 2^K_i*m_(i+1)=3^D_i*m_i+C_i with m_0=m_t=1, with banks and
  tolls coprime to 6, a minimum full toll product can be obtained by
  a binary refinement tree that keeps, at each split, only the first
  and last positive solutions in every admissible residue class modulo 6
  of the split parameter z in x=x_0+2^k*z, y=y_0-3^(D-d)*z
  for the positive split C=3^(D-d)*x+2^k*y.
status: refuted
tier: 0
depends_on: []
created: 2026-10-27T23:44:25Z
updated: 2026-10-27T23:44:25Z
---

# theory/g1_tower/L8481_endpoint_tree_completeness

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L8481_endpoint_tree_completeness/_refutation|_refutation]]: Endpoint-only binary refinement trees do not always minimize the full toll product.

***

**Standing.** Author-recorded refutation, tier 0. The [argument](_refutation.md)
and its finite computational checks have no independent verification recorded.

The [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/cycle_refinement/_index|generalized-cycle construction sketch]]
explains the target, the remaining period-growth gap, and the scope of this result.

## How to verify

Read the argument and the [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/cycle_refinement/evidence/_index|exact finite coverage and controls]].
From the repository root, run:

    uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/cycle_refinement/evidence/main.py

## Roadmap

The stated claim is refuted at its fixed scope.
The period-uniform generalized-cycle question remains open; no higher tier is claimed.
