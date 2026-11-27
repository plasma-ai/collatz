---
name: theory/models_computation/annular_gluing/L5727_dual_source_cells/evidence
title: "Exact odd endpoint cells and reverse residue pruning \u2014 evidence"
desc: "Deterministic exact replay of the declared finite inputs, without a uniform-coverage or independent-verification claim."
tags: []
sources: []
created: 2026-10-27T13:02:34Z
updated: 2026-10-27T13:16:09Z
---

# Exact odd endpoint cells and reverse residue pruning — evidence

[[theory/models_computation/annular_gluing/L5727_dual_source_cells/_index|..]]

[[theory/models_computation/annular_gluing/L5727_dual_source_cells/evidence/main.py|main.py]]: ...

***

The entry point selects L5727 in the shared
[[research/models_computation/annular_gluing/finite_horizon/unit_carry/source_height/evidence/_index|source-height evidence driver]].
The dual_cells group checks full forward/reverse occupancy and every
reverse suffix of the listed words and actual controls. It reconstructs
the same complete real failure cells and applies the test to the
supporting prefixes selected by times 0,1,2,3,9,27,135,140 and T whenever
allowed. It also checks the lower-endpoint and parity examples.
The only file inputs are the public L5013 and L5722 word assets.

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
uv run --no-sync python wiki/theory/models_computation/annular_gluing/L5727_dual_source_cells/evidence/main.py
```
