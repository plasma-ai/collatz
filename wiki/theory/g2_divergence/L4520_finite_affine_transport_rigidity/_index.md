---
name: theory/g2_divergence/L4520_finite_affine_transport_rigidity
title: "Finite positive affine transport on one word-complete orbit"
desc: "Finite rational-affine anchor palettes with bounded output advances can only join a divergent word-complete input orbit."
tags: []
sources: []
id: L4520
statement: |
  Let T be the shortcut 3x+1 map and x_t=T^t(n) a divergent orbit
  of one positive integer whose parity tape contains every finite
  binary word. Let y_s=T^s(m) be another positive integer orbit.
  Suppose there are nonnegative integers s_t, a fixed integer K>=0,
  and a finite set P of rational pairs (a,b), with a>0, such that
  0<=s_(t+1)-s_t<=K and y_(s_t)=a_t*x_t+b_t for some (a_t,b_t)
  in P at every t>=0. The choices may depend on the entire future.
  Then y_s=x_u for some nonnegative s,u. The output need not be
  assumed divergent. Unbounded palettes, unbounded clock increments
  and relations with no finite affine representation are not covered.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T01:20:00Z
updated: 2026-10-27T01:31:01Z
---

# Finite positive affine transport on one word-complete orbit

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4520_finite_affine_transport_rigidity/_proof|_proof]]: State-dependent prefix removal eliminates variable clocks; recurrent actual affine identities then force a literal shared endpoint.

***

**Standing.** Author-recorded proof, tier 0; no independent review is asserted.

The [proof](_proof.md) first normalizes variable-clock affine machines,
then derives the needed identities from recurrent transitions on the
one actual divergent input. It assumes no causal selection rule and no
universal preservation of a positive-integer basin.

## How to verify

Read the proof's normalization, finite component lemma and recurrent
transition argument. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/evidence/_index|shared evidence recomputes the finite affine controls]],
including both cousin maps and output advances zero, one and two.
These checks test the algebra; the proof supplies the infinite statement.

## Roadmap

The theorem is complete at author standing. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/finite_transport|construction analysis explains the remaining alternatives]]:
growing palettes, unbounded advances, non-affine operations and
restricted input languages. No ordinary word-complete divergent orbit
is excluded by the shared-endpoint conclusion itself.
