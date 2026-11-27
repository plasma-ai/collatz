---
name: theory/models_computation/annular_gluing/L5724_critical_support_bounds/evidence
title: "Original-source and depth bounds at a critical support \u2014 evidence"
desc: "Deterministic exact replay of the declared finite inputs, without a uniform-coverage or independent-verification claim."
tags: []
sources: []
created: 2026-10-27T13:00:34Z
updated: 2026-10-27T13:16:09Z
---

# Original-source and depth bounds at a critical support — evidence

[[theory/models_computation/annular_gluing/L5724_critical_support_bounds/_index|..]]

[[theory/models_computation/annular_gluing/L5724_critical_support_bounds/evidence/main.py|main.py]]: ...

***

The entry point selects L5724 in the shared
[[research/models_computation/annular_gluing/finite_horizon/unit_carry/source_height/evidence/_index|source-height evidence driver]].
The critical_supports group checks the two guards at the first new support
for ten explicit nonimmediate sources, including 51173735510107 and
7219136416377236271195. It checks exact roots and the displayed support caps,
evaluates both retained rational controls, and retains four native cycle
failures. The rational controls use the public L5013 and L5722 word assets.
The infinite inequalities are proved on the claim page, not inferred
from the sample.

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
uv run --no-sync python wiki/theory/models_computation/annular_gluing/L5724_critical_support_bounds/evidence/main.py
```
