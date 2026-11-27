---
name: theory/models_computation/unit_return_trace/L8125_binary_potential_obstructions/evidence
title: "Evidence for L8125"
desc: "Exact construction checks and retained inputs for the stated clauses."
created: 2026-10-27T16:48:27Z
updated: 2026-10-27T16:48:27Z
---

# Evidence for L8125

[[theory/models_computation/unit_return_trace/L8125_binary_potential_obstructions/_index|..]]

[[theory/models_computation/unit_return_trace/L8125_binary_potential_obstructions/evidence/main.py|main.py]]: ...

***

Run from the repository root:

~~~sh
uv run --no-sync python wiki/theory/models_computation/unit_return_trace/L8125_binary_potential_obstructions/evidence/main.py
~~~

This delegates to the shared [[research/models_computation/unit_return_trace/evidence/_index|evidence account]] with the clauses `window_rank, height_certificate`. It replays exact inputs and constructions; it does not read cached success output. The shared account states arithmetic, dependencies, runtime, limits, and the role of every asset. Failed obligations exit nonzero, including under `python -O`.
