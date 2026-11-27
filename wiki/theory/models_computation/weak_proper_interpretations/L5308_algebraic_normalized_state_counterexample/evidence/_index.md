---
name: theory/models_computation/weak_proper_interpretations/L5308_algebraic_normalized_state_counterexample/evidence
desc: "Exact algebraic row updates, bounds, and distinctness on a finite rotation prefix."
tags: []
sources: []
created: 2026-10-26T16:48:23Z
updated: 2026-10-26T16:48:23Z
---

# theory/models_computation/weak_proper_interpretations/L5308_algebraic_normalized_state_counterexample/evidence

[[theory/models_computation/weak_proper_interpretations/L5308_algebraic_normalized_state_counterexample/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L5308_algebraic_normalized_state_counterexample/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/theory/models_computation/weak_proper_interpretations/L5308_algebraic_normalized_state_counterexample/evidence/main.py
```

The default and `--quick` both check 5000 selected row updates and 2929
distinct normalized states immediately after F markers. Elements of
Q(sqrt(2)) are stored as integer pairs, and order comparisons use exact
integer squares. No floating equality is used. Dependencies are the standard
library and shared `tools` harness; runtime is a few seconds. The finite
prefix supports the calculation, while the irrational-rotation proof supplies
infinitude. Outputs under `output/` are disposable.
