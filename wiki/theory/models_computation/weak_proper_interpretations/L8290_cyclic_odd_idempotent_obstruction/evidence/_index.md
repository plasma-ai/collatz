---
name: theory/models_computation/weak_proper_interpretations/L8290_cyclic_odd_idempotent_obstruction/evidence
desc: "Exact cyclic odd-orbit, rank, native degree, and scalar-tail interfaces."
tags: []
sources: []
created: 2026-10-27T21:40:00Z
updated: 2026-10-27T21:49:42Z
---

# theory/models_computation/weak_proper_interpretations/L8290_cyclic_odd_idempotent_obstruction/evidence

[[theory/models_computation/weak_proper_interpretations/L8290_cyclic_odd_idempotent_obstruction/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L8290_cyclic_odd_idempotent_obstruction/evidence/main.py|main.py]]: ...

***

Run `main.py` with `uv run --no-sync python` from the repository root.
It uses exact arithmetic and the shared evidence harness, without a
solver or private data. There is no quick subset.

The checks cover odd polynomial orbits and parity-restricted prefix
spans in dimensions one through five; the short-run/long-run family
on all affine parameter directions for critical projections in
dimensions two through five; and the scalar comparison at m=1,4.
A noncyclic example checks that the full-prefix-span hypothesis cannot
be silently omitted from the spectral-transfer argument.

The algebraic monotonicity lemma and the universal singular visibility
argument are proved in prose. Finite interfaces do not replace them
or constitute independent verification of the theorem.
