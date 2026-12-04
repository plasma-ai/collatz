---
name: theory/models_computation/source_elimination/L10439_native_waiting_payment/evidence
desc: "Exact native replay, donor identities and arbitrary-wait family calibrations for L10439."
tags: []
sources: []
created: 2026-10-28T14:57:24Z
updated: 2026-12-03T23:31:41Z
---

# theory/models_computation/source_elimination/L10439_native_waiting_payment/evidence

[[theory/models_computation/source_elimination/L10439_native_waiting_payment/_index|..]]

[[theory/models_computation/source_elimination/L10439_native_waiting_payment/evidence/main.py|main.py]]: ...

***

`main.py` runs the group `waiting` of the shared checker
`wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/native_exit/main.py`,
with the fresh-input checks that group depends on, and returns that
checker's exit status, also under `-O`. From the repository root run
`uv run --no-sync python` with the path of this folder's `main.py`.
