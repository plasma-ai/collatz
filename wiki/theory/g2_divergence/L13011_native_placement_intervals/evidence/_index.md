---
name: theory/g2_divergence/L13011_native_placement_intervals/evidence
title: "Evidence for L13011"
desc: "Exact reproducible checks for the computational clauses of L13011."
tags: []
sources: []
created: 2026-10-30T13:50:00Z
updated: 2026-10-30T14:12:40Z
---

# Evidence for L13011

[[theory/g2_divergence/L13011_native_placement_intervals/_index|..]]

[[theory/g2_divergence/L13011_native_placement_intervals/evidence/main.py|main.py]]: ...

***

Default and `--quick` have identical coverage. The program checks both native denominator formulae, the44 all-k exclusion certificates, exact placement grids and complete row/price/support replays for both positive schedules. It takes under a second on one thread and imports the explicit ratio checker retained with L13010. The general interval theorem is proved in prose.

`main.py` uses the shared Checker and propagates all failed obligations through a nonzero exit, including under `python -O`. Outputs stay in ignored `output/`; saved success output is not evidence.
