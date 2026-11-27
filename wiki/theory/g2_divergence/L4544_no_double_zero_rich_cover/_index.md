---
name: theory/g2_divergence/L4544_no_double_zero_rich_cover
title: "Richness without double zeros forces nonvertical-cover merger"
desc: "Exact normalized transport in a finite nonvertical algebraic cover reaches identity when every word without consecutive zeros occurs arbitrarily late."
tags: []
sources: []
id: L4544
statement: |
  Under normalized rule (N), with positive rational 2-adic-unit slope
      A and 2-adically integral offset B, an infinite rational state path
      in a fixed finite union of nonvertical algebraic curves over Q
      reaches (1,0) if its input tape contains every finite binary word
      without consecutive zeros arbitrarily late. A literal synchronous
      pair then merges. The tape itself need not avoid 00. No assertion
      is made for every 00-avoiding tape, for vertical components, or
      for an infinite family of curves. The same restriction holds for
      native 3x-1 and 5x+1 normalized transitions.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T20:40:00Z
updated: 2026-10-27T20:52:49Z
---

# Richness without double zeros forces nonvertical-cover merger

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4544_no_double_zero_rich_cover/_proof|_proof]]: Exact normalized transport in a finite nonvertical algebraic cover reaches identity when every word without consecutive zeros occurs arbitrarily late.

***

**Standing.** Author-recorded by Plasma AI, tier 0. No independent
review, formal verification, or whole-target solution is asserted.

This sharpens the richness hypothesis of [[theory/g2_divergence/L4539_finite_algebraic_transport_rigidity/_index|L4539’s nonvertical-cover argument]]. The proof is given in full here and does not import a height bound.

## How to verify

Read the [argument](_proof.md). The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/paired_source_charge/evidence/_index|exact evidence]] checks the stated finite examples
and controls. Quantified conclusions rest on the argument, not on a finite search.

## Roadmap

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/paired_source_charge/_index|paired-source argument]] explains the implication for
original-source descent and the missing coverage. L528 remains open.
