---
name: theory/models_computation/burst_compression/L12719_coarse_first_cutoff_original_window
title: "A coarse first-cutoff original window is not universal"
desc: "An exact order-twelve saturated lattice misses the coarse determinant window although it has paid original pairs."
tags: []
sources: []
id: L12719
statement: |
  For every binary word and n>=2, at t=max(mu_2,0) there exist R,S in L_t and k_0 with R_k=S_k=0 for k<k_0 such that Delta=R_(k_0)Lambda_(n+1)(S)-S_(k_0)Lambda_(n+1)(R) satisfies v2(Delta(8/9))<3(o_(k_0)+omega)+21n, where Lambda_i(R)=sum_k R_k Y^Phi(i-k) and omega=min_k(o_k+Phi(n+1-k)).
status: refuted
tier: 0
depends_on: []
created: 2026-10-29T19:15:00Z
updated: 2026-10-29T19:26:28Z
---

# A coarse first-cutoff original window is not universal

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L12719_coarse_first_cutoff_original_window/_refutation|_refutation]]: An exact order-twelve saturated lattice misses the coarse determinant window although it has paid original pairs.

***

**Statement.** For every binary word and n>=2, at t=max(mu_2,0) there exist R,S in L_t and k_0 with R_k=S_k=0 for k<k_0 such that Delta=R_(k_0)Lambda_(n+1)(S)-S_(k_0)Lambda_(n+1)(R) satisfies v2(Delta(8/9))<3(o_(k_0)+omega)+21n, where Lambda_i(R)=sum_k R_k Y^Phi(i-k) and omega=min_k(o_k+Phi(n+1-k)).

Use [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/joint_boundaries/conventions|the literal fixed-word profile conventions]]. The [argument](_refutation.md) keeps the complete original map and its prefix.

**Current verification record.** Author-recorded, tier 0. The argument and finite witnesses have no independent review or formal verification. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/evidence/_index|the exact executable evidence]] checks its stated finite clauses; it does not independently verify an infinite conclusion.





## Roadmap

The stated proposition is refuted by the displayed complete-lattice counterexample. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/_index|the original-image proof sketch]] distinguishes the remaining integral lift, original visibility, and ordinary-source coverage gaps. No conclusion about L528 follows from this card alone.
