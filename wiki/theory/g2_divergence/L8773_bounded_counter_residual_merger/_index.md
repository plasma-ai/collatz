---
name: theory/g2_divergence/L8773_bounded_counter_residual_merger
title: "Bounded counter residuals force merger on a word-complete input"
desc: "An actual-integer residual lattice and a reset word remove the need for a lower bound on the ternary slope counter."
tags: []
sources: []
id: L8773
statement: |
  Let x_t and y_t be positive integer shortcut 3x+1 orbits, with
  e_t=x_t mod 2 and delta_t=y_t mod 2. Suppose integers k_t satisfy
  k_(t+1)-k_t=e_t-delta_t, and C_t=x_t+1-3^k_t(y_t+1) is uniformly
  bounded in absolute value. If the parity tape of x contains every finite
  binary word, then x_t=y_t for some t. No lower bound on k_t is assumed.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T01:20:09Z
updated: 2026-10-28T01:28:41Z
---

# Bounded counter residuals force merger on a word-complete input

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L8773_bounded_counter_residual_merger/_proof|_proof]]: Author-recorded argument, with exact hypotheses and controls.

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
