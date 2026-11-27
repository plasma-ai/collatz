---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/ghost_recovery
title: "Ghost kernels, degree recovery and integral height"
desc: "Direct polynomial kernels admit paid special families and degree-preserving point repair; the same-space finite height repair leaves a cofinal arithmetic estimate open."
tags: []
sources: []
created: 2026-10-28T22:00:00Z
updated: 2026-10-28T22:06:22Z
---

# Ghost kernels, degree recovery and integral height

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/ghost_recovery/evidence/_index|evidence/]]: Explicit Gaussian rows, dipole counterexamples and literal center witnesses are checked with exact polynomial and integer arithmetic.

***

Put q=8/9, M=8n, C_j=sum_(a<j) epsilon_a and
Phi(h)=h(h-1)/2+C_(M+h)-C_M, for a binary word epsilon. Let
T_(i,k)=Y^Phi(i-k), 1<=i<=n, 0<=k<=2n. The local window consists of
indices 6n+1,...,9n-1. Set E=68n^2+46n and V=120n^2+75n+7.
For every integral polynomial kernel row R of degree at most K,
r=9^K R(q) is an actual integral original-kernel vector and
||r||_infinity<=9^K max_k ||R_k||_1. This is direct evaluation of each
coefficient; no gcd or image index is removed. Its full original price is
5||r||_infinity 3^E. A row's own degree may replace the common K.

[[theory/models_computation/burst_compression/L9962_paid_constant_and_edge_ghosts/_index|L9962]] gives the constant and edge families. [[theory/models_computation/burst_compression/L9963_point_and_degree_polynomial_recovery/_index|L9963]] separates pure degree recovery from integral height. [[theory/models_computation/burst_compression/L9964_same_space_integral_height_repair/_index|L9964]] gives an exact failure of one basis and a paid family in its same space. [[theory/models_computation/burst_compression/L9965_cofinal_paid_ghost_supplier/_index|L9965]] is the open cofinal supplier.

The generic point lemma works for any rational evaluation. The ternary gain resides in the full original price and still requires the uniform arithmetic selection theorem. Full rational span suffices for the L4470/L4471 consumer; a full integer basis is unnecessary. L9956 and its consumed definitions are unchanged premises, not newly reviewed results.

## Failed row operators and surviving repair

Let S_j(k,a)=(k+1,a+Phi(j-k)-Phi(j-k-1)) and D_j=1-S_j on polynomial coefficient points. Projection to row j annihilates D_j, but the row-i displacement is j-i+epsilon_(M+j-k-1)-epsilon_(M+i-k-1), depending on k. For the order-three center word, D_2D_1 e_0=(1,-2Y,Y^2,0,...) has row-one residual Y^3-Y. Skipping row two, already killed by D_1, and applying D_3 gives (1,-Y-Y^2,Y^2,0,...) with residuals Y^3-Y^2 and Y^2-Y^3. These refute the two specified constructions, not all short signed configurations. LLL support counts do not prove the absence of sparse ghosts.

The edge response uses a paid interpolation polynomial instead. Distributed defects require simultaneous correction with paid degree and coefficient norm, still unproved. Cofactor correction alone can return to a cubic degree. Modular coefficient nullities are upper bounds only until matched by exact independent kernel rows; differences of modular nullities do not certify exact minimal polynomial degrees.

## Next mathematical link

Bound actual integral representatives spanning the evaluation image of the saturated coefficient body, using the binary increment structure. The exact order-six body and its six quotient constraints give a first test; the same fixed Thue-Morse family remains a separate test. A product-height bound or small quotient rank alone does not control the last needed evaluated direction. A proved source-avoiding pair selection could replace full-span selection, but must remain nonzero at one fixed ordinary source.

The main target L528, coverage gaps H and N, and bounded-run targets GE_bin=L9949, GE3=L9960 and GE11=L9961 stay open. Their complete original prices are retained in the existing projected-chart owner; no positive budget is a proof of fixed-source nonvanishing.
