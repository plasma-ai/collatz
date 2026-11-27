---
name: theory/models_computation/pair_trace/L6028_unchanged_prefix_cancellation_limit/evidence
desc: "Exact transported cancellation, denominator lattice, legal suffixes and multiplier-specific guards."
tags: []
sources: []
created: 2026-10-27T02:50:00Z
updated: 2026-10-27T03:09:13Z
---

# theory/models_computation/pair_trace/L6028_unchanged_prefix_cancellation_limit/evidence

[[theory/models_computation/pair_trace/L6028_unchanged_prefix_cancellation_limit/_index|..]]

[[theory/models_computation/pair_trace/L6028_unchanged_prefix_cancellation_limit/evidence/main.py|main.py]]: ...

***

Run the complete deterministic check from the repository root:

```sh
uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6028_unchanged_prefix_cancellation_limit/evidence/main.py
```

Both default and quick mode run the full stated finite check. It uses
Python integers and exact fractions, normally finishes within seconds,
and writes no output files. Failure is nonzero even under Python `-O`.
The shared local implementation is in the guarded-head research
owner's `evidence/util/` directory; no private paths or source
transcriptions are executable inputs.

The actual source 27 is checked through time 59 with every legal
suffix of each transported cancellation candidate. The exact lattice,
full source formula and price are recomputed. The three/five carry
identity is checked at k=2,...,24 and four positive binary lifts,
including a large lift; the five-map guard fails modulo five.
A finite special-source screen and ten complete-source first-gain
calibrations are exploratory context, not universal coverage. The
eventual limitation is conditional on finite completion and follows
from the proof, not the finite grids.

These are author checks. They confer no independent tier; infinite
quantifiers and all-length reductions use the written argument.
