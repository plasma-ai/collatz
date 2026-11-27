---
name: theory/models_computation/L9541_exact_guarded_composition_certificates/evidence/util
desc: "Exact shared arithmetic for rotation cells, guarded cylinders, literal covers, record kernels and constructive close pairs."
tags: []
sources: []
---

# theory/models_computation/L9541_exact_guarded_composition_certificates/evidence/util

***

These helpers are consumed by the evidence entry points of L9533, L9536,
L9538, L9539, L9540 and L9541. They use exact integer or rational arithmetic.
Floating values propose rotation orders only; integer comparisons validate
every such order. The bounded cylinder search has no node cap or timeout.
Failed conditions raise exceptions even under `python -O`.
