---
name: theory/models_computation/weak_proper_interpretations/L8285_period_three_covariance_obstruction/evidence
desc: "Solver-free exact replay with finite coverage and explicit mathematical limits."
tags: []
sources: []
created: 2026-10-27T18:00:00Z
updated: 2026-12-04T04:00:12Z
---

# theory/models_computation/weak_proper_interpretations/L8285_period_three_covariance_obstruction/evidence

[[theory/models_computation/weak_proper_interpretations/L8285_period_three_covariance_obstruction/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L8285_period_three_covariance_obstruction/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python wiki/theory/models_computation/weak_proper_interpretations/L8285_period_three_covariance_obstruction/evidence/main.py`
from the repository root. Adding `-O` after `python` retains every check.
Expected runtime is under one minute. The shared `tools.Checker` is the
only repository dependency; local helpers use Python's standard library,
exact integers and rational arithmetic. Inputs resolve relative to this
folder. Reproducible products go only to ignored `output/`.

The required leg `covariance.py` checks The 34 positive rational edge weights, literal successors, every first- and second-moment entry, length balance, and 4,096 universal state identities in Q[X]/(X^4-X). The rational witness is sufficient; no floating solver or cached output is used. The infinite feature grouping and bounded-odd argument remain written proof obligations.

Failure raises an exception or fails a shared Checker obligation, returning
nonzero even under optimized Python. The proof has author standing only;
successful execution is not independent review or a whole-target result.

`assets/README.md` describes the files in `assets/`.
