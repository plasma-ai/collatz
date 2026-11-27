---
name: theory/models_computation/pair_trace/L6027_monotone_guarded_code_graft/evidence
desc: "Full guards and exact partition checks for monotone and localized inverse-code grafts."
tags: []
sources: []
created: 2026-10-27T02:50:00Z
updated: 2026-10-27T03:09:13Z
---

# theory/models_computation/pair_trace/L6027_monotone_guarded_code_graft/evidence

[[theory/models_computation/pair_trace/L6027_monotone_guarded_code_graft/_index|..]]

[[theory/models_computation/pair_trace/L6027_monotone_guarded_code_graft/evidence/main.py|main.py]]: ...

***

Run the complete deterministic check from the repository root:

```sh
uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6027_monotone_guarded_code_graft/evidence/main.py
```

Both default and quick mode run the full stated finite check. It uses
Python integers and exact fractions, normally finishes within seconds,
and writes no output files. Failure is nonzero even under Python `-O`.
The shared local implementation is in the guarded-head research
owner's `evidence/util/` directory; no private paths or source
transcriptions are executable inputs.

The input `assets/base_code.json` is the numerical certificate from
Applegate--Lagarias, arXiv:math/0103054v1, Table 2, preprint p. 11:
residues are stored as integers, together with ternary depth and inverse
binary words. The displayed rows were checked against the page image.
The code independently verifies every full guard, source unit, prefix
exclusion and count bound, and the disjoint partition of Haar mass 2/3.
It reconstructs the 1567/703 witness, both monotone grafts and the
localized 2287 graft, checks five full source lifts and 1127 old finite
heads. The all-endpoint inclusion and cofinality follow from the proof,
not finite samples. No library text or unexamined outside theorem is
an executable premise.

A separate implementation completes all 1524 possible unit sources
below 2287, checks the nine high-clock heads and their shared inverse
prefix, and recovers the exact unit maximum. This establishes the
old code's all-length miss at that endpoint by the written source
bound. It also replays the full guarded family at six lift parameters
and the two map controls; it is an author check, not an independent
verification tier.

These are author checks. They confer no independent tier; infinite
quantifiers and all-length reductions use the written argument.
