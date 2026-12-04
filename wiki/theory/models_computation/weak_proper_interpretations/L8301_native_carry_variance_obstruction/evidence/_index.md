---
name: theory/models_computation/weak_proper_interpretations/L8301_native_carry_variance_obstruction/evidence
desc: "Exact author evidence with retained inputs; finite checks do not independently certify the written proof."
tags: []
sources: []
created: 2026-10-28T03:02:10Z
updated: 2026-10-28T03:02:10Z
---

# theory/models_computation/weak_proper_interpretations/L8301_native_carry_variance_obstruction/evidence

[[theory/models_computation/weak_proper_interpretations/L8301_native_carry_variance_obstruction/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L8301_native_carry_variance_obstruction/evidence/main.py|main.py]]: ...

***

This evidence is author-recorded. Run from the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/weak_proper_interpretations/L8301_native_carry_variance_obstruction/evidence/main.py
```

The entry point uses exact integer or rational arithmetic and the shared Checker.
Its detailed coverage and limitations are stated below. It reads only retained
inputs and writes no success artifacts. A failed obligation exits nonzero,
including under Python optimization.

The driver reconstructs every actual carry path through ten digits, including
the leading prefix 3+h. It checks exact modular ranks 26,27 for the distinct
rational axes and 22,26,27 for the tetrahedral pair, modulo the prime 1000003.
It checks the closed six-edge path's incompatible traces, the scalar
positive cycle and reflection-complement counts, and an explicit coherent
section on the four-dimensional sum-zero residue representation. The latter
certifies an exception; a rank defect alone would not.

Matrices and finite path definitions are specified in the driver. It uses
only standard-library exact arithmetic plus the shared Checker and takes a
few seconds or less. The moment, interpolation and O(3) classification
arguments are in the written proofs and have no independent verification
from these finite checks. Bounded control cycles are included.
