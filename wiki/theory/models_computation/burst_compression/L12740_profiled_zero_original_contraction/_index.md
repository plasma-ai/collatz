---
name: theory/models_computation/burst_compression/L12740_profiled_zero_original_contraction
title: "Common original zeros contract within the evaluated profile"
desc: "Common original zeros contract within the evaluated profile."
tags: []
sources: []
id: L12740
statement: |
  At cutoff zero in L12738, write r_k=8^o_k Z_k/h^s_k and F(r)=max_k |r_k|/q^o_k. If r is nonzero and both original evaluations vanish, divide sum r_k U^k by cU-a, where a=2^(24n+7) and c=b^(16n+5). Multiplying its quotient coefficient vector by 2^(3n) gives a nonzero vector r' in the same evaluated profile lattice, with lower U degree and F(r')<=F(r)/(b^(14n+5)-2^(21n+7))<F(r). This is a full integral-profile repair of common-root division, not contraction of a nonzero rational-pin pair.
status: proved
tier: 0
depends_on: [L9966, L12738]
created: 2026-10-30T01:34:00Z
updated: 2026-10-30T02:06:04Z
---

# Common original zeros contract within the evaluated profile

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L12740_profiled_zero_original_contraction/_proof|_proof]]: Exact argument, qualifications and finite evidence for the stated proposition.

***

Use the [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/profile_sections/conventions|fixed-word profiles and complete original maps]].
The [argument](_proof.md) establishes the statement at author-recorded tier 0.
No independent review or formal verification is recorded.
The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/profile_sections/evidence/_index|exact executable evidence]] checks the retained
finite constructions and arithmetic; it does not prove an unbounded supplier
or ordinary-source coverage.

**Dependency roles.** [[theory/models_computation/burst_compression/L9966_integral_boundary_germ_certificate/_index|L9966]] supplies the common-zero division identity, whose profile closure and cost are established here;
[[theory/models_computation/burst_compression/L12738_complete_evaluated_profile_lattice/_index|L12738]] supplies the exact native profile parameterization.

## Roadmap

The proposition is closed at its stated scope. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/profile_sections/_index|whole source-exclusion sketch]] keeps fixed-pin escape,
source acquisition and the separate language exclusions open.
