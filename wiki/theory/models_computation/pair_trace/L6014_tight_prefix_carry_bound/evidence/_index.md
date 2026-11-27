---
name: theory/models_computation/pair_trace/L6014_tight_prefix_carry_bound/evidence
desc: "All candidate positive-source glides are completed and compared exactly with the tight prefixes of 19567 and 183067."
tags: []
sources: []
created: 2026-10-26T17:00:00Z
updated: 2026-10-26T17:20:19Z
---

# theory/models_computation/pair_trace/L6014_tight_prefix_carry_bound/evidence

[[theory/models_computation/pair_trace/L6014_tight_prefix_carry_bound/_index|..]]

[[theory/models_computation/pair_trace/L6014_tight_prefix_carry_bound/evidence/main.py|main.py]]: ...

***

Run from the repository root:

~~~sh
uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6014_tight_prefix_carry_bound/evidence/main.py
~~~

Both modes run the full integer/rational computation, normally in
seconds, using the standard library and repository tools. No output
files are written. A failed comparison or an uncompleted source
glide raises an error under both ordinary and optimized Python.

The retained exact inputs contain the sources, parity words, stopping
times, ceilings, and carry fractions. The program recomputes them
and then completes every source in the two pools, including the
original source. The all-length conclusion uses the written
source-ceiling and maximizing-prefix argument. No assumed Collatz
convergence or fixed inverse-length cutoff is used.
