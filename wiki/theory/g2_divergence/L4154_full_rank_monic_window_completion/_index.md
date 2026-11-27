---
name: theory/g2_divergence/L4154_full_rank_monic_window_completion
title: "Full rank forces monic window completion"
desc: "A full-rank binary window lattice of index two misses an odd-weight target, refuting monic completion from rational rank alone."
tags: []
sources: []
id: L4154
statement: |
  For every finite binary tape, m>=1 and 0<=n<T whose length-m windows
  v_0,...,v_n,v_T exist, if v_0,...,v_n together with the all-one vector
  span Q^m, then there are integers gamma_0,...,gamma_n,t satisfying
  sum_(i=0)^n gamma_i v_i+v_T=t 1.
status: refuted
tier: 0
depends_on: []
created: 2026-10-26T07:04:33Z
updated: 2026-10-26T07:20:23Z
---

# Full rank forces monic window completion

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4154_full_rank_monic_window_completion/_refutation|_refutation]]: A full-rank binary window lattice of index two misses an odd-weight target, refuting monic completion from rational rank alone.

***

**Standing.** Author-recorded refutation, tier 0.
No independent examination or Lean warrant is claimed. L528 remains open.

The [refutation](_refutation.md) states the exact scope and controls.

**Role.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/affine_return_relations/_index|The signed-return argument uses this result
while retaining the original fixed-seed occurrence and height obligations]].
This partial result is not a strictly weaker keystone classification.

## Roadmap

The stated counterexample is complete at author standing.
The remaining [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/affine_return_relations/supply|supply question concerns useful nonzero
forms on one positive integer orbit]], not a stronger verification tier for
this statement.

**How to verify.** Read the [refutation](_refutation.md).
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/affine_return_relations/evidence/_index|The shared exact evidence replays the stated
finite witnesses and controls]]. Infinite conclusions rest on the written
argument and are not inferred from finite samples.
