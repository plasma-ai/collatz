---
name: theory/models_computation/pair_trace/L6080_inverse_first_crossing/evidence
desc: "Exact first-crossing words and signed endpoint residue unions."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T01:44:29Z
---

# theory/models_computation/pair_trace/L6080_inverse_first_crossing/evidence

[[theory/models_computation/pair_trace/L6080_inverse_first_crossing/_index|..]]

[[theory/models_computation/pair_trace/L6080_inverse_first_crossing/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6080_inverse_first_crossing/evidence/main.py
```

Expected runtime: a few seconds, under 2 GiB. Full and quick modes coincide.
Dependencies are the standard library and the repository Checker harness.
Checks use exact integers and rational arithmetic; failures exit nonzero
also under Python optimization. All first crossings at K=2,3,4,6,8 with at most six odd branches for d=3 and four for d=5, for both signs.

The source code recomputes every obligation. Cached output is disposable.
Finite tests do not prove a cofinal supplier, a divergent orbit, or the
Collatz conjecture. No independent verification is asserted.
