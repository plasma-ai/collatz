---
name: theory/models_computation/weak_proper_interpretations/L8293_three_dimensional_shear_projection_obstruction
desc: "No three-dimensional affine interpretation with an idempotent zero map and square-zero odd shear has a weak length-plus-quadratic value."
tags: []
sources: []
id: L8293
statement: |
  In real dimension three let J=I+N with N^2=0 and let A^2=A.
  For arbitrary s,c0,c1 define the actual binary states z(1)=s,
  z(2m)=Az(m)+c0 and z(2m+1)=Jz(m)+c1. For every positive
  definite quadratic form Q, W(n)=floor(log_2 n)+Q(z(n)) fails
  weakness on some shortcut 3x+1 edge n>=2.
status: proved
tier: 0
depends_on: [L8284, L8288, L8289, L8291, L8292]
created: 2026-10-27T22:25:00Z
updated: 2026-10-27T22:35:35Z
---

# theory/models_computation/weak_proper_interpretations/L8293_three_dimensional_shear_projection_obstruction

[[theory/models_computation/weak_proper_interpretations/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L8293_three_dimensional_shear_projection_obstruction/_proof|_proof]]: Squared odd-tail comparisons force a postzero translation subsystem, where an exact prefix-preserving transfer defeats properness.

[[theory/models_computation/weak_proper_interpretations/L8293_three_dimensional_shear_projection_obstruction/evidence/_index|evidence/]]: Exact checks of the scalar tail interface, actual numeral counts, and prefix-preserving affine translation transfer.

***

The [proof](_proof.md) combines the quadratic odd-growth case of
[[theory/models_computation/weak_proper_interpretations/L8292_quadratic_odd_projection_obstruction/_index|L8292]]
with a scalar squared-tail argument for Nc1=0. Two explicit numeral
families force a constant coordinate after the first zero. On that
actual affine hull the odd map is a translation; a transfer with the
same initial 10 and suffix counts contradicts properness.

The [evidence](evidence/_index.md) checks the numeral expansions and
finite interfaces by exact rational arithmetic. The statement is
author-recorded, tier 0. It is a format obstruction, not a boundedness
proof. The complementary size-three Jordan block is treated by
[[theory/models_computation/weak_proper_interpretations/L8294_three_dimensional_unipotent_projection_obstruction/_index|the full three-dimensional unipotent exclusion]].
Higher-dimensional projections and general nonidempotent zero maps
remain open.

## Roadmap

The stated exclusion has no remaining mathematical gap; the open neighbouring cases are named above.
