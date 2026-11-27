---
name: theory/models_computation/burst_compression/L4495_quotient_line_consumer
title: "Conditional exclusion by the short quotient line"
desc: "Conditional exclusion by the short quotient line."
tags: []
sources: []
id: L4495
statement: |
  Fix one binary word and use L4493 and L4494. If, cofinally in n, the
  first Gauss-reduced quotient vector of Lambda_3 either has squared
  norm greater than (2n+1)R_n^2 or spans a line of actual slope outside
  the ordinary integers at least 129 (including a vertical line), then
  F(128/243) is not an ordinary integer at least 129 in Q_2. It suffices
  instead that each fixed integer w>=129 fails to be the short-line
  slope at arbitrarily large orders. The exact three-integral minimum
  can be found by the two-vector Gauss procedure specified in the proof.
status: proved
tier: 0
depends_on: ["L4493", "L4494"]
created: 2026-10-28T15:00:00Z
updated: 2026-10-28T15:56:15Z
---

# Conditional exclusion by the short quotient line

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L4495_quotient_line_consumer/_proof|_proof]]: Exact arguments with the original prefix costs and all integrality conditions retained.

***

**Statement.** Fix one binary word and use L4493 and L4494. If, cofinally in n, the
first Gauss-reduced quotient vector of Lambda_3 either has squared
norm greater than (2n+1)R_n^2 or spans a line of actual slope outside
the ordinary integers at least 129 (including a vertical line), then
F(128/243) is not an ordinary integer at least 129 in Q_2. It suffices
instead that each fixed integer w>=129 fails to be the short-line
slope at arbitrarily large orders. The exact three-integral minimum
can be found by the two-vector Gauss procedure specified in the proof.

**Current verification record.** Author-recorded, tier 0. No independent review or formal verification is claimed. [The proof](_proof.md) gives the uniform argument; finite checks do not replace it.

**Evidence and scope.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/source_quotient/evidence/_index|The exact evidence]] retains both failed automatic rules and their tested repairs. No infinite positive ordinary source is supplied by a finite word.

## Roadmap

The conditional consumer and finite minimum algorithm are closed at author standing. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/source_quotient/selection|Their uniform arithmetic input]] remains open; this is not a proof of binary-ramp exclusion or L528.
