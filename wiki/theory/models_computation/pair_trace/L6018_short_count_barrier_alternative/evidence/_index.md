---
name: theory/models_computation/pair_trace/L6018_short_count_barrier_alternative/evidence
desc: "Optimization-safe exact exhaustion of short-count gains and equal-clock words accompanies the fixed integer side-survival counterexample."
tags: []
sources: []
created: 2026-10-26T20:00:00Z
updated: 2026-10-26T20:04:31Z
---

# theory/models_computation/pair_trace/L6018_short_count_barrier_alternative/evidence

[[theory/models_computation/pair_trace/L6018_short_count_barrier_alternative/_index|..]]

[[theory/models_computation/pair_trace/L6018_short_count_barrier_alternative/evidence/main.py|main.py]]: ...

***

From the repository root:

~~~sh
uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6018_short_count_barrier_alternative/evidence/main.py
~~~

Both modes run the full exact check, normally in seconds.
The driver retains the source and word as explicit inputs.
It checks each original and side prefix, exhausts the
gain-imposed length bounds for every count from one to 28,
and counts all equal-clock words while maximizing their carry.

The decreasing-count implementation is compared with literal
enumeration on every word of length at most eight. A separate
retained inverse-efficiency solver checks the 28 minimum
lengths at the suffix residues. These are author checks,
not independent verification. State-limit exhaustion fails.
The driver uses standard-library arithmetic, tools, the
L6016 trajectory helper, and the retained inverse-efficiency
helper by repository path; it writes no files.

No computation here excludes heads with more than 28 odd steps.
