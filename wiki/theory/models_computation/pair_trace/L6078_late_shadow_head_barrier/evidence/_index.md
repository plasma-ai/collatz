---
name: theory/models_computation/pair_trace/L6078_late_shadow_head_barrier/evidence
desc: "Exact arithmetic checks of the retained words, guards, constants and controls."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T22:46:53Z
---

# theory/models_computation/pair_trace/L6078_late_shadow_head_barrier/evidence

[[theory/models_computation/pair_trace/L6078_late_shadow_head_barrier/_index|..]]

[[theory/models_computation/pair_trace/L6078_late_shadow_head_barrier/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6078_late_shadow_head_barrier/evidence/main.py
```

The standard library and the shared `tools.Checker` are the only dependencies.
Full and quick modes coincide; the check normally takes under one minute and
less than 1 GiB. Inputs resolve relative to this entry point. Disposable
results go to ignored `output/`.

The program checks the complete off-cycle terminal lists and their trajectories, every exact
constant certificate, and 1600 rational first-wrong-parity checks. It uses exact integers and rational
arithmetic, and fails with a nonzero exit under optimization as well.
The proof supplies the all-order implications. These tests establish neither
convergence nor coverage for every original integer.
