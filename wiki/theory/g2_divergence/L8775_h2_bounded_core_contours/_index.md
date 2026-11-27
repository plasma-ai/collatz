---
name: theory/g2_divergence/L8775_h2_bounded_core_contours
title: "Bounded-core contours of a divergent H2 grand orbit are finite"
desc: "The complete future-depth envelope forces a forward exit from every fixed core bound; inverse contour bounds then give finite components."
tags: []
sources: []
id: L8775
statement: |
  Let G be the positive grand orbit of a divergent shortcut Collatz
  integer having cofinally bounded complete envelopes
  D_x(t)=sup_(h>=0)(3*v2(T^(t+h)x+1)-2*h). In the odd-spine quotient
  of L8774, every connected component induced by U<=K is finite for
  each finite K. Each nonempty such component is a tree with exactly
  one outgoing forward boundary edge and 1+sum_v D(v) incoming
  boundary edges. No cheaper original vertex is thereby asserted.
status: proved
tier: 0
depends_on: ["L8774"]
created: 2026-10-28T01:20:09Z
updated: 2026-10-28T01:28:41Z
---

# Bounded-core contours of a divergent H2 grand orbit are finite

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L8775_h2_bounded_core_contours/_proof|_proof]]: Author-recorded argument, with exact hypotheses and controls.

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
