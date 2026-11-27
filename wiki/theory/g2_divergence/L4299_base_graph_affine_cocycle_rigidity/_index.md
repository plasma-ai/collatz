---
name: theory/g2_divergence/L4299_base_graph_affine_cocycle_rigidity
title: "Affine recodings on the sixteen-state filter graph"
desc: "A base-state affine repair supplies no second positive contraction on the full first image graph."
tags: []
sources: []
id: L4299
statement: |
  Let F=-1-X^2+X^4+X^5+X^6+X^7-X^8. On the sixteen-state labelled graph
  defined in L4298, assign a real slope rho,
  one real potential b_s to each vertex, and one binary digit delta_e to
  each edge e:s->t. Require 128b_t-243b_s+(lambda_e-9)rho=delta_e-9.
  If lambda_e is the graph output label, there are exactly 514 solutions
  and none has 0<rho<1. If lambda_e is the leading bit of s, there are
  exactly 514 solutions and exactly one has 0<rho<1; its slope is
  804341908383071/72057594037927936=F(243/128).
status: proved
tier: 0
depends_on: []
created: 2026-10-26T14:43:13Z
updated: 2026-10-26T14:57:14Z
---

# Affine recodings on the sixteen-state filter graph

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4299_base_graph_affine_cocycle_rigidity/_proof|_proof]]: Exact argument, hypotheses, computational reduction and remaining scope.

***

**Standing.** Author-recorded proof, tier 0, by Plasma AI. No independent
verification is asserted. The [full argument](_proof.md) and
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/evidence/_index|shared exact evidence]] state the proof and computational scope.

A base-state affine repair supplies no second positive contraction on the full first image graph.

## Roadmap

The stated proposition is proved at author standing. It does not resolve
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/_index|the remaining original-source H2 operation and coverage problem]].

## How to verify

Read the proof and, from the repository root, run:

~~~sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/evidence/main.py
~~~
