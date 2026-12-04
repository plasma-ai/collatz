---
name: theory/models_computation/pair_trace/L6082_fixed_shadow_prefix_budget/evidence
desc: "Compressed exact positive-integer source, full parity heads and conductor checks."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T01:44:29Z
---

# theory/models_computation/pair_trace/L6082_fixed_shadow_prefix_budget/evidence

[[theory/models_computation/pair_trace/L6082_fixed_shadow_prefix_budget/_index|..]]

[[theory/models_computation/pair_trace/L6082_fixed_shadow_prefix_budget/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6082_fixed_shadow_prefix_budget/evidence/main.py
```

Expected runtime: under one second, under 2 GiB. Full and quick modes coincide.
Dependencies are the standard library and the repository Checker harness.
Checks use exact integers and rational arithmetic; failures exit nonzero
also under Python optimization. The exact symbolic witness in assets/counterexample.json, its original and donor heads, both complete conductor congruences, primitive contents, terminal orbit and signed controls.

The source code recomputes every obligation. Cached output is disposable.
Finite tests do not prove a cofinal supplier, a divergent orbit, or the
Collatz conjecture. No independent verification is asserted.
