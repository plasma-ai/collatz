---
name: theory/models_computation/weak_proper_interpretations/L8308_projection_fourth_power_zero_obstruction
desc: "Four exact native covariance identities exclude every idempotent-zero affine quadratic format with fourth-power-zero odd increment."
tags: []
sources: []
id: L8308
statement: |
  Let P,N be real square matrices of any finite dimension with P^2=P and
  N^4=0. For arbitrary real seed s and translations c0,c1, set z(1)=s,
  z(2m)=P z(m)+c0, and z(2m+1)=(I+N)z(m)+c1. For every positive
  semidefinite quadratic form Q, W(n)=floor(log_2 n)+Q(z(n)) fails
  W(T(n))<=W(n) for some positive integer n>=3, where T(n)=n/2 for
  even n and T(n)=(3n+1)/2 for odd n.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T05:00:00Z
updated: 2026-10-28T05:20:51Z
---

# theory/models_computation/weak_proper_interpretations/L8308_projection_fourth_power_zero_obstruction

[[theory/models_computation/weak_proper_interpretations/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L8308_projection_fourth_power_zero_obstruction/_proof|_proof]]: Literal PSD kernel restrictions and four rational covariance identities make the actual odd orbit readout constant.

[[theory/models_computation/weak_proper_interpretations/L8308_projection_fourth_power_zero_obstruction/evidence/_index|evidence/]]: Solver-free exact replay of four universal covariance identities, a fixed PSD face reduction and arithmetic scope controls.

***

Standing is author-recorded, tier 0. The [proof](_proof.md) uses four
positive rational covariance identities on actual native edges. Their
[retained evidence](evidence/_index.md) checks every formal Gram entry and
length balance without a solver. The formal evaluation and the infinite
all-ones consumer are written here and have not received independent review.

The conclusion holds for arbitrary finite dimension, arbitrary projection
rank, and a semidefinite readout. The readout kernel is not assumed
invariant under either digit matrix. Only literal vectors already proved
to lie in that kernel are removed from subsequent quadratic expressions.

This extends the boundary given by the
[[theory/models_computation/weak_proper_interpretations/L8303_projection_cube_zero_obstruction/_index|cube-zero covariance argument]]
using different weights, with native starts at most 2047. Its first list
has a positive covariance on an explicit size-five Jordan example;
reusing these weights at higher nilpotency order is invalid.

## Roadmap

The [[research/models_computation/weak_proper_interpretations/signed_affine_construction|whole-target construction]]
remains open. Nonidempotent zero maps, higher nilpotency orders, expanding
signed maps and nonquadratic proper values require separate arguments.
No weak proper interpretation or proof of boundedness is supplied.
