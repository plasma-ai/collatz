---
name: theory/models_computation/annular_gluing/L5001_anchored_boundary_tightness/evidence
title: "L5001 exact evidence"
desc: "Exact finite witnesses and checks for L5001, delegated to the self-contained annular evidence implementation."
tags: []
sources: []
created: 2026-10-26T06:28:43Z
updated: 2026-10-26T06:28:43Z
---

# L5001 exact evidence

[[theory/models_computation/annular_gluing/L5001_anchored_boundary_tightness/_index|..]]

[[theory/models_computation/annular_gluing/L5001_anchored_boundary_tightness/evidence/main.py|main.py]]: ...

***

Run this directory's `main.py` from the repository root with
`uv run --no-sync python`. It executes the L5001 scope of the
[[research/models_computation/annular_gluing/evidence/_index|shared annular evidence]], using only retained code
and exact inline witnesses. That page states the checked ranges, runtime,
arithmetic, and limits. Outputs are regenerated in the shared ignored
`evidence/output/` directory. Failure is nonzero even under `python -O`.

The entry point checks finite instances; the universal proof or refutation
remains the written mathematical argument. No cached success is consumed.
