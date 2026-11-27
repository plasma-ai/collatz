---
name: theory/models_computation/annular_gluing/L5014_finite_rank_cutoff/evidence
title: "Evidence for L5014"
desc: "Exact enumeration of every nonterminal odd integer below the core-rank cutoff, with full horizon exceptions."
tags: []
sources: []
created: 2026-10-26T15:00:00Z
updated: 2026-10-26T15:25:39Z
---

# Evidence for L5014

[[theory/models_computation/annular_gluing/L5014_finite_rank_cutoff/_index|..]]

[[theory/models_computation/annular_gluing/L5014_finite_rank_cutoff/evidence/main.py|main.py]]: ...

***

Exact enumeration of every nonterminal odd integer below the core-rank cutoff, with full horizon exceptions. The implementation and required inputs are in
[[research/models_computation/annular_gluing/finite_horizon/unit_carry/evidence/_index|the unit-carry evidence collection]].
Its scope distinguishes exact finite computations from universal claims.

From the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/annular_gluing/L5014_finite_rank_cutoff/evidence/main.py
```

The default runs every obligation assigned to this claim. Integer and
`Fraction` arithmetic decide comparisons; failure exits nonzero even
under `python -O`. The source-residue exclusion remains open.
