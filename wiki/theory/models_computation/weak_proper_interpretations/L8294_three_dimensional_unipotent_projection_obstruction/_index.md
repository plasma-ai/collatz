---
name: theory/models_computation/weak_proper_interpretations/L8294_three_dimensional_unipotent_projection_obstruction
desc: "Every three-dimensional unipotent odd map is incompatible with an idempotent zero map and a weak length-plus-positive-quadratic value."
tags: []
sources: []
id: L8294
statement: |
  In real dimension three let J=I+N with N^3=0 and let A^2=A.
  For arbitrary s,c0,c1 define actual binary states z(1)=s,
  z(2m)=Az(m)+c0 and z(2m+1)=Jz(m)+c1. For every positive
  definite quadratic form Q, W(n)=floor(log_2 n)+Q(z(n)) fails
  weakness on some shortcut 3x+1 edge n>=2.
status: proved
tier: 0
depends_on: [L8288, L8289, L8290, L8291, L8293]
created: 2026-10-27T22:30:00Z
updated: 2026-10-27T22:35:35Z
---

# theory/models_computation/weak_proper_interpretations/L8294_three_dimensional_unipotent_projection_obstruction

[[theory/models_computation/weak_proper_interpretations/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L8294_three_dimensional_unipotent_projection_obstruction/_proof|_proof]]: A constant trace forces a coordinate reset; exact odd-tail coefficients and initial-run-aware numeral families exclude both residual drift cases.

[[theory/models_computation/weak_proper_interpretations/L8294_three_dimensional_unipotent_projection_obstruction/evidence/_index|evidence/]]: Exact projection traces, three actual numeral families, and all three odd-tail coefficient regimes.

***

The [proof](_proof.md) treats the size-three odd Jordan block with
nonmaximal odd degree. Periodic spectral transfer restricts a rank-two
projection to a reset of the last coordinate. Exact scalar tails then
contradict two positive-integer numeral families, keeping their initial
one runs explicit. Together with
[[theory/models_computation/weak_proper_interpretations/L8293_three_dimensional_shear_projection_obstruction/_index|the square-zero shear case]]
and the maximal-degree case of L8290, this covers every three-dimensional
unipotent odd map with an idempotent zero map.

The [evidence](evidence/_index.md) checks all new numeral and coefficient
interfaces exactly. The statement is author-recorded, tier 0, without
independent examination. Higher-dimensional projections and general
nonidempotent zero maps remain open. No weak proper interpretation or
boundedness proof is supplied.

## Roadmap

The stated exclusion has no remaining mathematical gap; the open neighbouring cases are named above.
