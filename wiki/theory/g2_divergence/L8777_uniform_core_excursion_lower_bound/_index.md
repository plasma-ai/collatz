---
name: theory/g2_divergence/L8777_uniform_core_excursion_lower_bound
title: "An all-attachment lower bound for original core excursions"
desc: "A closed 23-vertex contour in the family 8^N-5 forces every cheaper grand-orbit connection to exceed twelve times the original core minus two."
tags: []
sources: []
id: L8777
statement: |
  Let N>=23 be odd, n=8^N-5, U=(n+1)/4 and K=12*U-2. In
  L8774's full odd-spine graph the component of (U,2) induced by cores
  <=K consists exactly of (U_j,2) for 0<=j<=21 and (8*U-1,0), where
  U_j=2^(3*(N-j)-2)*9^j-1. It has no vertex lexicographically below
  (U,2). Every graph connection from n to a positive source with
  cheaper original ordinary order must therefore visit core >=12*U-1,
  regardless of its join time. This is a lower bound, not an existence
  or attainment assertion for such sources.
status: proved
tier: 0
depends_on: ["L8774"]
created: 2026-10-28T01:20:09Z
updated: 2026-10-28T01:28:41Z
---

# An all-attachment lower bound for original core excursions

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L8777_uniform_core_excursion_lower_bound/_proof|_proof]]: Author-recorded argument, with exact hypotheses and controls.

***

**Standing.** Author-recorded by Plasma AI, tier 0. This is a complete
argument at its stated scope, with no independent review or formal verification.
It is not a proof of L528.

## How to verify

Read the [argument](_proof.md). The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/spine_contours/evidence/_index|local exact evidence]]
replays the finite witnesses and controls; it does not replace the quantified
argument or supply the missing original-source selector.

## Roadmap

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/spine_contours/_index|original-source contour sketch]] explains this result's role
and its limits in the proposed descent. The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/spine_contours/limits|failure and scope
analysis]] records the still-open forcing implication.
