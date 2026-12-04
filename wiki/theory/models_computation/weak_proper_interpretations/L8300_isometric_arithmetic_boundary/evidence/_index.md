---
name: theory/models_computation/weak_proper_interpretations/L8300_isometric_arithmetic_boundary/evidence
desc: "Exact author evidence with retained inputs; finite checks do not independently certify the written proof."
tags: []
sources: []
created: 2026-10-28T03:02:10Z
updated: 2026-10-28T03:02:10Z
---

# theory/models_computation/weak_proper_interpretations/L8300_isometric_arithmetic_boundary/evidence

[[theory/models_computation/weak_proper_interpretations/L8300_isometric_arithmetic_boundary/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L8300_isometric_arithmetic_boundary/evidence/main.py|main.py]]: ...

***

This evidence is author-recorded. Run from the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/weak_proper_interpretations/L8300_isometric_arithmetic_boundary/evidence/main.py
```

The entry point uses exact integer or rational arithmetic and the shared Checker.
Its detailed coverage and limitations are stated below. It reads only retained
inputs and writes no success artifacts. A failed obligation exits nonzero,
including under Python optimization.

The driver checks the two rational orthogonal rotations, their relative
rotation's trace 79/65, its axis (-3/2,2,1), and the nonzero cross product
(-4,-3,0) with the first equality-step image. These exact calculations
establish the hypotheses of the proof's uniform two-factor contraction
test. Compactness and the arithmetic limit are written arguments, not
numerical phase samples or executable asymptotic checks. There are no
external assets or numerical dependencies. Runtime is a few seconds or less.
