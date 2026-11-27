---
name: theory/g2_divergence/L4538_bounded_mean_transport_coasting
title: "Bounded-mean finite affine transport forces merger or coasting"
desc: "A pointwise finite rational palette with a linear cumulative clock on a word-complete divergent orbit forces merger or zero lower exponential growth."
tags: []
sources: []
id: L4538
statement: |
  Let x_t=T^t(n) be an ordinary positive divergent shortcut Collatz
  orbit whose parity tape contains every finite binary word. Let
  y_s=T^s(m) be another ordinary positive orbit. Suppose
  y_(s_t)=a_t x_t+b_t at every integer t>=0, where (a_t,b_t)
  belongs to one finite rational palette with a_t>0, the integer
  clock s_t is nondecreasing, and s_t<=M(t+1) for one finite M.
  Then the two orbits share an endpoint, or
  liminf_(t->infinity) log(x_t)/t=0. For exact affine branch
  identities the advance k is automatically bounded by
  k=1+v2(a_t)-v2(a_(t+1)), without a clock-bound assumption.
status: proved
tier: 0
depends_on: [L4520]
created: 2026-10-27T18:15:00Z
updated: 2026-10-27T18:18:06Z
---

# Bounded-mean finite affine transport forces merger or coasting

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4538_bounded_mean_transport_coasting/_proof|_proof]]: A pointwise finite rational palette with a linear cumulative clock on a word-complete divergent orbit forces merger or zero lower exponential growth.

***

**Standing.** Author-recorded by Plasma AI, tier 0. No independent
review or whole-target proof is asserted.

The coasting alternative remains open for an actual divergent H2 integer. H2 and reciprocal summability supply no positive lower exponential growth rate here.

**Dependency role.** [[theory/g2_divergence/L4520_finite_affine_transport_rigidity/_index|L4520 supplies finite-prefix normalization and the finite normalized graph killing word]]. The argument supplies the bound for pointwise edges with a cumulative clock.

## How to verify

Read the [argument](_proof.md), then run the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/supplier_boundaries/evidence/_index|exact replay]]. Finite tests check
identities and witnesses; the quantified conclusion rests on the argument.

## Roadmap

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/supplier_boundaries/_index|supplier analysis]] retains the original-source
and whole-future obligations that remain open.
