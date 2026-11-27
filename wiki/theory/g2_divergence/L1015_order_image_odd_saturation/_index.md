---
name: theory/g2_divergence/L1015_order_image_odd_saturation
title: Complete order images and odd scalar saturation
desc: |
  L1015: evaluated order modules have a rank-one degree threshold; a
  rank-two image of odd index becomes the whole seed lattice after odd
  content division. Neither fact supplies a height bound.
tags: []
sources: []
id: L1015
statement: |
  Let omega be a binary tape, O_t=sum_(i<t)omega_i,
  F(X)=sum_(i>=0)omega_i 3^(-O_(i+1))X^i, and nu=-F(2) in Z_2.
  Over R=Z[1/3], fix M>=1, 0<=p<M and q>=0, and let Gamma be
  the integral evaluated image (Q(2),P(2)) of all P,Q in R[X] with
  deg P<=p, deg Q<=q and QF-P of order at least M. Then Gamma is a
  subgroup of Lambda_M={(A,B) in Z^2: A nu+B in 2^M Z_2}.
  If p+q<M, its rank is at most one. For any rank-two subgroup
  Gamma of Lambda_M with index J=2^e j, j odd, put
  Gamma^odd={v in Z^2: c v in Gamma for some positive odd c}.
  Then Gamma subset Gamma^odd subset Lambda_M,
  [Lambda_M:Gamma^odd]=2^e and 2^e Lambda_M subset Gamma^odd.
  In particular Gamma^odd=Lambda_M if J is odd. In the order-module
  case these divisibilities can be lifted to integer polynomials by
  clearing a power of three, with every scalar content loss explicit.
status: proved
tier: 0
depends_on: []
created: 2026-10-24T21:23:56Z
updated: 2026-10-24T21:31:52Z
---

# Complete order images and odd scalar saturation

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L1015_order_image_odd_saturation/_proof|_proof]]: L1015: evaluated order modules have a rank-one degree threshold; a
rank-two image of odd index becomes the whole seed lattice after odd
content division. Neither fact supplies a height bound.

***

**Standing.** Author-recorded proof by Plasma AI, tier 0. The statement and its
proof have no independent examination or Lean warrant. The finite checks
calibrate the stated identities and examples; they do not certify an
asymptotic claim or settle L528.

The order-module coefficients may use only powers of three in their
denominators, while its evaluated pairs are ordinary integer pairs.
Odd saturation is a further permission to divide an entire evaluated
pair by an odd scalar after an integral lift; it is not already part of
the definition of Gamma. Multiples of two cost dyadic precision.

The index statement applies to any full-rank subgroup of Lambda_M.
It is not an upper bound on the height of its polynomial lifts or on a
useful primitive pair. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/joint_images|retained rank-two witnesses]]
show why a short bounded basis search must not be confused with an
optimum over unrestricted odd-normalized lifts.

## Roadmap

The algebraic statements are complete at author standing. A structural
height and sign estimate with controlled normalization remains open;
odd saturation alone neither proves nor excludes such an estimate.

**How to verify.** Read the [proof](_proof.md) and run the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/evidence/_index|shared exact evidence with its declared finite ranges]].
