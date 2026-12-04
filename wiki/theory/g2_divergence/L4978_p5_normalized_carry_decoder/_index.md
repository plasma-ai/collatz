---
name: theory/g2_divergence/L4978_p5_normalized_carry_decoder
title: "The predecessor lattice and exact complete-carry decoding"
desc: |
  The predecessor lattice and exact complete-carry decoding.
tags: []
sources: []
id: L4978
statement: |
  For the complete starred P5 sets of L4971 at b>=12, every past integer is 32
  modulo 36. Restricting the future to that lattice preserves every zero.
  On any common q9/q27 path with at least one step, the restricted and
  original positive errors satisfy 0<=Ebar-E<=(m_0/m_T)(Psi_0-Psibar_0).
  At the L4967 endpoint this is O(J_labels^2 2^(-B/180)). In u=(z+4)/36,
  a backward word of type (A,B), J=3A+4B, K=2A+3B, has
  u_old=(2^J u+D)/3^K with 0<=D/3^K<1/11. Its oldest grid is (1/9)Z,
  so there is at most one candidate v=ceil(2^J u/3^(K-2)), z_old=4(v-1).
  The carry D=3^(K-2)v-2^J u uniquely decodes from the oldest end by
  D=0 mod8 for a final two, or D=3^(K-3) mod16 for a final three,
  with counts and complete-type bounds updated. Acceptance, together with
  all original first-crossing, depth, positivity, canonical and common-core
  guards, is exactly membership in P_b*. No uniform zero-count bound follows.
status: proved
tier: 0
depends_on: [L4958, L4967, L4971]
created: 2026-10-27T23:39:40Z
updated: 2026-10-27T23:39:40Z
---

# The predecessor lattice and exact complete-carry decoding

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4978_p5_normalized_carry_decoder/_proof|_proof]]: The predecessor lattice and exact complete-carry decoding.

***

**Standing.** Author-recorded proof, tier 0. No independent review or
Lean warrant is asserted. The [proof](_proof.md) establishes only the stated
scope; P5 exclusion and L528 remain open.

**Dependency roles.** [[theory/g2_divergence/L4958_p5_matching_path_consumer/_index|L4958 bounds the initial ordinary mass]]; [[theory/g2_divergence/L4967_p5_lacunary_selected_consumer/_index|L4967 specifies the consumer endpoint]]; [[theory/g2_divergence/L4971_p5_common_oldest_intervals/_index|L4971 supplies the complete sets and common intervals]].

## Roadmap

The scoped proposition is complete. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/selected_zero/band_selection/complete_prefix/type_transfer/zero_fibre/_index|The full zero-count
argument]] retains the uniform arithmetic estimate and the separate
fixed-source H2 obligation.

**How to verify.** Read the proof and run [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/selected_zero/band_selection/complete_prefix/type_transfer/zero_fibre/evidence/_index|the exact
finite evidence]]. The finite checks do not certify an asymptotic bound.
