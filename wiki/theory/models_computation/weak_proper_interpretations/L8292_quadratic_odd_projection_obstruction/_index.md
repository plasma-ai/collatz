---
name: theory/models_computation/weak_proper_interpretations/L8292_quadratic_odd_projection_obstruction
desc: "An exact covariance certificate excludes three-dimensional idempotent zero maps with a rank-one odd shear and quadratic odd growth."
tags: []
sources: []
id: L8292
statement: |
  In real dimension three let J=I+N with rank(N)=1, N^2=0,
  and Nc1!=0, and let A^2=A. For arbitrary seed s and zero
  translation c0, define actual binary states z(1)=s,
  z(2m)=Az(m)+c0, z(2m+1)=Jz(m)+c1. For every positive definite
  quadratic form Q, W(n)=floor(log_2 n)+Q(z(n)) fails weakness
  on some shortcut 3x+1 edge n>=2.
status: proved
tier: 0
depends_on: [L8288, L8289, L8291]
created: 2026-10-27T22:05:00Z
updated: 2026-10-27T22:35:35Z
---

# theory/models_computation/weak_proper_interpretations/L8292_quadratic_odd_projection_obstruction

[[theory/models_computation/weak_proper_interpretations/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L8292_quadratic_odd_projection_obstruction/_proof|_proof]]: Projection normalization, scalar tail constraints, a full rational covariance identity, and a matched-prefix properness pump.

[[theory/models_computation/weak_proper_interpretations/L8292_quadratic_odd_projection_obstruction/evidence/_index|evidence/]]: Full exact replay of the 28-edge covariance, universal affine features, and the matched-prefix transfer.

***

The [proof](_proof.md) treats a case where odd degree equals reset rank,
so a strict degree comparison is unavailable. Actual-prefix spectral
transfer first restricts the projection. Scalar tails reduce the remaining
maps to a two-parameter family with eight universal features. Twenty-eight
positive rational native-edge weights give a covariance matrix supported
on its two quadratic features. Positive semidefiniteness removes those
features, and an exact transfer preserving the initial binary 10
contradicts properness.

The [evidence](evidence/_index.md) retains and replays the entire rational
identity without the discovery solver, together with the state-to-feature
bridge and the transfer. This is author-recorded, tier 0, without an
independent examination or a boundedness conclusion.

This is a specified lower-degree case beyond
[[theory/models_computation/weak_proper_interpretations/L8290_cyclic_odd_idempotent_obstruction/_index|the maximal-degree obstruction]].
The complementary case Nc1=0 is treated in
[[theory/models_computation/weak_proper_interpretations/L8293_three_dimensional_shear_projection_obstruction/_index|the full square-zero shear exclusion]].
The size-three odd Jordan block is treated in
[[theory/models_computation/weak_proper_interpretations/L8294_three_dimensional_unipotent_projection_obstruction/_index|the full three-dimensional unipotent exclusion]].
Higher-dimensional lower-degree cases and nonidempotent zero maps
remain open.

## Roadmap

The stated exclusion has no remaining mathematical gap; the open neighbouring cases are named above.
