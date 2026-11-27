---
name: research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/source_selected
desc: "Exact anchor frontiers, growing native payments, ordinary-anchor lower bounds and CRT coverage tests."
tags: []
sources: []
created: 2026-10-28T19:00:00Z
updated: 2026-10-28T19:13:28Z
---

# research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/source_selected

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/_index|..]]

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/source_selected/main.py|main.py]]: ...

***

Run `uv run --no-sync python` followed by this directory's `main.py`
from the repository root. The default rebuilds every required finite
object and runs all five groups, including both bounded cylinder censuses.
The mathematical reductions and limitations are in
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/source_selected_words|the source-selected word argument]].
The fixed source parameters come from the sibling
`native_exit/assets/native_inputs.json`; no disposable success file is an input
unless its producer has run in the same invocation. Exact words and CRT
witnesses are regenerated from the stated formulas.

The two arithmetic frontier implementations and the separately composed
forward-word replay are author evidence. They do not confer an independent
verification tier. Default runtime is below a minute; only Python integers,
Fractions and the repository harness are required. Generated products stay
under ignored `output/`.
