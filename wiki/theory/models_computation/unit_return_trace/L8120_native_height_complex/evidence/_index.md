---
name: theory/models_computation/unit_return_trace/L8120_native_height_complex/evidence
title: "Evidence for L8120"
desc: "Exact construction checks and retained inputs for the stated clauses."
created: 2026-10-27T16:48:27Z
updated: 2026-10-27T16:48:27Z
---

# Evidence for L8120

[[theory/models_computation/unit_return_trace/L8120_native_height_complex/_index|..]]

[[theory/models_computation/unit_return_trace/L8120_native_height_complex/evidence/main.py|main.py]]: ...

***

Run from the repository root:

~~~sh
uv run --no-sync python wiki/theory/models_computation/unit_return_trace/L8120_native_height_complex/evidence/main.py
~~~

This delegates to the shared [[research/models_computation/unit_return_trace/evidence/_index|evidence account]] with the clauses `native_complex`. It replays exact inputs and constructions; it does not read cached success output. The shared account states arithmetic, dependencies, runtime, limits, and the role of every asset. Failed obligations exit nonzero, including under `python -O`.
