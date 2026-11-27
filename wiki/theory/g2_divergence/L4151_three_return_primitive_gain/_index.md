---
name: theory/g2_divergence/L4151_three_return_primitive_gain
title: "Primitive gain for three consecutive return types"
desc: "Three signed constant-letter windows have a large explicit odd divisor, so a negative raw three-window rate is not a primitive obstruction."
tags: []
sources: []
id: L4151
statement: |
  Let three parity words a,b,c have common P=3^O, Q=2^L, positive
  deposits e_a,e_b,e_c, 9e_a-17e_b+8e_c=0, and P/Q>17/8.
  If a positive integer z follows a^m b^m c^m, m>=1, set U=P^m,
  V=Q^m and R=(U-V)/(P-Q). The zero-column certificate for weights
  (9,-17,8) at starts 0,m,2m letters has raw coefficients
  A=9V^2-17UV+8U^2 and B=R[8Ue_a+V(8e_b-17e_a)].
  The positive odd integer R divides both, and the divided pair is
  A'=(P-Q)(8U-9V), B'=8Ue_a+V(8e_b-17e_a), both positive.
  Further complete primitive normalization gives nonzero evaluation
  with surplus at least m(3L-log_2 P)-log_2 C, where
  C=17(P-Q)+25e_a+8e_b. This grows unboundedly with m.
  The family a=22D,b=2D2,c=D22 for D>=3 meets the hypotheses.
  At D=60 its raw rate 3L-2O log_2 3 is negative, whereas the
  preceding primitive lower bound still has positive linear rate.
status: proved
tier: 0
depends_on: [L4150]
created: 2026-10-26T07:04:33Z
updated: 2026-10-26T07:20:23Z
---

# Primitive gain for three consecutive return types

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4151_three_return_primitive_gain/_proof|_proof]]: Three signed constant-letter windows have a large explicit odd divisor, so a negative raw three-window rate is not a primitive obstruction.

***

**Standing.** Author-recorded proof, tier 0.
No independent examination or Lean warrant is claimed. L528 remains open.

The [proof](_proof.md) states the exact scope and controls.

**Dependency roles.** [[theory/g2_divergence/L4150_signed_return_certificates/_index|L4150 supplies the ordered-window divisibility and complete primitive normalization used below]].

**Role.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/affine_return_relations/_index|The signed-return argument uses this result
while retaining the original fixed-seed occurrence and height obligations]].
This partial result is not a strictly weaker keystone classification.

## Roadmap

The stated proposition is proved at author standing.
The remaining [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/affine_return_relations/supply|supply question concerns useful nonzero
forms on one positive integer orbit]], not a stronger verification tier for
this statement.

**How to verify.** Read the [proof](_proof.md).
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/affine_return_relations/evidence/_index|The shared exact evidence replays the stated
finite witnesses and controls]]. Infinite conclusions rest on the written
argument and are not inferred from finite samples.
