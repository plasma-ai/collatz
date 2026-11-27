---
name: theory/models_computation/burst_compression/L12735_index_one_shift_minimum_drop
title: "The last profile minimum can decrease at shift index one"
desc: "The last profile minimum can decrease at shift index one."
tags: []
sources: []
id: L12735
statement: |
  For the specified Thue--Morse prefix at n=8, the complete polynomial lattices have ranks 16 at t=1 and 25 at t=2, and L_2=L_1+Y L_1 as integral lattices. Every real-spanning family in L_1 has maximum H>2^14, whereas L_2 has an integral basis of maximum H=8257<2^14. A strict decrease of the last minimum therefore does not require a nontrivial saturation index.
status: proved
tier: 0
depends_on: [L9981]
created: 2026-10-30T01:34:00Z
updated: 2026-10-30T02:06:04Z
---

# The last profile minimum can decrease at shift index one

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L12735_index_one_shift_minimum_drop/_proof|_proof]]: Exact argument, qualifications and finite evidence for the stated proposition.

***

Use the [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/profile_sections/conventions|fixed-word profiles and complete original maps]].
The [argument](_proof.md) establishes the statement at author-recorded tier 0.
No independent review or formal verification is recorded.
The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/profile_sections/evidence/_index|exact executable evidence]] checks the retained
finite constructions and arithmetic; it does not prove an unbounded supplier
or ordinary-source coverage.

**Dependency roles.** [[theory/models_computation/burst_compression/L9981_coefficient_profile_conditional_price/_index|L9981]] defines the two complete coefficient-profile bodies.

## Roadmap

The proposition is closed at its stated scope. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/profile_sections/_index|whole source-exclusion sketch]] keeps fixed-pin escape,
source acquisition and the separate language exclusions open.
