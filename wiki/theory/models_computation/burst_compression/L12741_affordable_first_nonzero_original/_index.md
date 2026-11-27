---
name: theory/models_computation/burst_compression/L12741_affordable_first_nonzero_original
title: "Every binary ramp has an affordable first nonzero original pair"
desc: "Every binary ramp has an affordable first nonzero original pair."
tags: []
sources: []
id: L12741
statement: |
  For every n>=2 and every infinite binary word, the native-three evaluated profile at cutoff zero contains an integral polynomial row R whose original pair is nonzero, with H(R)<=B_n+4n^2, where B_n=sqrt(n+1)(213/17)^(n/(2(n+1)))9^(floor((n+2)^2/4)/(n+1))I^(-1/(n+1)) and I is the index in L12739. In particular log2 H <= (log2 9)n/4+O(log n), uniformly in the word, and the complete original surplus grows quadratically. Nonzero original pair does not mean nonzero evaluation against a fixed rational source line. The analogous base-five construction has its negative binary-ramp profile credit.
status: proved
tier: 0
depends_on: [L12738, L12739, L12740]
created: 2026-10-30T01:34:00Z
updated: 2026-10-30T02:06:04Z
---

# Every binary ramp has an affordable first nonzero original pair

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L12741_affordable_first_nonzero_original/_proof|_proof]]: Exact argument, qualifications and finite evidence for the stated proposition.

***

Use the [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/profile_sections/conventions|fixed-word profiles and complete original maps]].
The [argument](_proof.md) establishes the statement at author-recorded tier 0.
No independent review or formal verification is recorded.
The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/profile_sections/evidence/_index|exact executable evidence]] checks the retained
finite constructions and arithmetic; it does not prove an unbounded supplier
or ordinary-source coverage.

**Dependency roles.** [[theory/models_computation/burst_compression/L12738_complete_evaluated_profile_lattice/_index|L12738]] converts weighted point size into a complete integral polynomial lift;
[[theory/models_computation/burst_compression/L12739_weighted_point_covolume/_index|L12739]] bounds the weighted covolume uniformly;
[[theory/models_computation/burst_compression/L12740_profiled_zero_original_contraction/_index|L12740]] excludes a zero-original minimizing vector by strict contraction.

## Roadmap

The proposition is closed at its stated scope. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/profile_sections/_index|whole source-exclusion sketch]] keeps fixed-pin escape,
source acquisition and the separate language exclusions open.
