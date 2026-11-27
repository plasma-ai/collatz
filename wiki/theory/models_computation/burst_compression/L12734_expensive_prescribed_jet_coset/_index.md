---
name: theory/models_computation/burst_compression/L12734_expensive_prescribed_jet_coset
title: "A cheap projected jet lattice can have an expensive prescribed lift"
desc: "A cheap projected jet lattice can have an expensive prescribed lift."
tags: []
sources: []
id: L12734
statement: |
  For n=10 and the local word 11000001000111111111111110011, with all other prefix bits zero, the complete polynomial profile lattices L_1 and L_2 have ranks 1 and 12. The projected jet lattice at t=2 has Euclidean determinant below 2^68, and L_2 has an integral basis with H<2^44. Nevertheless one specified jet class has H>2^424 for every integral lift in L_2. Thus even the bound n^100 times the projected determinant fails for this prescribed jet. This is not a negative minimum for a useful original image.
status: proved
tier: 0
depends_on: [L9981]
created: 2026-10-30T01:34:00Z
updated: 2026-10-30T02:06:04Z
---

# A cheap projected jet lattice can have an expensive prescribed lift

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L12734_expensive_prescribed_jet_coset/_proof|_proof]]: Exact argument, qualifications and finite evidence for the stated proposition.

***

Use the [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/profile_sections/conventions|fixed-word profiles and complete original maps]].
The [argument](_proof.md) establishes the statement at author-recorded tier 0.
No independent review or formal verification is recorded.
The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/profile_sections/evidence/_index|exact executable evidence]] checks the retained
finite constructions and arithmetic; it does not prove an unbounded supplier
or ordinary-source coverage.

**Dependency roles.** [[theory/models_computation/burst_compression/L9981_coefficient_profile_conditional_price/_index|L9981]] defines the complete polynomial profile and its height convention.

## Roadmap

The proposition is closed at its stated scope. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/profile_sections/_index|whole source-exclusion sketch]] keeps fixed-pin escape,
source acquisition and the separate language exclusions open.
