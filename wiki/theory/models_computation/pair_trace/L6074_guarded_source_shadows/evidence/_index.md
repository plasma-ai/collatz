---
name: theory/models_computation/pair_trace/L6074_guarded_source_shadows/evidence
desc: "Exact guards, smaller-source recipes, complete finite inverse maxima and control-map tests."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T20:08:58Z
---

# theory/models_computation/pair_trace/L6074_guarded_source_shadows/evidence

[[theory/models_computation/pair_trace/L6074_guarded_source_shadows/_index|..]]

[[theory/models_computation/pair_trace/L6074_guarded_source_shadows/evidence/main.py|main.py]]: ...

***

The entry point checks the two conditional source constructions, all four unequal-head recipes, and the finite normalization limits. It replays 6152 GE shadow transitions and 3060 normalized-source tests, and completes the full pre-contraction atlases of all smaller odd sources for 25 and 82159. It also checks both added ceiling coordinates and the eleven-step copy. All checks use exact integers or rational numbers; no finite test is presented as an infinite-language exclusion.

From the repository root run:

~~~sh
uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6074_guarded_source_shadows/evidence/main.py
~~~

Full and quick modes coincide. Expected runtime is under one minute and
memory below 1 GiB. The repository environment supplies tools.Checker;
all other dependencies are in the standard library. Internal checks use
explicit guards and remain active with Python optimization. Disposable
JSON results go only to ignored output/. No cached success is an input.

Author checks only: no independent review or formal verification is asserted.
