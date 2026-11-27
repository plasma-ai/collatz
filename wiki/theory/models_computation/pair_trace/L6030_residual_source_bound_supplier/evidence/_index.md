---
name: theory/models_computation/pair_trace/L6030_residual_source_bound_supplier/evidence
desc: "Complete positive unit source pools refute source-bound supply at 31 and 41."
tags: []
sources: []
created: 2026-10-27T02:50:00Z
updated: 2026-10-27T03:09:13Z
---

# theory/models_computation/pair_trace/L6030_residual_source_bound_supplier/evidence

[[theory/models_computation/pair_trace/L6030_residual_source_bound_supplier/_index|..]]

[[theory/models_computation/pair_trace/L6030_residual_source_bound_supplier/evidence/main.py|main.py]]: ...

***

Run the complete deterministic check from the repository root:

```sh
uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6030_residual_source_bound_supplier/evidence/main.py
```

Both default and quick mode run the full stated finite check. It uses
Python integers and exact fractions, normally finishes within seconds,
and writes no output files. Failure is nonzero even under Python `-O`.
The shared local implementation is in the guarded-head research
owner's `evidence/util/` directory; no private paths or source
transcriptions are executable inputs.

Every positive unit source below 31 and below 41 is followed until
its actual repeat, required to be in the trivial cycle; an unresolved
trajectory fails the check. The exact source bound and positive-cycle
argument cover all incoming lengths. No finite inverse-depth cutoff
is substituted for that reduction, and no all-time statement about
the original source is inferred.

These are author checks. They confer no independent tier; infinite
quantifiers and all-length reductions use the written argument.
