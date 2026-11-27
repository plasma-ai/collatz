---
name: theory/models_computation/burst_compression/L4496_ge_positive_partition_obstruction
title: "GE motif obstruction to every bounded positive partition"
desc: "GE motif obstruction to every bounded positive partition."
tags: []
sources: []
id: L4496
statement: |
  Suppose an odd positive integer x_0 realizes a prefix of N>=1 motifs,
  each either 1101110 or 1110110, for the 3x+1 shortcut map, with an odd endpoint after 7N steps. Partition
  its 2N complete-burst positive offset coordinates into k<=K nonempty
  groups, with no contiguity restriction. Put x_*=x_0/3^v3(x_0).
  After dividing the entire grouped coordinate vector by its full gcd,
  the canonical finite-place product is at least
  (5/(9x_*))^K*(243/128)^N. Thus a fixed infinite positive source
  of these motifs, if one exists, cannot admit a bounded positive
  partition with a power-saving product on cofinal complete-motif prefixes.
status: proved
tier: 0
depends_on: ["L4461"]
created: 2026-10-28T15:00:00Z
updated: 2026-10-28T15:56:15Z
---

# GE motif obstruction to every bounded positive partition

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L4496_ge_positive_partition_obstruction/_proof|_proof]]: Exact arguments with the original prefix costs and all integrality conditions retained.

***

**Statement.** Suppose an odd positive integer x_0 realizes a prefix of N>=1 motifs,
each either 1101110 or 1110110, for the 3x+1 shortcut map, with an odd endpoint after 7N steps. Partition
its 2N complete-burst positive offset coordinates into k<=K nonempty
groups, with no contiguity restriction. Put x_*=x_0/3^v3(x_0).
After dividing the entire grouped coordinate vector by its full gcd,
the canonical finite-place product is at least
(5/(9x_*))^K*(243/128)^N. Thus a fixed infinite positive source
of these motifs, if one exists, cannot admit a bounded positive
partition with a power-saving product on cofinal complete-motif prefixes.

**Current verification record.** Author-recorded, tier 0. No independent review or formal verification is claimed. [The proof](_proof.md) gives the uniform argument; finite checks do not replace it.

**Evidence and scope.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/source_quotient/evidence/_index|The exact evidence]] retains both failed automatic rules and their tested repairs. No infinite positive ordinary source is supplied by a finite word.

## Roadmap

The positive-partition obstruction is closed at author standing. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/source_quotient/ge_bin|Ordinary positive source exclusion for arbitrary GE motif strings]] remains open and has a separate bounded-exponent denominator cost.
