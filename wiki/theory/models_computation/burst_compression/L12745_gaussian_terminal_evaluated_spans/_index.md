---
name: theory/models_computation/burst_compression/L12745_gaussian_terminal_evaluated_spans
title: "Explicit Gaussian and terminal-bit evaluated spans"
desc: "Explicit integral Gaussian and terminal-bit spans retain all evaluated profiles and their complete native prices."
tags: []
sources: []
id: L12745
statement: |
  For n>=2 and h in {9,25}, the complete evaluated profile with a zero local window has the n+1 explicit independent integral Gaussian rows in the proof, each of F<=2^n. A local window with its sole bit at 9n-1 has an explicit integral replacement of the first row, with F<=2^(n+2)h^(binom(n,2)+1); together with the n unchanged Gaussian rows it spans the complete rational point kernel. All rows have bounded-digit integral polynomial preimages with the original profile boundaries. These bounds give a positive quadratic leading coefficient in the uniform ternary surplus and a negative one in the analogous quinary surplus.
status: proved
tier: 0
depends_on: [L12738, L12106]
created: 2026-10-30T03:56:16Z
updated: 2026-10-30T03:56:16Z
---

# Explicit Gaussian and terminal-bit evaluated spans

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L12745_gaussian_terminal_evaluated_spans/_proof|_proof]]: Complete author argument and exact scope of the stated result.

***

Use [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/full_spans/conventions|the full evaluated profile and dual conventions]].
The [argument](_proof.md) establishes the stated result at author-recorded tier zero.
No independent mathematical review or formal verification is claimed.
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/full_spans/evidence/_index|The executable evidence]] checks the specified
finite cases and controls, not a uniform supplier or ordinary-source coverage.

**Dependency roles.** [[theory/models_computation/burst_compression/L12738_complete_evaluated_profile_lattice/_index|L12738]] supplies exact lifts and pricing; [[theory/models_computation/burst_compression/L12106_sharp_edge_profile_cutoffs/_index|L12106]] supplies the Gaussian edge construction context and the already-paid polynomial calibration.

## Roadmap

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/full_spans/_index|The whole source-exclusion sketch]] retains the uniform
supplier, actual-H2 acquisition and separate language obligations. No conclusion
about whole L528 follows unconditionally from this card.
