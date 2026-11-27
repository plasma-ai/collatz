---
name: theory/models_computation/annular_gluing/L5011_shifted_window_descent_sixteen/evidence
title: "Evidence for L5011"
desc: "Finite checks of the open coefficient-sixteen rank predicate; no universal rank assertion is certified."
tags: []
sources: []
created: 2026-10-26T15:00:00Z
updated: 2026-10-26T15:25:39Z
---

# Evidence for L5011

[[theory/models_computation/annular_gluing/L5011_shifted_window_descent_sixteen/_index|..]]

[[theory/models_computation/annular_gluing/L5011_shifted_window_descent_sixteen/evidence/main.py|main.py]]: ...

***

Finite checks of the open coefficient-sixteen rank predicate; no universal rank assertion is certified. The implementation and required inputs are in
[[research/models_computation/annular_gluing/finite_horizon/unit_carry/evidence/_index|the unit-carry evidence collection]].
Its scope distinguishes exact finite computations from universal claims.

From the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/annular_gluing/L5011_shifted_window_descent_sixteen/evidence/main.py
```

The default runs every obligation assigned to this claim. Integer and
`Fraction` arithmetic decide comparisons; failure exits nonzero even
under `python -O`. The source-residue exclusion remains open.
