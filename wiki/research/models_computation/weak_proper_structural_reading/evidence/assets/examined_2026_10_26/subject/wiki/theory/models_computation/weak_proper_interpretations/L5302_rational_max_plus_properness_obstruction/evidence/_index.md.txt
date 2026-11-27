---
name: theory/models_computation/weak_proper_interpretations/L5302_rational_max_plus_properness_obstruction/evidence
desc: "Exact finite sparse-marker, centered-return, and simultaneous-component tests."
tags: []
sources: []
created: 2026-10-26T16:48:23Z
updated: 2026-10-26T16:48:23Z
---

# theory/models_computation/weak_proper_interpretations/L5302_rational_max_plus_properness_obstruction/evidence

[[theory/models_computation/weak_proper_interpretations/L5302_rational_max_plus_properness_obstruction/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L5302_rational_max_plus_properness_obstruction/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/theory/models_computation/weak_proper_interpretations/L5302_rational_max_plus_properness_obstruction/evidence/main.py
```

The default and `--quick` run the same deterministic suite. It covers all
nonkilling strongly connected two-state Boolean support pairs with four
seeded signed assignments per pair: 392 assignments and 102616 row tests.
It also computes exact rational stationary means for 100 seeded full-support
examples, centers their weights, and checks return powers. A seven-state
example combines scalar, permutation, full-support, killable, and forward-crossing
components over 100 powers of the common period fttfttff; its first value
is 50 and the subsequent tested values are 52.

Dependencies are the shared `tools` harness, Python exact integers and
fractions, and SymPy rational linear algebra. Runtime is on the scale of
seconds to a minute. All proof obligations use explicit failure paths and
remain checked under `python -O`. These cases test the mechanisms; they do
not certify the unbounded-dimensional theorem, which depends on the written
conditional argument. Outputs under `output/` are disposable.
