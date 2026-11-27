---
name: theory/models_computation/burst_compression/L12739_weighted_point_covolume
title: "A uniform quadratic covolume bound for evaluated profiles"
desc: "A uniform quadratic covolume bound for evaluated profiles."
tags: []
sources: []
id: L12739
statement: |
  For the evaluated lattice Lambda of L12738, let D=diag(h^(-(s_k-o_k))), I=[Z^n:A Z^(2n+1)], and C_q^2=3+2/(1-q^2). Then covol(Lambda D)=h^sigma sqrt(det(B B^T))/I <= C_q^n h^sigma/I, where B_(i,k)=q^(o_k+Phi(i-k)-m_i), sigma=sum_(i=1)^n(C_(6n+3i)-C_(8n-i)), and -floor((n-2)^2/4)<=sigma<=floor((n+2)^2/4). The bound is uniform in the binary word.
status: proved
tier: 0
depends_on: [L12738]
created: 2026-10-30T01:34:00Z
updated: 2026-10-30T02:06:04Z
---

# A uniform quadratic covolume bound for evaluated profiles

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L12739_weighted_point_covolume/_proof|_proof]]: Exact argument, qualifications and finite evidence for the stated proposition.

***

Use the [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/profile_sections/conventions|fixed-word profiles and complete original maps]].
The [argument](_proof.md) establishes the statement at author-recorded tier 0.
No independent review or formal verification is recorded.
The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/profile_sections/evidence/_index|exact executable evidence]] checks the retained
finite constructions and arithmetic; it does not prove an unbounded supplier
or ordinary-source coverage.

**Dependency roles.** [[theory/models_computation/burst_compression/L12738_complete_evaluated_profile_lattice/_index|L12738]] supplies the saturated point lattice, integral matrix and diagonal weights.

## Roadmap

The proposition is closed at its stated scope. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/profile_sections/_index|whole source-exclusion sketch]] keeps fixed-pin escape,
source acquisition and the separate language exclusions open.
