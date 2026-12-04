---
name: theory/models_computation/weak_proper_interpretations/L8282_affine_quadratic_finite_fit_failure/evidence
desc: "Solver-free exact replay with finite coverage and explicit mathematical limits."
tags: []
sources: []
created: 2026-10-27T18:00:00Z
updated: 2026-12-04T04:00:12Z
---

# theory/models_computation/weak_proper_interpretations/L8282_affine_quadratic_finite_fit_failure/evidence

[[theory/models_computation/weak_proper_interpretations/L8282_affine_quadratic_finite_fit_failure/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L8282_affine_quadratic_finite_fit_failure/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python wiki/theory/models_computation/weak_proper_interpretations/L8282_affine_quadratic_finite_fit_failure/evidence/main.py`
from the repository root. Adding `-O` after `python` retains every check.
Expected runtime is under one minute. The shared `tools.Checker` is the
only repository dependency; local helpers use Python's standard library,
exact integers and rational arithmetic. Inputs resolve relative to this
folder. Reproducible products go only to ignored `output/`.

The required leg `fixture.py` checks The exact rational model, 41 native edges and the two exact finite-segment comparisons 27->445 (23 steps), 41->167 (25 steps), the failure 20->10, the strict infinity-norm bound for the 29th odd matrix power, the first all-ones failure through k=69, and three bounded control cycles. No finite fit is interpreted as universal weakness.

Failure raises an exception or fails a shared Checker obligation, returning
nonzero even under optimized Python. The proof has author standing only;
successful execution is not independent review or a whole-target result.

`assets/README.md` describes the files in `assets/`.
