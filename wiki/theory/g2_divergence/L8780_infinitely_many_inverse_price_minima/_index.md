---
name: theory/g2_divergence/L8780_infinitely_many_inverse_price_minima
title: "Infinitely many inverse minima for every fixed proper price"
desc: "Every fixed proper price has infinitely many positive-depth inverse minima."
tags: []
sources: []
id: L8780
statement: |
  For every fixed real p>=1, infinitely many positive-depth odd-spine
  vertices (U,D) have no inverse ancestor with strictly smaller
  J_p(U,D)=2^D*U^p. Consequently universal inverse descent in this price
  cannot have only finitely many exceptional positive-depth vertices.
  Forward and mixed paths, and suppliers conditioned on divergent H2
  minimality, are outside the assertion.
status: proved
tier: 0
depends_on: ["L8774"]
created: 2026-10-28T04:07:56Z
updated: 2026-10-28T04:20:01Z
---

# Infinitely many inverse minima for every fixed proper price

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L8780_infinitely_many_inverse_price_minima/_proof|_proof]]: Author-recorded argument with literal integer scope, dependency roles and controls.

***

**Standing.** Author-recorded by Plasma AI, tier 0. The argument and
exact checks have no independent review or formal verification. This is
not a proof of L528.

## How to verify

Read the [argument](_proof.md). The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/spine_contours/coverage/evidence/_index|shared local evidence]]
checks the finite witnesses and algebra at its stated scope; the quantified
conclusions use the written argument.

## Roadmap

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/spine_contours/coverage/_index|original-source coverage sketch]] states how this
result constrains the proposed descent and preserves the unresolved
minimum-conditioned supplier. No further obligation is claimed for this
statement beyond its author-recorded verification standing.
