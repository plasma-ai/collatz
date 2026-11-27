---
name: theory/g1_tower/L10766_balanced_adjacent_transfer_obstruction
desc: |
  One adjacent unit transfer from a balanced word cannot close a native unit-toll cycle at depth at least 128.
tags: []
sources: []
id: L10766
statement: |
  For d>=128, Q=3^d, N>=t>=1, and a lower mechanical word of slope N/t or any rotation of it, no cyclic transfer of one unit between two adjacent distinct letters that leaves every letter positive has positive integer closure for toll +1. More generally, at any odd Q>=3 one such transfer from a repeated positive-letter word W^v, v>=2, has nonintegral periodic point for either toll.
status: proved
tier: 0
depends_on: [L10762, L10763, L10764, L328]
created: 2026-10-28T21:43:06Z
updated: 2026-10-28T21:43:06Z
---

# theory/g1_tower/L10766_balanced_adjacent_transfer_obstruction

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10766_balanced_adjacent_transfer_obstruction/_proof|_proof]]: Author proof of L10766, with integrality and control scope explicit.

***

## Statement

For d>=128, Q=3^d, N>=t>=1, and a lower mechanical word of slope N/t or any rotation of it, no cyclic transfer of one unit between two adjacent distinct letters that leaves every letter positive has positive integer closure for toll +1. More generally, at any odd Q>=3 one such transfer from a repeated positive-letter word W^v, v>=2, has nonintegral periodic point for either toll.

This rules out a full repair of the balanced construction, uniformly over its periods and floors. Increasing the number of coordinated changes remains outside its hypotheses.

**Dependency roles.** [[theory/g1_tower/L10762_unit_toll_exact_closure/_index|L10762 supplies rotation invariance and exact integer closure]]; [[theory/g1_tower/L10763_balanced_unit_toll_denominator/_index|L10763 supplies the mechanical rotation relation]]; [[theory/g1_tower/L10764_paired_doubling_cofactor_obstruction/_index|L10764 supplies injectivity of the word numerator]]; [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 supplies the two-sided measure at denominator dt]].

**Standing.** Proved, tier 0: an author-recorded argument, with deterministic exact counterexample checks. No independent whole-statement examination or Lean verification is claimed.

**How to verify.** Read [_proof.md](_proof.md), then run from the repository root `uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/periodic_structure/evidence/main.py`. The shared evidence page states its finite coverage; the computations do not certify the all-parameter theorem.

## Roadmap

The stated proof has no remaining mathematical gap. [[research/spine_potential/g1_tower_kill_l527/periodic_structure/_index|The periodic-construction sketch]] records the broader open supplier and the exact scope of this result.
