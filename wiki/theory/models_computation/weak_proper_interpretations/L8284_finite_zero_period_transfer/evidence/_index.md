---
name: theory/models_computation/weak_proper_interpretations/L8284_finite_zero_period_transfer/evidence
desc: "Solver-free exact replay with finite coverage and explicit mathematical limits."
tags: []
sources: []
created: 2026-10-27T18:00:00Z
updated: 2026-10-27T18:13:17Z
---

# theory/models_computation/weak_proper_interpretations/L8284_finite_zero_period_transfer/evidence

[[theory/models_computation/weak_proper_interpretations/L8284_finite_zero_period_transfer/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L8284_finite_zero_period_transfer/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python wiki/theory/models_computation/weak_proper_interpretations/L8284_finite_zero_period_transfer/evidence/main.py`
from the repository root. Adding `-O` after `python` retains every check.
Expected runtime is under one minute. The shared `tools.Checker` is the
only repository dependency; local helpers use Python's standard library,
exact integers and rational arithmetic. Inputs resolve relative to this
folder. Reproducible products go only to ignored `output/`.

The required leg `pump.py` checks 128 native three-step period-four transfer segments starting with b=16, every residue of b modulo four, and 4,096 checks of the state expansion in Z[X]/(X^5-X). The symbolic separation argument proves all larger b; the replay is not an exhaustive all-length check. Nilpotent and idempotent finite checks are retained with L8283.

Failure raises an exception or fails a shared Checker obligation, returning
nonzero even under optimized Python. The proof has author standing only;
successful execution is not independent review or a whole-target result.
