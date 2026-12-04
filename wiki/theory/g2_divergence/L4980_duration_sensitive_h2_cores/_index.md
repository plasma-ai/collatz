---
name: theory/g2_divergence/L4980_duration_sensitive_h2_cores
title: "Duration-dependent inverse cores and bounded-amplification failures"
desc: |
  Duration-dependent inverse cores and bounded-amplification failures.
tags: []
sources: []
id: L4980
statement: |
  For unit-gap inverse words with fixed n,J,K and every suffix multiplier
  at most M, 0<=C_w/3^K<=nM/2. Their common oldest interval for [X,2X)
  is [ceil((2^J X-Cmin)/3^K),ceil((2^J 2X-Cmax)/3^K)-1]. At most nM+2
  distinct legal current integers lie outside it; every current point in
  [17X/16,31X/16] lies inside if 2^J X>8nM 3^K. Equal-type words of
  depths one and two nevertheless have unbounded carry spread with every
  suffix multiplier below 3, and admit varying ordinary growing globally
  pd endpoint realizations. For a fixed oldest source y<=N+1 the displayed
  sufficient margin is impossible once (15/2)nM>=N+1. For general shortcut
  histories of fixed length h and odd count O, the corresponding deposit,
  boundary and margin bounds are hM, 2hM+2, and 2^h X>16hM 3^O.
  This is a conditional core construction, not a fixed-source H2 estimate.
status: proved
tier: 0
depends_on: [L4954, L4972]
created: 2026-10-27T23:39:40Z
updated: 2026-10-27T23:39:40Z
---

# Duration-dependent inverse cores and bounded-amplification failures

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4980_duration_sensitive_h2_cores/_proof|_proof]]: Duration-dependent inverse cores and bounded-amplification failures.

***

**Standing.** Author-recorded proof, tier 0. No independent review or
Lean warrant is asserted. The [proof](_proof.md) establishes only the stated
scope; P5 exclusion and L528 remain open.

**Dependency roles.** [[theory/g2_divergence/L4954_rooted_shallow_pd_consumer/_index|L4954 supplies the complete pd guard and fixed-source consumer]]; [[theory/g2_divergence/L4972_unbounded_shallow_pd_centers/_index|L4972 supplies the universal pd tail certificate]].

## Roadmap

The scoped proposition is complete. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/selected_zero/band_selection/complete_prefix/type_transfer/zero_fibre/_index|The full zero-count
argument]] retains the uniform arithmetic estimate and the separate
fixed-source H2 obligation.

**How to verify.** Read the proof and run [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/selected_zero/band_selection/complete_prefix/type_transfer/zero_fibre/evidence/_index|the exact
finite evidence]]. The finite checks do not certify an asymptotic bound.
