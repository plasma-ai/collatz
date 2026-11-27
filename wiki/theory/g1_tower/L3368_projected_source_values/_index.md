---
name: theory/g1_tower/L3368_projected_source_values
desc: "Exact transverse value projection and common projected shifted source windows."
tags: []
sources: []
id: L3368
statement: |
  Let X be a finite-dimensional real Hilbert space, L:X->R^2
  be onto, and Y be real. Put Q=(LL*)^(-1), r=(1,-Y), alpha=r Q r^t and
  gamma2=det(Q)/alpha. Then gamma2=1/||L*(Y,1)^t||^2.
  The minimum squared norm at prescribed bank value z is
  z^2/||L*(Y,1)^t||^2, also when L has rank one and this functional
  is nonzero. For a contact subspace of normalized source coefficients
  with orthogonal projector C and image sum_m x_m(1,S_m), this
  denominator is y^t C y, y_m=Y+S_m. For odd a>=3 and integers
  n,k>=0, if its contacts are
  f_(m+j)/(2^(n-m)*a^m), j=1,...,k, and
  S_l=sum_(i<=l)f_i(2/a)^i, then all shifted windows
  y^(j)_m=Y+S_(m+j), 0<=j<=k, have the same projection C y^(j).
  Contacts can only decrease this value-functional norm; an isometric
  release preserving the old image can only increase it.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T20:31:04Z
updated: 2026-10-27T20:40:06Z
---

# theory/g1_tower/L3368_projected_source_values

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3368_projected_source_values/_proof|_proof]]: Exact transverse value projection and common projected shifted source windows.

[[theory/g1_tower/L3368_projected_source_values/evidence/_index|evidence/]]: Exact finite author checks for L3368, with full source, primitive payment and declared limits.

***

Author-recorded, tier 0. The [proof](_proof.md) and
[exact author evidence](evidence/_index.md) have no independent verification.
No proof of L527 is asserted.

## Roadmap

The projection identity is closed. An all-order H1 estimate for the common projected current, with an integral nonroot direction, remains open.

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/current_rows/ordered_blocks/block_values/_index|The full-source block-value sketch states how this result enters the target argument and where that argument remains open]].
