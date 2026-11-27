---
name: theory/models_computation/burst_compression/L12732_gaussian_edge_tail_escape
title: "A paid Gaussian row escapes a vanishing principal character"
desc: "Both edge words have zero-cutoff tail-certified rows; the left edge uses the next tail order even when its principal character image is zero."
tags: []
sources: []
id: L12732
statement: |
  For n>=2, on the local left-edge word 1 0^(3n-2) or right-edge word 0^(3n-2)1, define Zhat^j_(j+m)=(-1)^mY^(n^2-jm)[n,m]_Y for 0<=m<=n. Take j=n-1 on the left and j=n on the right. These rows lie in L_0, have H<=2^n and zero first-tail cancellation excess, so their complete profile surplus is at least Credit(n,0)-n. The principal character chi is zero on the left and (-1)^n on the right. On the left its unit tail occurs at e_*+1, although chi(L_t)=0 for t<binom(n,2)-1. Thus a zero principal character, even on the entire cutoff lattice, does not obstruct a paid one-row original-tail certificate.
status: proved
tier: 0
depends_on: [L12106, L12727, L12728, L9981]
created: 2026-10-29T22:12:46Z
updated: 2026-10-29T22:20:31Z
---

# A paid Gaussian row escapes a vanishing principal character

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L12732_gaussian_edge_tail_escape/_proof|_proof]]: Both edge words have zero-cutoff tail-certified rows; the left edge uses the next tail order even when its principal character image is zero.

***

**Statement.** For n>=2, on the local left-edge word 1 0^(3n-2) or right-edge word 0^(3n-2)1, define Zhat^j_(j+m)=(-1)^mY^(n^2-jm)[n,m]_Y for 0<=m<=n. Take j=n-1 on the left and j=n on the right. These rows lie in L_0, have H<=2^n and zero first-tail cancellation excess, so their complete profile surplus is at least Credit(n,0)-n. The principal character chi is zero on the left and (-1)^n on the right. On the left its unit tail occurs at e_*+1, although chi(L_t)=0 for t<binom(n,2)-1. Thus a zero principal character, even on the entire cutoff lattice, does not obstruct a paid one-row original-tail certificate.

Use [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/joint_boundaries/conventions|the fixed-word literal profile conventions]]. The [argument](_proof.md) retains the precise scope.

**Current verification record.** Author-recorded, tier 0. No independent review or formal verification is recorded. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/tail_sections/evidence/_index|The retained executable evidence]] checks the stated finite identities, integral sections and controls; it does not prove a uniform supplier.

**Dependency roles.** [[theory/models_computation/burst_compression/L12106_sharp_edge_profile_cutoffs/_index|L12106]] supplies the Gaussian lower-profile rows and the last-coordinate edge divisor; [[theory/models_computation/burst_compression/L12727_one_row_original_tail_consumer/_index|L12727]] consumes the unique lowest tail term; [[theory/models_computation/burst_compression/L12728_explicit_terminal_profile_character/_index|L12728]] identifies the principal tail level and character; [[theory/models_computation/burst_compression/L9981_coefficient_profile_conditional_price/_index|L9981]] prices the entire integral Gaussian row.

## Roadmap

The proposition is closed at its stated scope. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/tail_sections/_index|The whole proof sketch]] keeps the useful lift-cost and ordinary-source gaps open.
