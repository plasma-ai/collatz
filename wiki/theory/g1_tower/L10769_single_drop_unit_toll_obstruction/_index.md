---
name: theory/g1_tower/L10769_single_drop_unit_toll_obstruction
desc: |
  A constant floor with one large drop cannot close at native depth at least 256.
tags: []
sources: []
id: L10769
statement: |
  For every d>=256, h>=1, t>=1 and E>=0, the word consisting of t-1 copies of h followed by h+E has no positive integer periodic point for multiplier 3^d and toll +1. Rotations are included.
status: proved
tier: 0
depends_on: [L10762, L10763, L10767, L328]
created: 2026-10-28T21:43:06Z
updated: 2026-10-28T23:23:54Z
---

# theory/g1_tower/L10769_single_drop_unit_toll_obstruction

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10769_single_drop_unit_toll_obstruction/_proof|_proof]]: Author proof of L10769, with integrality and control scope explicit.

***

## Statement

For every d>=256, h>=1, t>=1 and E>=0, the word consisting of t-1 copies of h followed by h+E has no positive integer periodic point for multiplier 3^d and toll +1. Rotations are included.

This rules out a long-excursion repair that escapes the prefix-strip bound. The stronger [[theory/g1_tower/L10772_bounded_drop_depth_obstruction/_index|bounded-drop theorem]] also excludes every fixed number of changing drops at unbounded depth for a fixed floor. It leaves growing drop counts open.

**Dependency roles.** [[theory/g1_tower/L10762_unit_toll_exact_closure/_index|L10762 supplies exact closure and rotation invariance]]; [[theory/g1_tower/L10763_balanced_unit_toll_denominator/_index|L10763 classifies the constant-word case]]; [[theory/g1_tower/L10767_integer_cycle_bank_spread/_index|L10767 supplies the minimum-bank height inequality, valid before its depth specialization]]; [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 supplies the lower bound on the return denominator]].

**Standing.** Proved, tier 0: an author-recorded argument, with deterministic exact counterexample checks. No independent whole-statement examination or Lean verification is claimed.

**How to verify.** Read [_proof.md](_proof.md), then run from the repository root `uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/periodic_structure/evidence/main.py`. The shared evidence page states its finite coverage; the computations do not certify the all-parameter theorem.

## Roadmap

The stated proof has no remaining mathematical gap. [[research/spine_potential/g1_tower_kill_l527/periodic_structure/_index|The periodic-construction sketch]] records the broader open supplier and the exact scope of this result.
