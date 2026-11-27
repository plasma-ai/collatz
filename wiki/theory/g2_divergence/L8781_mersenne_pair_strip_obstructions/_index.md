---
name: theory/g2_divergence/L8781_mersenne_pair_strip_obstructions
title: "Unbounded residuals in literal Mersenne exponent comparisons"
desc: "Uniform centered residual bounds fail on positive Mersenne pairs; bounded negative cycles give a separate control."
tags: []
sources: []
id: L8781
statement: |
  Let X_0=3^(e+2)-1 and Y_0=3^e-1 for odd e>=1, and track the actual
  shortcut orbits by X_t+1=3^k_t*(Y_t+1)+C_t with k_0=2, C_0=0
  and k_(t+1)-k_t equal to their parity difference. The values |C_t|
  are unbounded over these positive ordinary pairs and finite times.
  The literal negative pair (-406,-46) has bounded complete depth
  envelopes on both coordinates and unbounded residual at such times.
  Neither assertion supplies a divergent positive counterexample or a
  failure for a fixed positive divergent H2 minimum.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T04:07:56Z
updated: 2026-10-28T04:20:01Z
---

# Unbounded residuals in literal Mersenne exponent comparisons

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L8781_mersenne_pair_strip_obstructions/_proof|_proof]]: Author-recorded argument with literal integer scope, dependency roles and controls.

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
