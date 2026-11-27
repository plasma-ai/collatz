---
name: theory/models_computation/burst_compression/L4663_scalar_degree_surrogate
title: "A scalar minimal-index surrogate overpays constant words"
desc: "A scalar minimal-index surrogate overpays constant words."
tags: []
sources: []
id: L4663
statement: |
  For every fixed infinite binary word, cofinally many n>=6 divisible by three satisfy S_Q-(r-1)d_min(F_2)<=floor(5n^2/2), where S_Q is the sum of rational kernel minimal indices, d_min(F_2) the smallest binary kernel minimal index, and r the kernel rank on L4498's adjacent terminal support.
status: refuted
tier: 0
depends_on: ["L4498"]
created: 2026-10-28T21:10:00Z
updated: 2026-10-28T21:16:09Z
---

# A scalar minimal-index surrogate overpays constant words

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L4663_scalar_degree_surrogate/_refutation|_refutation]]: A fixed all-zero word disproves the universal scalar estimate.

***

**Statement.** For every fixed infinite binary word, cofinally many n>=6 divisible by three satisfy S_Q-(r-1)d_min(F_2)<=floor(5n^2/2), where S_Q is the sum of rational kernel minimal indices, d_min(F_2) the smallest binary kernel minimal index, and r the kernel rank on L4498's adjacent terminal support.

**Current verification record.** Author-recorded, tier 0. No independent review or formal verification is claimed.

The all-zero word violates the scalar estimate at every n>=30, while explicit odd inputs have quadratic degree and pay the original price. L4662 is not refuted.

**Dependency roles.** [[theory/models_computation/burst_compression/L4498_uniform_integral_graph/_index|L4498 defines the terminal support and the price which the counterexample still pays]].

**Evidence.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/integral_graphs/degree_and_folding/evidence/_index|Exact retained inputs and polynomial checks test the displayed constructions and counterexamples]].

## Roadmap

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/integral_graphs/degree_and_folding/_index|The cofinal degree, parity and height problem remains at its exact integral residual]].
