---
name: theory/models_computation/pair_trace/L6017_dense_run_source_order/evidence
desc: "Exact variable-run and periodic integer replays test the potential, the sole larger candidate, and the plus-five control."
tags: []
sources: []
created: 2026-10-26T20:00:00Z
updated: 2026-10-26T20:04:31Z
---

# theory/models_computation/pair_trace/L6017_dense_run_source_order/evidence

[[theory/models_computation/pair_trace/L6017_dense_run_source_order/_index|..]]

[[theory/models_computation/pair_trace/L6017_dense_run_source_order/evidence/main.py|main.py]]: ...

***

From the repository root:

~~~sh
uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6017_dense_run_source_order/evidence/main.py
~~~

Both modes check 258 varying-run fixtures and 75 periodic
specializations, normally in seconds. The driver uses the
retained L6016 exact trajectory helper, standard-library
arithmetic, and the repository tools package. It writes no files.

The fixtures vary run length, repetition, and binary lift.
Each replay checks its actual positive integer parity word,
every potential inequality, and the only possible larger odd
source's head. The full-language conclusion uses the written
proof, not a finite extrapolation. No assertion that this
language excludes all short-count gains is tested or assumed.
