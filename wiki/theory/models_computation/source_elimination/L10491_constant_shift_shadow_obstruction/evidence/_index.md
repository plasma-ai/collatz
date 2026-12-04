---
name: theory/models_computation/source_elimination/L10491_constant_shift_shadow_obstruction/evidence
desc: "Independent rational and integer reconstructions of the fixed-shift cutoff and all 1022 cases in L10491."
tags: []
sources: []
created: 2026-10-28T14:57:24Z
updated: 2026-12-03T23:31:41Z
---

# theory/models_computation/source_elimination/L10491_constant_shift_shadow_obstruction/evidence

[[theory/models_computation/source_elimination/L10491_constant_shift_shadow_obstruction/_index|..]]

[[theory/models_computation/source_elimination/L10491_constant_shift_shadow_obstruction/evidence/main.py|main.py]]: ...

***

`main.py` runs the group `nearby` of the shared checker
`wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/native_exit/main.py`,
with the fresh-input checks that group depends on, and returns that
checker's exit status, also under `-O`. From the repository root run
`uv run --no-sync python` with the path of this folder's `main.py`.
