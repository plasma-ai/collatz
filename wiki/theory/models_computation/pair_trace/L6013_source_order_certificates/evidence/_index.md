---
name: theory/models_computation/pair_trace/L6013_source_order_certificates/evidence
desc: "Exact finite equations certify eleven unbounded binary progressions; rational and cycle controls delimit the source-order conclusion."
tags: []
sources: []
created: 2026-10-26T17:00:00Z
updated: 2026-10-26T17:20:19Z
---

# theory/models_computation/pair_trace/L6013_source_order_certificates/evidence

[[theory/models_computation/pair_trace/L6013_source_order_certificates/_index|..]]

[[theory/models_computation/pair_trace/L6013_source_order_certificates/evidence/main.py|main.py]]: ...

***

Run from the repository root:

~~~sh
uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6013_source_order_certificates/evidence/main.py
~~~

Both modes run the full check. Integer and rational arithmetic use
only the standard library and repository tools; runtime is normally
seconds, with no output files. An unfinished source glide fails the
check rather than truncating the inverse search. Every check survives
optimized Python.

The exact inputs name the eleven bases and their \(T,D,H\).
For each, the program recomputes the whole coefficient glide, the
nearby source glides, and every candidate parameter equation. Their
lack of nonnegative integer solutions supplies the all-parameter
conclusion, in conjunction with the written theorem. Five sample
parameters separately replay the parity-lifting formula.

The program also checks the carry criterion's precise uncovered
times, the 56-symbol equal-clock collision, and the rational
larger-source gain. The \(5x+1\) cycle through 13 passes the binary
certificate: source exclusion does not imply a gain or convergence.
