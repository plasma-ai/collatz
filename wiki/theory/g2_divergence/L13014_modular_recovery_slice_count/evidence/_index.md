---
name: theory/g2_divergence/L13014_modular_recovery_slice_count/evidence
title: "Evidence for L13014"
desc: "Exact reproducible checks for the computational clauses of L13014."
tags: []
sources: []
created: 2026-10-30T13:50:00Z
updated: 2026-10-30T14:12:40Z
---

# Evidence for L13014

[[theory/g2_divergence/L13014_modular_recovery_slice_count/_index|..]]

[[theory/g2_divergence/L13014_modular_recovery_slice_count/evidence/main.py|main.py]]: ...

***

Default and `--quick` have identical finite coverage:3040 explicit parameter slices and the exact thin-window positive example, with integers and fractions, in a few seconds. The quantified theorem is proved in prose. No statistical uniformity, source acquisition or whole-orbit conclusion is checked.

`main.py` uses the shared Checker and propagates all failed obligations through a nonzero exit, including under `python -O`. Outputs stay in ignored `output/`; saved success output is not evidence.
