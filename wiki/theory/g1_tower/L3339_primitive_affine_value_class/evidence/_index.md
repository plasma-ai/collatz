---
name: theory/g1_tower/L3339_primitive_affine_value_class/evidence
desc: |
  Exact affine slices, odd lifts, finite pigeonhole approximants and rational nonzero-value controls.
tags: []
sources: []
created: 2026-10-26T13:45:00Z
updated: 2026-10-26T13:53:16Z
---

# theory/g1_tower/L3339_primitive_affine_value_class/evidence

[[theory/g1_tower/L3339_primitive_affine_value_class/_index|..]]

[[theory/g1_tower/L3339_primitive_affine_value_class/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L3339_primitive_affine_value_class/evidence/main.py
```

The exact driver reconstructs small full permutation lattices, their
odd lifts of integer Taylor-module bases, and their degree-one slices.
It checks finite pigeonhole approximants at a factorial-digit dyadic
center and the exact lifting of their nonzero value class. Integer and
nonintegral rational centers check the value ceiling. Hermite and LLL
transformations are verified; the argument for the infinite equivalence
is the written proof, not the sampled orders. No external input or
cached success output is required.
