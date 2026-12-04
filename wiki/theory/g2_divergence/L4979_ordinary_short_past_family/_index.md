---
name: theory/g2_divergence/L4979_ordinary_short_past_family
title: "Ordinary complete-future hits with logarithmic recent pasts"
desc: |
  Ordinary complete-future hits with logarithmic recent pasts.
tags: []
sources: []
id: L4979
statement: |
  Let W=(3,3,2,2,2,3,3,3), E=10795576264, D=9923482291,
  k=3824077248 and M=39693929160. For every r>=2 there are infinitely
  many n=1 mod M such that a_n=(k*2^(29n)-E)/D is a positive ordinary
  integer in the original F_(29n-2)* of L4971 and has r successive
  canonical inverse twos, with positive oldest endpoints in their pure-type
  common interval. Representatives can be chosen with
  29M*3^(2r-3)<b_n<58M*3^(2r-3)+29. Thus 2r=log_3 b_n+O(1).
  Uniform pointwise emptiness using the complete future and only bounded,
  or at most (1-epsilon)log_3 b, recent-past odd cost is false.
  This neither reaches the original linear K_b nor gives one fixed
  infinite integer source or positive-density hits on the geometric labels.
status: proved
tier: 0
depends_on: [L4971, L4976]
created: 2026-10-27T23:39:40Z
updated: 2026-10-27T23:39:40Z
---

# Ordinary complete-future hits with logarithmic recent pasts

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4979_ordinary_short_past_family/_proof|_proof]]: Ordinary complete-future hits with logarithmic recent pasts.

***

**Standing.** Author-recorded proof, tier 0. No independent review or
Lean warrant is asserted. The [proof](_proof.md) establishes only the stated
scope; P5 exclusion and L528 remain open.

**Dependency roles.** [[theory/g2_divergence/L4971_p5_common_oldest_intervals/_index|L4971 supplies the original complete future and real guards]]; [[theory/g2_divergence/L4976_positive_periodic_approximation/_index|L4976 supplies the parity-cylinder uniqueness argument]].

## Roadmap

The scoped proposition is complete. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/selected_zero/band_selection/complete_prefix/type_transfer/zero_fibre/_index|The full zero-count
argument]] retains the uniform arithmetic estimate and the separate
fixed-source H2 obligation.

**How to verify.** Read the proof and run [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/selected_zero/band_selection/complete_prefix/type_transfer/zero_fibre/evidence/_index|the exact
finite evidence]]. The finite checks do not certify an asymptotic bound.
