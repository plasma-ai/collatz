---
name: theory/g2_divergence/L4971_p5_common_oldest_intervals
title: "Common oldest intervals and an interior P5 consumer"
desc: |
  L4971: Fixed depth counts share an exact oldest interval; interior hits retain eventual occupancy from one positive P5 source.
tags: []
sources: []
id: L4971
statement: |
  For backward depth-two/three words with n_2 twos and n_3 threes,
  J=3n_2+4n_3, K=2n_2+3n_3, write g_w(p)=(2^J p-C_w)/3^K.
  The extrema C_min,C_max occur at 2^n_2 3^n_3 and3^n_3 2^n_2,
  and (C_max-C_min)/3^K=(36/11)(1-(8/9)^n_2)(1-(16/27)^n_3)<36/11.
  For X=2^b define the inclusive integer core
  I*=[ceil((2^J X-C_min)/3^K),ceil((2^J 2X-C_max)/3^K)-1].
  Among legal ordinary band histories of a fixed full type at most eight
  past integers have oldest endpoint outside this core, summed over all orders.
  Let P_b* be the canonical complete P_b histories whose oldest endpoint is in
  their type core, and F_b*=F_b intersect[17X/16,31X/16]. For b>=12,
  F_b* intersect P_b*=F_b* intersect P_b. Every fixed infinite positive P5
  source gives |F_b* intersect P_b*|>=1 for every sufficiently large b.
  For each full word and current residue r in {4,8,12}, its oldest endpoint
  is counted exactly by y in I*, y>=4,
  y=(2^J r-C_w)3^(-K) mod2^(J+4), with the complete first-crossing
  guard and exclusion of3|y when the last backward letter is2.
  Thus L4967's pair and triple conditional consumers hold for these starred
  counts with the same cutoffs and constants. Their uniform arithmetic
  antecedents and an unrestricted-H2 transfer are not asserted.
status: proved
tier: 0
depends_on: [L1016, L4969, L4958, L4967]
created: 2026-10-27T22:06:32Z
updated: 2026-10-27T22:06:32Z
---

# Common oldest intervals and an interior P5 consumer

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4971_p5_common_oldest_intervals/_proof|_proof]]: Fixed depth counts share an exact oldest interval; interior hits retain eventual occupancy from one positive P5 source.

***

**Standing.** Author-recorded proof, tier 0. No independent review or Lean warrant is asserted.

**Dependency roles.** [[theory/g2_divergence/L1016_p5_dyadic_joint_hit_criterion/_index|L1016 gives the eventual actual past window]]; [[theory/g2_divergence/L4969_p5_complete_prefix_factorization/_index|L4969 supplies canonical ownership and the original complete sets]]; [[theory/g2_divergence/L4958_p5_matching_path_consumer/_index|L4958 bounds their full-word mass]]; [[theory/g2_divergence/L4967_p5_lacunary_selected_consumer/_index|L4967 provides the selected-count iteration, applied to the new occupancy predicate]].

The words are written in backward order. All intervals, congruences and counts concern literal ordinary integers. The new count is a replacement consumer and is not asserted equal to the original all-integer joint count.

The [proof](_proof.md) supplies the stated result. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/selected_zero/band_selection/complete_prefix/type_transfer/_index|The research argument distinguishes its use from the open uniform estimate]].

## Roadmap

The interval and conditional consumer are proved at author standing. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/selected_zero/band_selection/complete_prefix/type_transfer/_index|A uniform estimate for their selected error remains the next arithmetic obligation]].

**How to verify.** Read the proof and run [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/selected_zero/band_selection/complete_prefix/type_transfer/evidence/_index|the corpus-local finite evidence]]. Finite checks do not prove an asymptotic count.
