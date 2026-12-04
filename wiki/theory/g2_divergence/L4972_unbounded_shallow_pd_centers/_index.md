---
name: theory/g2_divergence/L4972_unbounded_shallow_pd_centers
title: "Unbounded affine centers between shallow pd endpoints"
desc: |
  L4972: Ordinary pd-to-pd unit-gap segments of endpoint depths at most three have unbounded centers and fixed-count deposit variation.
tags: []
sources: []
id: L4972
statement: |
  For every n>=2 the backward words w_low=1^n3^n and w_high=3^n1^n
  have J=6n,K=4n and positive integer carries C_low,C_high. Each has an
  ordinary positive forward realization from y to p>y such that y-1 and
  p-1 are pd, v2(y)<=3 and v2(p)=1, with pd defined by
  3v2(T^s(x)+1)-2s<=3v2(x+1) for all s>=0. Writing B=C/3^K,
  B_high-B_low=(30/11)((4/3)^n-1)(1-(16/27)^n) tends to infinity.
  The growing forward affine centers h=C/(3^K-2^J) also satisfy
  h_high->infinity. In particular no finite bound depending only on the
  endpoint pd-depth bound V=3 controls these centers or the inverse-deposit
  variation among realizable words with equal full depth counts.
  The sources are allowed to vary with n; no fixed-source infinite orbit
  or refutation of L528 is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T22:06:32Z
updated: 2026-10-27T22:06:32Z
---

# Unbounded affine centers between shallow pd endpoints

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4972_unbounded_shallow_pd_centers/_proof|_proof]]: Ordinary pd-to-pd unit-gap segments of endpoint depths at most three have unbounded centers and fixed-count deposit variation.

***

**Standing.** Author-recorded proof, tier 0. No independent review or Lean warrant is asserted.



The [proof](_proof.md) supplies the stated result. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/selected_zero/band_selection/complete_prefix/type_transfer/_index|The research argument distinguishes its use from the open uniform estimate]].

## Roadmap

The parametric counterexample is complete at author standing. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/selected_zero/band_selection/complete_prefix/type_transfer/_index|The separate H2 gap requires a source-sensitive estimate allowing these expansions]].

**How to verify.** Read the proof and run [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/selected_zero/band_selection/complete_prefix/type_transfer/evidence/_index|the corpus-local finite evidence]]. Finite checks do not prove an asymptotic count.
