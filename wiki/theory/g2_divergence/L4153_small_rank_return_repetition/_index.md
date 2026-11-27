---
name: theory/g2_divergence/L4153_small_rank_return_repetition
title: "Small window rank supplies affordable repetition"
desc: "Binary windows of small rational rank repeat early, giving a positive original-macro-seed certificate with an explicit preceding-time cost."
tags: []
sources: []
id: L4153
statement: |
  Consider a finite positive integer history in the macro alphabet
  0=23,1=32, with P=243,Q=128, deposits 172,136. Let v_i be its
  length-m binary windows for i=0,...,n, and let their rational row
  rank be r. If n>=2^r, there are equal windows at 0<=i<j<=2^r.
  Set p=j-i and let E_i be the deposit before start i and E_p the
  deposit between i and j. Then A=(P^p-Q^p)P^i and
  B=(P^p-Q^p)E_i+Q^i E_p are positive, A is odd, and
  2^(7(m+j)) divides A z_0+B. After complete primitive division the
  surplus is at least 7m-j log_2(P/Q)-log_2(287/115).
  Hence one fixed positive integer cannot have arbitrarily large m
  for which the first 2m+1 windows have rank r with 2^r<=2m.
status: proved
tier: 0
depends_on: [L4150]
created: 2026-10-26T07:04:33Z
updated: 2026-10-26T07:20:23Z
---

# Small window rank supplies affordable repetition

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4153_small_rank_return_repetition/_proof|_proof]]: Binary windows of small rational rank repeat early, giving a positive original-macro-seed certificate with an explicit preceding-time cost.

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
