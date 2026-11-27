---
name: research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/native_exit
desc: "Rebuilt exact native words, original-price certificates, finite exit obstructions and binary-code first tests."
tags: []
sources: []
created: 2026-10-28T14:57:24Z
updated: 2026-10-28T14:57:24Z
---

# research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/native_exit

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/_index|..]]

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/native_exit/main.py|main.py]]: ...

***

Run `uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/native_exit/main.py`
from the repository root. The six selectable groups are `waiting`, `exit`,
`nearby`, `repairs`, `calibration` and `ge_bin`; `--only` selects one with
its fresh input producer. The default runs all22 components sequentially,
using exact integers and fractions, ordinarily within two minutes and1GiB.
The entry point propagates failure and keeps obligations active under `-O`.

The retained integers and words are in `assets/native_inputs.json`.
`util/runtime.py` explicitly reuses the corpus module
`wiki/research/models_computation/recursive_source_guards/evidence/util/steering_core.py`
for native pair transitions and word
composition. This dependency is read from the checkout, not a local cache.
All intermediate certificates are rebuilt under ignored `output/` before
consumption. No retained PASS log is evidence.

The recorded proofs supply the infinite waiting-family, all-shift and
all-word deductions. The finite replays alone do not prove convergence,
all-original price coverage or GE_bin.
