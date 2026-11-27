---
name: theory/models_computation/burst_compression/L12737_residual_lift_conditioning
title: "An exact real bound for a complete residual lift"
desc: "An exact real bound for a complete residual lift."
tags: []
sources: []
id: L12737
statement: |
  Let F be a full row basis of a residual kernel in m free coordinates and L its full lifted basis in coefficient coordinates. If w is the largest coordinate-polynomial window length, then every residual vector f in their real row space satisfies H(lift(f))^2 <= w m tr((F F^T)^(-1)L L^T) ||f||_infinity^2. The trace is invariant under invertible changes of the residual basis, including full-rank finite-index congruence restrictions. This bounds the real lift, not the least integral useful residual vector.
status: proved
tier: 0
depends_on: []
created: 2026-10-30T01:34:00Z
updated: 2026-10-30T02:06:04Z
---

# An exact real bound for a complete residual lift

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L12737_residual_lift_conditioning/_proof|_proof]]: Exact argument, qualifications and finite evidence for the stated proposition.

***

Use the [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/profile_sections/conventions|fixed-word profiles and complete original maps]].
The [argument](_proof.md) establishes the statement at author-recorded tier 0.
No independent review or formal verification is recorded.
The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/profile_sections/evidence/_index|exact executable evidence]] checks the retained
finite constructions and arithmetic; it does not prove an unbounded supplier
or ordinary-source coverage.

## Roadmap

The proposition is closed at its stated scope. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/profile_sections/_index|whole source-exclusion sketch]] keeps fixed-pin escape,
source acquisition and the separate language exclusions open.
