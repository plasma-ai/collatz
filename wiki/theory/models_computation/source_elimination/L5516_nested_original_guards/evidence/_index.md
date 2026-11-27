---
name: theory/models_computation/source_elimination/L5516_nested_original_guards/evidence
desc: "Exact rational cycles, native word identities, positive original guards and controls."
tags: []
sources: []
created: 2026-10-28T01:40:00Z
updated: 2026-10-28T01:43:56Z
---

# theory/models_computation/source_elimination/L5516_nested_original_guards/evidence

[[theory/models_computation/source_elimination/L5516_nested_original_guards/_index|..]]

[[theory/models_computation/source_elimination/L5516_nested_original_guards/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python wiki/theory/models_computation/source_elimination/L5516_nested_original_guards/evidence/main.py`.
The shared checker reconstructs finite rational cycles, affine coefficients,
all eight noncovering branches, original binary logarithms and their guards,
the nested mergers and returns, complete short-window comparisons, and the
four native positive control cycles. Inputs are retained in
`wiki/research/models_computation/recursive_source_guards/evidence/assets/nested_*.json`.
The corresponding helpers are in that evidence directory's `util/`.
Integer and rational arithmetic is exact; no enormous 3^A is materialized.
The default is the full check, normally under one minute and 4 GiB.
Failures are nonzero under optimized Python. No Lean, external source,
statistical inference, or independently verified standing is used.
Finite checks support infinite claims only through the displayed cycle and
affine reductions; global coverage remains open.
