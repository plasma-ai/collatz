---
name: theory/models_computation/burst_compression/L4463_bounded_gap_signed_merge
title: "Uniform bounded-gap signed merge cost"
desc: "A fixed first gap of three admits unbounded signed merge cost on exact positive finite realizers."
tags: []
sources: []
id: L4463
statement: |
  For every fixed g there is C_g such that merging the first two contiguous
  signed P5 groups of any positive integer window whose first group has binary
  length at most g multiplies the absolute primitive-deposit product by at
  most C_g.
status: refuted
tier: 0
depends_on: []
created: 2026-10-27T16:43:58Z
updated: 2026-10-27T16:43:58Z
---

# Uniform bounded-gap signed merge cost

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L4463_bounded_gap_signed_merge/_refutation|_refutation]]: A bounded real signed deposit makes the primitive merge cost grow exponentially in the following block length.

***

**Statement.** For every fixed g there is C_g such that merging the first two contiguous signed P5 groups of any positive integer window whose first group has binary length at most g multiplies the absolute primitive-deposit product by at most C_g.

**Current verification record.** Author-recorded, tier 0. The counterexample is in [_refutation.md](_refutation.md). No independent review or formal verification is claimed.

**Evidence.** The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/evidence/_index|exact finite checks and their domain]]
retain ordinary positive realizers, full products and controls. They do not
prove an infinite-orbit assertion or independently verify the prose.

## Roadmap

The stated counterexample has no unresolved mathematical step in the author argument; independent review remains absent.

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/_index|whole implication and remaining gaps]] explain
what these results establish toward the bounded-depth divergence target.
