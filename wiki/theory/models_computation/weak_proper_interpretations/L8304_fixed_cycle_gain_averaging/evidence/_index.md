---
name: theory/models_computation/weak_proper_interpretations/L8304_fixed_cycle_gain_averaging/evidence
desc: "Exact author evidence with retained inputs; finite checks do not independently certify the written proof."
tags: []
sources: []
created: 2026-10-28T03:02:10Z
updated: 2026-10-28T03:02:10Z
---

# theory/models_computation/weak_proper_interpretations/L8304_fixed_cycle_gain_averaging/evidence

[[theory/models_computation/weak_proper_interpretations/L8304_fixed_cycle_gain_averaging/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L8304_fixed_cycle_gain_averaging/evidence/main.py|main.py]]: ...

***

This evidence is author-recorded. Run from the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/weak_proper_interpretations/L8304_fixed_cycle_gain_averaging/evidence/main.py
```

The entry point uses exact integer or rational arithmetic and the shared Checker.
Its detailed coverage and limitations are stated below. It reads only retained
inputs and writes no success artifacts. A failed obligation exits nonzero,
including under Python optimization.

`assets/period_drifts.json` retains the four rational numerators, balanced
ten-bit periods and exact positive squared drifts. These values were found
by rational affine multiplication; the checker recomputes them. It verifies
the extraction state's exact return after the eight-bit preperiod, multiplies
each affine period in the required order, and computes the fixed axis and
its drift by rational cross products. No floating point or symbolic solver
is required. Runtime is a few seconds or less. The passage from nonzero
fixed drift to quadratic gain is the exposed argument in the refutation.
