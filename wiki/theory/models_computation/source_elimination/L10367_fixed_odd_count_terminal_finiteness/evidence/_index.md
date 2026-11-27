---
name: theory/models_computation/source_elimination/L10367_fixed_odd_count_terminal_finiteness/evidence
title: "Exact terminal arithmetic evidence"
desc: "Recompute the owning claim's exact witnesses and finite reductions."
tags: []
sources: []
created: 2026-10-28T08:40:00Z
updated: 2026-10-28T08:57:21Z
---

# Exact terminal arithmetic evidence

[[theory/models_computation/source_elimination/L10367_fixed_odd_count_terminal_finiteness/_index|..]]

[[theory/models_computation/source_elimination/L10367_fixed_odd_count_terminal_finiteness/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python wiki/theory/models_computation/source_elimination/L10367_fixed_odd_count_terminal_finiteness/evidence/main.py

The entry point invokes the shared terminal arithmetic checker, selecting
carry_recursion. It propagates failure and preserves Python's optimization mode.
The analytic inputs and all-parameter deductions are in the owning proof;
the executable checks do not reconstruct the published theorems.
