---
name: theory/models_computation/burst_compression/L4661_rational_degree_odd_frame
title: "Rational minimal degree need not supply an odd frame"
desc: "Rational minimal degree need not supply an odd frame."
tags: []
sources: []
id: L4661
statement: |
  For every n>=2 and binary window, let d be the largest Q[Y] kernel minimal index of the full matrix A in L4498. Then the integral coefficient kernel K_d contains n+1 relations whose free constant vectors, for L4498's unit pivot, have odd determinant.
status: refuted
tier: 0
depends_on: ["L4498"]
created: 2026-10-28T18:40:00Z
updated: 2026-10-28T18:52:15Z
---

# Rational minimal degree need not supply an odd frame

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L4661_rational_degree_odd_frame/_refutation|_refutation]]: Characteristic-two minimal indices obstruct the entire integral constant image, while exact one-degree padded frames repair the finite instances.

***

**Statement.** For every n>=2 and binary window, let d be the largest Q[Y] kernel minimal index of the full matrix A in L4498. Then the integral coefficient kernel K_d contains n+1 relations whose free constant vectors, for L4498's unit pivot, have odd determinant.

**Current verification record.** Author-recorded, tier 0. No independent review or formal verification is claimed.

There are exact binary-window counterexamples at $n=8$ and $n=10$. One-degree padding repairs both at heights below $R_n$, so this obstruction does not refute a cofinal degree-padded selector.

**Dependency role.** [[theory/models_computation/burst_compression/L4498_uniform_integral_graph/_index|L4498 defines the unit pivot and the complete lift price used for the repairs]].

**Evidence.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/integral_graphs/evidence/_index|Exact rational bases, characteristic-two elimination and integral padded frames certify both failure and repair]].

## Roadmap

The statement is refuted at author standing. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/integral_graphs/selection|Controlling degree padding and free coefficient height uniformly remains open]].
