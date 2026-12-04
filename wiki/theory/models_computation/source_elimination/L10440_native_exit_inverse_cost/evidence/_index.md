---
name: theory/models_computation/source_elimination/L10440_native_exit_inverse_cost/evidence
desc: "Complete finite power query and exact inequalities supporting the native inverse cost bound in L10440."
tags: []
sources: []
created: 2026-10-28T14:57:24Z
updated: 2026-12-03T23:31:41Z
---

# theory/models_computation/source_elimination/L10440_native_exit_inverse_cost/evidence

[[theory/models_computation/source_elimination/L10440_native_exit_inverse_cost/_index|..]]

[[theory/models_computation/source_elimination/L10440_native_exit_inverse_cost/evidence/main.py|main.py]]: ...

***

`main.py` runs the group `exit` of the shared checker
`wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/native_exit/main.py`,
with the fresh-input checks that group depends on, and returns that
checker's exit status, also under `-O`. From the repository root run
`uv run --no-sync python` with the path of this folder's `main.py`.
