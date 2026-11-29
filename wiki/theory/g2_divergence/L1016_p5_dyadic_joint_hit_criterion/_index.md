---
name: theory/g2_divergence/L1016_p5_dyadic_joint_hit_criterion
title: A dyadic joint-hit criterion for P5
desc: |
  L1016: an infinite positive depth-{2,3} unit-gap orbit must meet the
  joint finite-window predicate in every sufficiently large dyadic band.
  Cofinal empty bands suffice for exclusion; no all-scale count is proved.
tags: []
sources: []
id: L1016
statement: |
  At a P5 anchor let z=x+1>=4, d=v_2(z) in {2,3}, and
  z_next=(3^d z+2^d)/2^(d+1). For b>=3 put X=2^b,
  L_b=b+1 and K_b=min{K>=0: 3^K>2X}. Let N_b count ordinary
  integers z in [X,2X) whose forward P5 blocks reach total shortcut
  time at least L_b with a P5 endpoint, and which admit a positive
  backward P5 chain with total odd count at least K_b. A backward
  block of depth d is permitted exactly when 3^d divides 2z-1 and
  z_prev=2^d(2z-1)/3^d is at least four. If an infinite positive P5
  orbit exists, then N_b>=1 for every sufficiently large b.
  Consequently infinitely many b with N_b=0 exclude such an orbit,
  as does sum_(b=3)^B N_b=o(B). Neither count estimate is asserted.
status: proved
tier: 0
lean: Collatz.L1016.claim
depends_on: []
created: 2026-10-24T21:23:56Z
updated: 2026-11-27T16:49:02Z
---

# A dyadic joint-hit criterion for P5

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L1016_p5_dyadic_joint_hit_criterion/_proof|_proof]]: L1016: an infinite positive depth-{2,3} unit-gap orbit must meet the
joint finite-window predicate in every sufficiently large dyadic band.
Cofinal empty bands suffice for exclusion; no all-scale count is proved.

***

**Standing.** Author-recorded proof by Plasma AI, tier 0. The declaration
named in the `lean:` field, `Collatz.L1016.claim`, exists in the Lean corpus
and passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry,
no native_decide). No `Fidelity.lean` pins and no independent whole-statement
fidelity audit of that declaration are retained, and the statement and its
proof have no independent examination, so the tier stays as recorded. The
finite checks calibrate the stated identities and examples; they do not
certify an asymptotic claim or settle L528.

P5 means the literal parity word is a concatenation of blocks
`1^d0` with d in {2,3}: there is one even step between odd runs.
The forward endpoint condition matters; it is part of N_b, not merely
integrality of the final affine value. Backward histories may branch,
but each candidate integer is counted once.

This is a conditional consumer for a special case of L528. Its finite
counts, including the exact recursion and the band-3 through band-64
calibration, are on the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/bilateral_counts|joint arithmetic counting page]].
There is no inference from finitely many empty bands to cofinal
emptiness, and there is no bridge here from arbitrary H2 returns to P5.

## Roadmap

The implication from an infinite orbit to eventual hits is complete at
author standing. Proving cofinal empty bands, a sublinear count over
scales, or a full-joint descent theorem remains open.

**How to verify.** Read the [proof](_proof.md) and run the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/evidence/_index|shared exact evidence with its declared finite ranges]].
