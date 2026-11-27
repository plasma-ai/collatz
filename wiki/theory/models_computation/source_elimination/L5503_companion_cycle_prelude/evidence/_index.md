---
name: theory/models_computation/source_elimination/L5503_companion_cycle_prelude/evidence
desc: "Exact original lifts, both native paths, all source ranks, signed boundaries and native control cycles."
tags: []
sources: []
created: 2026-10-27T17:35:00Z
updated: 2026-10-27T17:43:11Z
---

# theory/models_computation/source_elimination/L5503_companion_cycle_prelude/evidence

[[theory/models_computation/source_elimination/L5503_companion_cycle_prelude/_index|..]]

[[theory/models_computation/source_elimination/L5503_companion_cycle_prelude/evidence/main.py|main.py]]: ...

***

From the repository root run:

    uv run --no-sync python wiki/theory/models_computation/source_elimination/L5503_companion_cycle_prelude/evidence/main.py

The driver constructs exact originals for r=24 through40 and r=42,64,128,
with three lifts each. It checks native words, all intermediate source
ranks, exact companion eligibility, the signed boundary and all four
control cycles. The universal inequalities and original progression are
proved in the owning proof; these samples do not stand for them.
Arithmetic is exact integer and rational arithmetic with the shared Checker.
The deterministic run needs no external inputs and normally finishes within
a few seconds.
