---
name: theory/models_computation/annular_gluing/L5003_unbounded_additive_logarithmic_delay/evidence
title: "L5003 exact evidence"
desc: "Exact finite witnesses and checks for L5003, delegated to the self-contained annular evidence implementation."
tags: []
sources: []
created: 2026-10-26T06:28:43Z
updated: 2026-10-26T06:28:43Z
---

# L5003 exact evidence

[[theory/models_computation/annular_gluing/L5003_unbounded_additive_logarithmic_delay/_index|..]]

[[theory/models_computation/annular_gluing/L5003_unbounded_additive_logarithmic_delay/evidence/main.py|main.py]]: ...

***

Run this directory's `main.py` from the repository root with
`uv run --no-sync python`. It executes the L5003 scope of the
[[research/models_computation/annular_gluing/evidence/_index|shared annular evidence]], using only retained code
and exact inline witnesses. That page states the checked ranges, runtime,
arithmetic, and limits. Outputs are regenerated in the shared ignored
`evidence/output/` directory. Failure is nonzero even under `python -O`.

The entry point checks finite instances; the universal proof or refutation
remains the written mathematical argument. No cached success is consumed.
