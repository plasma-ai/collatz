---
name: theory/models_computation/burst_compression/L11435_finite_complete_native_images
title: Complete polynomial images at finite native windows
desc: Four fixed Thue-Morse windows have full integral images and paid odd vectors; the period-ten
  restriction is retained.
tags: []
sources: []
id: L11435
statement: For the fixed Thue-Morse word epsilon_j=popcount(j) mod 2, with native rows 1..n, columns
  c..2n, M=18n, and q=8/9, the full degree-L evaluated integral polynomial image equals ker A(q)
  intersect Z^(2n-c+1) at (n,c,L)=(6,5,75),(12,7,568),(24,14,3673),(36,19,11667). At each window
  the retained image has odd coordinate c+n and height at most R_n=9^(n^2+1)2^(16n^2). For the
  fixed period-ten word 1010010101 at n=9,M=162,c=6, the same construction proves 11 Lambda contained
  in J_238 and gives a paid specified-odd image. No cofinal bound is asserted.
status: proved
tier: 0
depends_on:
- L11433
- L11434
created: '2026-10-29T11:17:03Z'
updated: 2026-10-29T11:24:46Z
---

# Complete polynomial images at finite native windows

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L11435_finite_complete_native_images/_proof|_proof]]: The complete argument, its exact finite inputs where needed, and its scope.

***

For the fixed Thue-Morse word epsilon_j=popcount(j) mod 2, with native rows 1..n, columns c..2n, M=18n, and q=8/9, the full degree-L evaluated integral polynomial image equals ker A(q) intersect Z^(2n-c+1) at (n,c,L)=(6,5,75),(12,7,568),(24,14,3673),(36,19,11667). At each window the retained image has odd coordinate c+n and height at most R_n=9^(n^2+1)2^(16n^2). For the fixed period-ten word 1010010101 at n=9,M=162,c=6, the same construction proves 11 Lambda contained in J_238 and gives a paid specified-odd image. No cofinal bound is asserted.

**Current verification record.** Author-recorded, tier 0. The [[theory/models_computation/burst_compression/L11435_finite_complete_native_images/_proof|proof]] and [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/evaluated_images/scalar_gluing/evidence/_index|exact finite evidence]] retain the stated costs and scope. No independent or formal verification is claimed.

**Dependency roles.** [[theory/models_computation/burst_compression/L11433_complete_scalar_gluing/_index|L11433 constructs integral polynomial preimages of the complete scalar gcd]]; [[theory/models_computation/burst_compression/L11434_simultaneous_minor_degree_correction/_index|L11434 certifies the simultaneous degree and common-factor corrections]].

## Roadmap

The listed finite images and paid inputs are closed at author standing. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/evaluated_images/scalar_gluing/remaining_gap|The cofinal specified-odd supplier]] remains open for one fixed word as its order grows.
