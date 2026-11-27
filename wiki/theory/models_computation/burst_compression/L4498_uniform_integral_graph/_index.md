---
name: theory/models_computation/burst_compression/L4498_uniform_integral_graph
title: "Uniform integral graphs with complete free-input prices"
desc: "Uniform integral graphs with complete free-input prices."
tags: []
sources: []
id: L4498
statement: |
  For every binary window at order n, the full-support unit graph and the adjacent terminal unit graph defined in the proof have integral power-series coefficients. An exact degree-L relation with free coefficient height H_f obeys the full-support bound 128(n+1)2^(3n)8^L H_f and, on the terminal support, the bound 64*8^L H_f. Their integral specializations obey respectively 128(n+1)(L+1)2^(3n)72^L H_f and 576*72^L H_f. The cofinal full-frame selector FS and single odd-input selector TO stated in the proof each exclude F(128/243) being an ordinary integer, with all original source costs retained.
status: proved
tier: 0
depends_on: ["L4493", "L4485", "L4486"]
created: 2026-10-28T18:40:00Z
updated: 2026-10-28T18:52:15Z
---

# Uniform integral graphs with complete free-input prices

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L4498_uniform_integral_graph/_proof|_proof]]: Binary slope bounds give an 8^L lift with full integer specialization and conditional source consumers.

***

**Statement.** For every binary window at order n, the full-support unit graph and the adjacent terminal unit graph defined in the proof have integral power-series coefficients. An exact degree-L relation with free coefficient height H_f obeys the full-support bound 128(n+1)2^(3n)8^L H_f and, on the terminal support, the bound 64*8^L H_f. Their integral specializations obey respectively 128(n+1)(L+1)2^(3n)72^L H_f and 576*72^L H_f. The cofinal full-frame selector FS and single odd-input selector TO stated in the proof each exclude F(128/243) being an ordinary integer, with all original source costs retained.

**Current verification record.** Author-recorded, tier 0. No independent review or formal verification is claimed.

The proof gives both analytic estimates, the exact terminating residual and the two conditional integer consumers. It does not assert that either selector exists cofinally.

**Dependency roles.** [[theory/models_computation/burst_compression/L4493_source_quotient_interface/_index|L4493 retains the original pair, full prefix denominator and fixed-integer consumer]]; [[theory/models_computation/burst_compression/L4486_terminal_block_parity/_index|L4486 identifies the specified terminal odd coordinate]]; [[theory/models_computation/burst_compression/L4485_weighted_tail_certificate/_index|L4485 converts its zero excess into a nonzero entire remainder]].

**Evidence.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/integral_graphs/evidence/_index|Exact retained relations test the original graph, both prices, and the control cycles]].

## Roadmap

The estimates and conditional implications are closed at author standing. [[theory/models_computation/burst_compression/L4662_cofinal_odd_free_input/_index|The cofinal supply of one terminating odd input remains open]]; it is not part of this theorem.
