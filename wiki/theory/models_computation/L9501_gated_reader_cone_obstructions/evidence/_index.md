---
name: theory/models_computation/L9501_gated_reader_cone_obstructions/evidence
title: "Five exact gated cone certificates"
desc: "Integer replay of all feature columns, literal guards, native controls and unresolved branching-core pruning."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T17:09:44Z
---

# Five exact gated cone certificates

[[theory/models_computation/L9501_gated_reader_cone_obstructions/_index|..]]

[[theory/models_computation/L9501_gated_reader_cone_obstructions/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/theory/models_computation/L9501_gated_reader_cone_obstructions/evidence/main.py
```

Quick mode has full coverage. The driver uses integers and Fractions with
the shared harness, imports no optimizer, and retains checks under Python
optimization. Expected runtime is a few seconds.

The five dual assets named in the proof contain complete rational weights
and literal edges. The checker verifies feature counts, positive normalized
weights, every column inequality and all composed ordinary-input guards.
Extension to finite lexicographic tuples is the proof on the owner.

`assets/branching_cores.json` retains two instances for the larger 16392-column
bank, with 339 and 640 initial constraints. Every pruning witness is a column
nonnegative on all remaining edges and positive on rows it removes. Any
nonnegative dual vanishes on those rows. The verified remaining counts are
331 and639. Pruning does not decide feasibility; both instances remain open.

Native 3n-1 cycles through 5 and17 and 5n+1 cycles through 13 and17 retain
positive odd margins, defeating complete all-edge descent claims. The
excluded fixed point nu=1 and 816 finite exit-depth identities are additional
domain controls. None turns the bounded exclusions into a convergence proof.
