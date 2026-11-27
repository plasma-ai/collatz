---
name: theory/models_computation/burst_compression/L12108_narrow_original_rectangle_rank
title: "Pair rank in a narrower original rectangle"
desc: "The d=n+1 original rectangle has pair rank two away from an exact central-face obstruction."
tags: []
sources: []
id: L12108
statement: |
  Fix an infinite binary word, q=8/9, z=128/243, F(X)=sum_{j>=0}q^(binom(j,2)+C_j)X^j, n>=1 and M>=n+1. For Q(X)=sum_{k=0}^{n+1}r_k q^(Mk)X^k and P=[QF]_{<=M}, the n constraints [X^(M+i)]QF=0 have rational rank n. Their two-dimensional kernel has original-pair image (P(z),Q(z)) of rank two if (epsilon_(M-1),epsilon_M) is not (1,0), or if 3 does not divide n+2. No conclusion is asserted for the remaining cases; at n=1 the central word 10 has pair rank one.
status: proved
tier: 0
depends_on: [L9978]
created: 2026-10-29T08:30:00Z
updated: 2026-10-29T08:45:53Z
---

# Pair rank in a narrower original rectangle

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L12108_narrow_original_rectangle_rank/_proof|_proof]]: Exact author argument with the original-pair scope and controls.

***

The [argument](_proof.md) is author-recorded at tier 0. No independent review or whole-pillar conclusion is asserted.

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/joint_boundaries/conventions|The conventions]] define the exact coefficient body and complete original pairs. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/joint_boundaries/evidence/_index|Executable evidence]] reconstructs the finite witnesses and checks every retained equation; it does not certify the infinite argument.

**Dependency roles.** [[theory/models_computation/burst_compression/L9978_general_original_rectangle_consumer/_index|L9978 supplies the Newton-face zero-block and original row-space argument]].

## Roadmap

The stated result is closed at its recorded scope. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/joint_boundaries/_index|The supplier sketch]] retains the general degree, integral-height, original-image and coverage gaps.
