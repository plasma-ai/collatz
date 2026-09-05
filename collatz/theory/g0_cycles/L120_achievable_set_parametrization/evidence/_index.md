---
name: theory/g0_cycles/L120_achievable_set_parametrization/evidence
desc: |
  Machine evidence for L120: exhaustive bijection and evaluator
  checks on three small rungs, evaluator/realizer agreement on
  random displacements at a deeper rung, greedy block-move
  reachability with per-step validity in both directions, and the
  single-move prefix-sum shift algebra, all in exact arithmetic.
tags: []
sources: []
created: 2026-07-23T16:36:51Z
updated: 2026-09-05T00:54:50Z
---

# theory/g0_cycles/L120_achievable_set_parametrization/evidence

[[theory/g0_cycles/L120_achievable_set_parametrization/_index|..]]

[[theory/g0_cycles/L120_achievable_set_parametrization/evidence/main.py|main.py]]: ...

***

`main.py` checks the four parts of the parametrization in exact
integer arithmetic: exhaustive bijection and evaluator agreement on
the rungs (5, 3), (7, 4), (8, 5); evaluator and realizer on random
displacements at the rung (27, 17); greedy block-move reachability
with per-step validity in both directions; and the single-move
prefix-sum shift algebra. Runtime under a second; `--quick` trims
the random counts.
