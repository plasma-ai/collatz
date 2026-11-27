---
name: theory/g2_divergence/L13010_supported_contraction_preparation/evidence
title: "Evidence for L13010"
desc: "Exact reproducible checks for the computational clauses of L13010."
tags: []
sources: []
created: 2026-10-30T13:50:00Z
updated: 2026-10-30T14:12:40Z
---

# Evidence for L13010

[[theory/g2_divergence/L13010_supported_contraction_preparation/_index|..]]

[[theory/g2_divergence/L13010_supported_contraction_preparation/evidence/main.py|main.py]]: ...

***

Default and `--quick` both rebuild the45305-triple enclosing bank and its61 supported triples, then independently replay the21- and18-exchange schedules. Runtime is about90 seconds on one thread. Exact integers and fractions are used; the explicit ratios are retained in the checker. No saved bank or success flag is consumed.

`main.py` uses the shared Checker and propagates all failed obligations through a nonzero exit, including under `python -O`. Outputs stay in ignored `output/`; saved success output is not evidence.
