---
name: theory/models_computation/annular_gluing/L5725_affine_profile_closure/evidence
title: "No affine local closure for exact integer run profiles \u2014 evidence"
desc: "Deterministic exact replay of the declared finite inputs, without a uniform-coverage or independent-verification claim."
tags: []
sources: []
created: 2026-10-27T13:01:28Z
updated: 2026-10-27T13:16:09Z
---

# No affine local closure for exact integer run profiles — evidence

[[theory/models_computation/annular_gluing/L5725_affine_profile_closure/_index|..]]

[[theory/models_computation/annular_gluing/L5725_affine_profile_closure/evidence/main.py|main.py]]: ...

***

The entry point selects L5725 in the shared
[[research/models_computation/annular_gluing/finite_horizon/unit_carry/source_height/evidence/_index|source-height evidence driver]].
The integer_profiles group compares the block evaluator with direct
valuation stepping on 2490 budgets across the three native maps. It checks
six long current runs, six long next runs, fifteen delayed-burst instances,
four hard literal sources, and four native cycle minima.
The boundary_profiles group checks the splice at every allowed comparison
through the original exit on twelve explicit literal sources and the four
native controls. The boundary 51173735510107 is recomputed in both groups.
All finite inputs are literal integers and ranges in the helper source.

All tests use integer or Fraction arithmetic. The default is the full
declared finite scope, with no reduced-range mode. Failed obligations
produce nonzero exit status, including under Python optimization.
Expect less than a minute and below 2 GiB for this selection.

The driver uses the repository tools.Checker harness and the public
source-height and unit-carry helpers listed by the shared evidence page.
It reads no private path, discovery log, cached success or external source.
Outputs go to ignored output/ or the supplied --outdir.

## How to verify

From the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/annular_gluing/L5725_affine_profile_closure/evidence/main.py
```
