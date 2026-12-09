---
name: theory/models_computation/growing_burst_arithmetic/L11607_native_price_increase
title: "The optimal native price need not decrease with width"
desc: "The optimal native price need not decrease with width."
tags: []
sources: []
id: L11607
statement: "Use the ordinary native windows and price of L11606 with b=N+1 and L=floor(3N/4). Let Pmin(N) be the infimum of B(a)/(2^L|Gamma(a)|) over nonzero useful integer kernel rows. For the unchanged original source 27, let P0 be the price of the retained primitive row at N=24 in assets/native_rows.json of the terminal-lift evidence. Exact rational primal-dual certificates give Pmin(26)/P0=282992122007327369867/278466648885709849950>1 and Pmin(28)/P0=183572856544015894688407/130296784021211837242140>1. Hence Pmin(26)>Pmin(24) and Pmin(28)>Pmin(24). These counterexamples add the actual new columns and impose no preserved-source-value or pair-ray restriction. They refute universal pointwise nonincrease, not a source-dependent eventual or cumulative bound."
status: proved
tier: 0
depends_on: ["L11606"]
created: 2026-10-29T12:10:00Z
updated: 2026-12-09T08:08:24Z
---

# The optimal native price need not decrease with width

[[theory/models_computation/growing_burst_arithmetic/_index|..]]

[[theory/models_computation/growing_burst_arithmetic/L11607_native_price_increase/_proof|_proof]]: Complete author argument at the stated scope.

***

Use the ordinary native windows and price of L11606 with b=N+1 and L=floor(3N/4). Let Pmin(N) be the infimum of B(a)/(2^L|Gamma(a)|) over nonzero useful integer kernel rows. For the unchanged original source 27, let P0 be the price of the retained primitive row at N=24 in assets/native_rows.json of the terminal-lift evidence. Exact rational primal-dual certificates give Pmin(26)/P0=282992122007327369867/278466648885709849950>1 and Pmin(28)/P0=183572856544015894688407/130296784021211837242140>1. Hence Pmin(26)>Pmin(24) and Pmin(28)>Pmin(24). These counterexamples add the actual new columns and impose no preserved-source-value or pair-ray restriction. They refute universal pointwise nonincrease, not a source-dependent eventual or cumulative bound.

## Standing and verification

Author-recorded, tier 0. Read [[theory/models_computation/growing_burst_arithmetic/L11607_native_price_increase/_proof|the complete argument]] and run [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/terminal_lifts/evidence/_index|the exact certificate checker]]. The finite checks are not independent review or a proof of an infinite Collatz exclusion.

## Scope and remaining question

The [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/terminal_lifts/directional_charge|directional construction and its cumulative gap]] places this result in the one-source proof sketch. No cofinal bounded-price estimate is asserted.

## Roadmap

The stated finite counterexamples to pointwise nonincrease of optimal native price are closed at author standing (tier 0; no independent review or Lean formalization). Proving an eventual or cumulative bounded-price estimate in [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/terminal_lifts/directional_charge|the directional-charge sketch]] remains open.
