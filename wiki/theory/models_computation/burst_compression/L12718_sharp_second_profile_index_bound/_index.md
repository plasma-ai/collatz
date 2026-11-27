---
name: theory/models_computation/burst_compression/L12718_sharp_second_profile_index_bound
title: "A sharp balance bound for the second profile index"
desc: "The exact binary endpoint weights bound the second shifted index without pricing an original image."
tags: []
sources: []
id: L12718
statement: |
  For every binary word and n>=2, let mu_1<=...<=mu_(n+1) be the shifted minimal indices of the lower-profile kernel, with o_k=n^2-floor(k^2/4) and s_k=floor(n^2+nk-3k^2/4). Put S_0=1-n+sum_(i=1)^n(C_(6n+3i)-C_(8n-i)). Then sum_i mu_i<=S_0, the sharp bounds -floor(n^2/4)<=S_0<=floor(n^2/4)+2 hold, and mu_2<=floor((floor(n^2/4)+2+floor((n^2-1)/2))/n). These are degree bounds over Q[Y], with no original-image or integral-height conclusion.
status: proved
tier: 0
depends_on: [L12107]
created: 2026-10-29T19:15:00Z
updated: 2026-10-29T19:26:28Z
---

# A sharp balance bound for the second profile index

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L12718_sharp_second_profile_index_bound/_proof|_proof]]: The exact binary endpoint weights bound the second shifted index without pricing an original image.

***

**Statement.** For every binary word and n>=2, let mu_1<=...<=mu_(n+1) be the shifted minimal indices of the lower-profile kernel, with o_k=n^2-floor(k^2/4) and s_k=floor(n^2+nk-3k^2/4). Put S_0=1-n+sum_(i=1)^n(C_(6n+3i)-C_(8n-i)). Then sum_i mu_i<=S_0, the sharp bounds -floor(n^2/4)<=S_0<=floor(n^2/4)+2 hold, and mu_2<=floor((floor(n^2/4)+2+floor((n^2-1)/2))/n). These are degree bounds over Q[Y], with no original-image or integral-height conclusion.

Use [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/joint_boundaries/conventions|the literal fixed-word profile conventions]]. The [argument](_proof.md) keeps the complete original map and its prefix.

**Current verification record.** Author-recorded, tier 0. The argument and finite witnesses have no independent review or formal verification. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/evidence/_index|the exact executable evidence]] checks its stated finite clauses; it does not independently verify an infinite conclusion.

**Dependency role.** [[theory/models_computation/burst_compression/L12107_unimodular_profile_boundary_charts/_index|L12107]] supplies the two exact extremizing columns, including their binary increment laws.



## Roadmap

The stated proposition is closed at its stated scope. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/_index|the original-image proof sketch]] distinguishes the remaining integral lift, original visibility, and ordinary-source coverage gaps. No conclusion about L528 follows from this card alone.
