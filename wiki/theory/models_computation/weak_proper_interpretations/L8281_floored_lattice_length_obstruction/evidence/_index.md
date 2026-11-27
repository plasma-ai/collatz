---
name: theory/models_computation/weak_proper_interpretations/L8281_floored_lattice_length_obstruction/evidence
desc: "Solver-free exact replay with finite coverage and explicit mathematical limits."
tags: []
sources: []
created: 2026-10-27T18:00:00Z
updated: 2026-10-27T18:13:17Z
---

# theory/models_computation/weak_proper_interpretations/L8281_floored_lattice_length_obstruction/evidence

[[theory/models_computation/weak_proper_interpretations/L8281_floored_lattice_length_obstruction/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L8281_floored_lattice_length_obstruction/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python wiki/theory/models_computation/weak_proper_interpretations/L8281_floored_lattice_length_obstruction/evidence/main.py`
from the repository root. Adding `-O` after `python` retains every check.
Expected runtime is under one minute. The shared `tools.Checker` is the
only repository dependency; local helpers use Python's standard library,
exact integers and rational arithmetic. Inputs resolve relative to this
folder. Reproducible products go only to ignored `output/`.

The required leg `interfaces.py` checks 2,400 separated-rate tangent identities over fixed-seed integer inputs, 1,016 literal full-suffix segments for both signs of 3x+/-1, seven tied-policy counterexamples, and bounded control cycles. It does not test the asymptotic spectral theorem, the fair-word limit, or the probabilistic counting proof.

Failure raises an exception or fails a shared Checker obligation, returning
nonzero even under optimized Python. The proof has author standing only;
successful execution is not independent review or a whole-target result.
