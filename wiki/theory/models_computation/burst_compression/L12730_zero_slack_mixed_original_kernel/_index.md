---
name: theory/models_computation/burst_compression/L12730_zero_slack_mixed_original_kernel
title: "Cheap zero-original rows survive both simple normalizations"
desc: "One fixed zero word has zero-slack rows with nonzero point and symbolic Q but both complete originals zero."
tags: []
sources: []
id: L12730
statement: |
  For the single infinite zero binary word and every n>=35, let j=floor((n-2)/2), h=floor(n/2), a=8n+2, W_(j+m)=(-1)^mY^(n^2+j+1-(j+1)m)[n+1,m]_Y for 0<=m<=n+1, Z=(3S-2Y^a)W, V_(h+m)=(-1)^mY^(n^2-hm)[n,m]_Y for 0<=m<=n, and R=Z+(9Y-8)V, with unlisted coordinates zero. Then Z,R are in L_0, H(Z)<=10*2^n, H(R)<=27*2^n, and both complete original pairs are zero. Their point vectors at 8/9 are nonzero, while G_Z=0 and G_R=(9Y-8)G_V is not the zero polynomial. Thus zero slack, small height, nonzero point evaluation and nonzero symbolic Q do not imply a useful original image, even on one unchanged word.
status: proved
tier: 0
depends_on: [L12721]
created: 2026-10-29T22:12:46Z
updated: 2026-10-29T22:20:31Z
---

# Cheap zero-original rows survive both simple normalizations

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L12730_zero_slack_mixed_original_kernel/_proof|_proof]]: One fixed zero word has zero-slack rows with nonzero point and symbolic Q but both complete originals zero.

***

**Statement.** For the single infinite zero binary word and every n>=35, let j=floor((n-2)/2), h=floor(n/2), a=8n+2, W_(j+m)=(-1)^mY^(n^2+j+1-(j+1)m)[n+1,m]_Y for 0<=m<=n+1, Z=(3S-2Y^a)W, V_(h+m)=(-1)^mY^(n^2-hm)[n,m]_Y for 0<=m<=n, and R=Z+(9Y-8)V, with unlisted coordinates zero. Then Z,R are in L_0, H(Z)<=10*2^n, H(R)<=27*2^n, and both complete original pairs are zero. Their point vectors at 8/9 are nonzero, while G_Z=0 and G_R=(9Y-8)G_V is not the zero polynomial. Thus zero slack, small height, nonzero point evaluation and nonzero symbolic Q do not imply a useful original image, even on one unchanged word.

Use [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/joint_boundaries/conventions|the fixed-word literal profile conventions]]. The [argument](_proof.md) retains the precise scope.

**Current verification record.** Author-recorded, tier 0. No independent review or formal verification is recorded. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/tail_sections/evidence/_index|The retained executable evidence]] checks the stated finite identities, integral sections and controls; it does not prove a uniform supplier.

**Dependency roles.** [[theory/models_computation/burst_compression/L12721_small_height_zero_original_rows/_index|L12721]] supplies the Gaussian shift identity and exact shifted-degree calculation, specialized here to a central support.

## Roadmap

The proposition is closed at its stated scope. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/tail_sections/_index|The whole proof sketch]] keeps the useful lift-cost and ordinary-source gaps open.
