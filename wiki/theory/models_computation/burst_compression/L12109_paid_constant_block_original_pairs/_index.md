---
name: theory/models_computation/burst_compression/L12109_paid_constant_block_original_pairs
title: "Two paid original pairs from a constant block of length 2n"
desc: "Two adjacent Gaussian rows suffice for the original consumer on a shorter constant window."
tags: []
sources: []
id: L12109
statement: |
  Let n>=2, M=8n, and a in {0,...,n-1}. Suppose one fixed infinite binary word is constant with bit b on [7n-a,9n-a-1]. Put c_0=0 and c_j=j-1 for j>=1. The two rows supported at k=j+m, j=a,a+1, with R^j_(j+m)=(-1)^m Y^(n^2-jm+b(m-c_j))[n,m]_Y, 0<=m<=n, are integral exact kernel rows in L_b, have coordinate coefficient-l1 height at most 2^n, and have independent complete original pairs at q=8/9,z=128/243. Each has surplus at least (118.5-66log2(3))n^2+(72.5-46log2(3))n+7-log2(5)-2log2(3). Hence a fixed word with these blocks at unbounded orders cannot have a rational two-adic F_2(z). No arbitrary-word or arbitrary-H2 conclusion is asserted.
status: proved
tier: 0
depends_on: [L12106, L12108, L9981, L9978]
created: 2026-10-29T08:30:00Z
updated: 2026-10-29T08:45:53Z
---

# Two paid original pairs from a constant block of length 2n

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L12109_paid_constant_block_original_pairs/_proof|_proof]]: Exact author argument with the original-pair scope and controls.

***

The [argument](_proof.md) is author-recorded at tier 0. No independent review or whole-pillar conclusion is asserted.

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/joint_boundaries/conventions|The conventions]] define the exact coefficient body and complete original pairs. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/joint_boundaries/evidence/_index|Executable evidence]] reconstructs the finite witnesses and checks every retained equation; it does not certify the infinite argument.

**Dependency roles.** [[theory/models_computation/burst_compression/L12106_sharp_edge_profile_cutoffs/_index|L12106 supplies the zero-bit Gaussian profile calculation]]; [[theory/models_computation/burst_compression/L12108_narrow_original_rectangle_rank/_index|L12108 proves independence of the two actual original pairs]]; [[theory/models_computation/burst_compression/L9981_coefficient_profile_conditional_price/_index|L9981 pays their exact integral profiles]]; [[theory/models_computation/burst_compression/L9978_general_original_rectangle_consumer/_index|L9978 supplies the fixed-rational integer consumer]].

## Roadmap

The stated result is closed at its recorded scope. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/joint_boundaries/_index|The supplier sketch]] retains the general degree, integral-height, original-image and coverage gaps.
