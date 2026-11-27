---
name: theory/g2_divergence/L4152_fixed_row_affine_nonforcing
title: "Fixed-row affine configurations are not formally forced"
desc: "An independent finite-alphabet tape almost surely avoids late constant-column configurations with fixed row count, linear start range and sufficiently small exponential weights."
tags: []
sources: []
id: L4152
statement: |
  Let X_0,X_1,... be independent identically distributed variables on
  finitely many distinct integer deposits, with maximum atom p<1.
  Fix K>=1, C>0 and epsilon>=0 such that 2^(epsilon K)p<1.
  Almost surely only finitely many m>=1 admit starts
  0<=s_i<=floor(Cm), integers |gamma_i|<=floor(2^(epsilon m)),
  and an integer kappa with sum_i gamma_i X_(s_i+r)=kappa for all r<m,
  subject to the condition that after equal starts are combined at least
  one coefficient remains nonzero. Starts may overlap. In particular
  iid binary 23/32 macro tapes give formal expanding H2 tapes on which
  these fixed-row configurations are eventually absent whenever
  epsilon K<1. No conclusion about positive integer realizations is made.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T07:04:33Z
updated: 2026-10-26T07:20:23Z
---

# Fixed-row affine configurations are not formally forced

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4152_fixed_row_affine_nonforcing/_proof|_proof]]: An independent finite-alphabet tape almost surely avoids late constant-column configurations with fixed row count, linear start range and sufficiently small exponential weights.

***

**Standing.** Author-recorded proof, tier 0.
No independent examination or Lean warrant is claimed. L528 remains open.

The [proof](_proof.md) states the exact scope and controls.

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
