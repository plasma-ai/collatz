---
name: theory/g1_tower/L8484_radix_height_lower_bound
desc: A height-proportional radix-length bound fails on unrestricted integral banks.
tags: []
sources: []
id: L8484
statement: |
  For q=3, every h>=1 admits constants c_h>0 and B_h such that
  the number of updates of the positive radix algorithm in L8483,
  started from any positive integer n coprime to 6, is at least
  c_h*log2(n)-B_h.
status: refuted
tier: 0
depends_on: [L8483]
created: 2026-10-27T23:44:25Z
updated: 2026-10-27T23:44:25Z
---

# theory/g1_tower/L8484_radix_height_lower_bound

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L8484_radix_height_lower_bound/_refutation|_refutation]]: A height-proportional radix-length bound fails on unrestricted integral banks.

***

**Standing.** Author-recorded refutation, tier 0. The [argument](_refutation.md)
and its finite computational checks have no independent verification recorded.

The [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/cycle_refinement/_index|generalized-cycle construction sketch]]
explains the target, the remaining period-growth gap, and the scope of this result.

**Dependency roles.** [[theory/g1_tower/L8483_bounded_toll_radix_cycles/_index|L8483 defines the radix map and its stopping threshold]];
the counterfamily here concerns arbitrary starting banks for that map.

## How to verify

Read the argument and the [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/cycle_refinement/evidence/_index|exact finite coverage and controls]].
From the repository root, run:

    uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/cycle_refinement/evidence/main.py

## Roadmap

The stated claim is refuted at its fixed scope.
The period-uniform generalized-cycle question remains open; no higher tier is claimed.
