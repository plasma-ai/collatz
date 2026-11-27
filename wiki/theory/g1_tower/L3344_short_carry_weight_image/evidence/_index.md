---
name: theory/g1_tower/L3344_short_carry_weight_image/evidence
desc: |
  Exact dimension-budget checks and actual cyclic root controls for the short-image construction.
tags: []
sources: []
created: 2026-10-26T21:30:00Z
updated: 2026-10-26T21:47:47Z
---

# theory/g1_tower/L3344_short_carry_weight_image/evidence

[[theory/g1_tower/L3344_short_carry_weight_image/_index|..]]

[[theory/g1_tower/L3344_short_carry_weight_image/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python` on [main.py](main.py). It checks the
explicit parameter budget, both norm-preserving factor removals, and
the full primitive affine images of the three actual cyclic controls.
No input assets are used. The finite bivariate constructions in
[[theory/g1_tower/L3343_carry_weight_specialization_defect/evidence/_index|the carry-weight specialization evidence]]
retain their complete kernels, two-dimensional images, and finite
pair margins. The counting and asymptotic deductions here are proved
in mathematical text, not inferred from those examples.
