---
name: theory/g2_divergence/L13012_least_source_component_constraints/evidence
title: "Evidence for L13012"
desc: "Exact reproducible checks for the computational clauses of L13012."
tags: []
sources: []
created: 2026-10-30T13:50:00Z
updated: 2026-10-30T14:12:40Z
---

# Evidence for L13012

[[theory/g2_divergence/L13012_least_source_component_constraints/_index|..]]

[[theory/g2_divergence/L13012_least_source_component_constraints/evidence/main.py|main.py]]: ...

***

Default and `--quick` both reconstruct the two complete convergent orbits, compute their exact tail envelopes, exhaust backward depth60 before descent, and validate the inverse routine against equal-depth forward searches. Exact integer arithmetic takes a few seconds on one thread. The general component-minimality and parity-word arguments are mathematical proofs, with small exact word checks as a diagnostic.

`main.py` uses the shared Checker and propagates all failed obligations through a nonzero exit, including under `python -O`. Outputs stay in ignored `output/`; saved success output is not evidence.
