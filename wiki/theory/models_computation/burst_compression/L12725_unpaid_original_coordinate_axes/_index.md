---
name: theory/models_computation/burst_compression/L12725_unpaid_original_coordinate_axes
title: "Original coordinate axes cannot have a paid profile lift"
desc: "The shared approximation congruence forces every nonzero original axis to exceed the full profile price."
tags: []
sources: []
id: L12725
statement: |
  For every binary word, n>=2, and t>=0, put W_n=V+3n(n-1)/2. Every nonzero coordinate-axis vector in the complete integral profile image is divisible by 2^W_n in its nonzero entry. It has height at least 2^W_n and strict surplus at most -1. Every integral profile lift R of it satisfies log2 H(R)>=Credit(n,t). Thus a full rank-two image basis in triangular Hermite form cannot consist of paid vectors, although this gives no obstruction to two paid independent nonaxis images or to a paid nontriangular image basis.
status: proved
tier: 0
depends_on: [L9981]
created: 2026-10-29T19:15:00Z
updated: 2026-10-29T19:26:28Z
---

# Original coordinate axes cannot have a paid profile lift

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L12725_unpaid_original_coordinate_axes/_proof|_proof]]: The shared approximation congruence forces every nonzero original axis to exceed the full profile price.

***

**Statement.** For every binary word, n>=2, and t>=0, put W_n=V+3n(n-1)/2. Every nonzero coordinate-axis vector in the complete integral profile image is divisible by 2^W_n in its nonzero entry. It has height at least 2^W_n and strict surplus at most -1. Every integral profile lift R of it satisfies log2 H(R)>=Credit(n,t). Thus a full rank-two image basis in triangular Hermite form cannot consist of paid vectors, although this gives no obstruction to two paid independent nonaxis images or to a paid nontriangular image basis.

Use [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/joint_boundaries/conventions|the literal fixed-word profile conventions]]. The [argument](_proof.md) keeps the complete original map and its prefix.

**Current verification record.** Author-recorded, tier 0. The argument and finite witnesses have no independent review or formal verification. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/evidence/_index|the exact executable evidence]] checks its stated finite clauses; it does not independently verify an infinite conclusion.

**Dependency role.** [[theory/models_computation/burst_compression/L9981_coefficient_profile_conditional_price/_index|L9981]] supplies the complete original congruence and the integral profile height inequality.



## Roadmap

The stated proposition is closed at its stated scope. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/_index|the original-image proof sketch]] distinguishes the remaining integral lift, original visibility, and ordinary-source coverage gaps. No conclusion about L528 follows from this card alone.
