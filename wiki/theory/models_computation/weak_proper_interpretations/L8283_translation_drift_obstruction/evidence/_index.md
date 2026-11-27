---
name: theory/models_computation/weak_proper_interpretations/L8283_translation_drift_obstruction/evidence
desc: "Solver-free exact replay with finite coverage and explicit mathematical limits."
tags: []
sources: []
created: 2026-10-27T18:00:00Z
updated: 2026-10-27T18:13:17Z
---

# theory/models_computation/weak_proper_interpretations/L8283_translation_drift_obstruction/evidence

[[theory/models_computation/weak_proper_interpretations/L8283_translation_drift_obstruction/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L8283_translation_drift_obstruction/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python wiki/theory/models_computation/weak_proper_interpretations/L8283_translation_drift_obstruction/evidence/main.py`
from the repository root. Adding `-O` after `python` retains every check.
Expected runtime is under one minute. The shared `tools.Checker` is the
only repository dependency; local helpers use Python's standard library,
exact integers and rational arithmetic. Inputs resolve relative to this
folder. Reproducible products go only to ignored `output/`.

The required leg `tail_checks.py` checks 1,280 rational tail-interface checks, the positive scalar cycle, eight nilpotent reset segments, 128 idempotent transfers, 4,096 singular-boundary states and 63 all-ones failures, plus three bounded control cycles. These finite identities do not replace the all-tail recurrence proof.

Failure raises an exception or fails a shared Checker obligation, returning
nonzero even under optimized Python. The proof has author standing only;
successful execution is not independent review or a whole-target result.
