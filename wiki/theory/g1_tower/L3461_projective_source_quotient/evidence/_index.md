---
name: theory/g1_tower/L3461_projective_source_quotient/evidence
desc: Exact rational quotient lifts of 22 retained image directions, with full original-prefix costs, actual image orders and unit-value controls.
tags: []
sources: []
created: 2026-10-27T14:58:22Z
updated: 2026-10-27T14:58:22Z
---

# theory/g1_tower/L3461_projective_source_quotient/evidence

[[theory/g1_tower/L3461_projective_source_quotient/_index|..]]

[[theory/g1_tower/L3461_projective_source_quotient/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L3461_projective_source_quotient/evidence/main.py
```

`assets/images.json` retains 22 integer image directions, their contact
windows, original-bank maps, exact finite source precisions and paid
gain bounds. `util/quotient.py` reconstructs the full source kernel and
its rational least-squares lift. The driver clears its denominators,
checks all contact equations and evaluations, verifies weighted
orthogonality to the evaluation kernel, and checks the independent
source congruence and order modulo the actual integral image.

The 384-bit original bank and complete reset prefix are retained in
[[theory/g1_tower/L3456_integral_lift_phase_bound/evidence/_index|L3456's evidence assets]].
The driver checks that trajectory again, including the moved depth-33
bank and every original-prefix weight. No file in scratch is required.
The huge cleared coefficient rows are exactly reconstructed from the
smaller retained image witnesses; no cached answer certifies a claim.

Arithmetic uses Python integers and fractions and exact `python-flint`
integer/rational matrices from the project evidence dependencies.
Floating logarithms only describe margins checked by rational inequalities.
Three cyclic controls, a bounded-digit integer-bank source, and two
unit-value controls test the precision and root guards. Default and
`--quick` cover the same finite family; allow a few minutes on one core.
Checks run under `python -O` and failures give a nonzero status.
Finite gains do not establish the cofinal H1 supplier.
