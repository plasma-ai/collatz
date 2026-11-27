---
name: theory/g2_divergence/L4562_completion_size_control
title: "Finite completion and size bounds do not force formal H2 transport"
desc: "Finite completion and size bounds do not force formal H2 transport."
tags: []
sources: []
id: L4562
statement: |
  For integers u>=68 concatenate formal paired stages
  X_u=1^(21u)0 1^(35u-1)0^(32u-1)1 and Y_u=1^(56u)0^(32u).
  On the prescribed positive-real shortcut branches, initialize
  the shifted input at 4M and output at M, M=2^4304.
  Both real histories diverge, have finite completion coordinates,
  and K_Y(t)/K_X(t)<(M+10)/(4M)<9/10 for every t.
  Every formal odd-run depth is at most log2(the corresponding
  shifted real value)-1. The input tape is H2 and output tape H1.
  Nevertheless neither prescribed tape is the ordinary integer
  orbit of its initial value: first parity failures occur at
  times 1428 and 3808. Thus finite completion, a strict
  normalized cost and these size bounds alone do not force
  formal H2 transport. No ordinary divergent pair is constructed.
status: proved
tier: 0
depends_on: ["L4551", "L4559"]
created: 2026-10-26T23:00:00Z
updated: 2026-10-26T23:06:59Z
---

# Finite completion and size bounds do not force formal H2 transport

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4562_completion_size_control/_proof|_proof]]: Finite completion and strict source ratio coexist with opposite formal horns.

***

**Standing.** Author-recorded proof, tier 0, by Plasma AI. No independent
examination, grade or Lean warrant is asserted. The [proof](_proof.md)
retains every hypothesis and limitation; no proof of L528 is claimed.

**Dependency roles.** [[theory/g2_divergence/L4551_count_balanced_formal_horns/_index|L4551 supplies the opposite-horn formal tapes]];
[[theory/g2_divergence/L4559_small_normalized_reset_variation_control/_index|L4559 supplies their finite reciprocal multiplier sums]].

**Role.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/excursion_transport/companions/completion_budget/_index|The completion-budget sketch]]
places this result in the whole-target argument and identifies the remaining
one-integer supplier.

## How to verify

Read the proof and [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/excursion_transport/companions/completion_budget/evidence/_index|the exact finite evidence scope]].
The finite tests use integer and rational arithmetic and retain their input
words. They do not establish a cofinal supplier.

## Roadmap

The displayed statement is complete at author standing. Cofinal endpoint
availability on one divergent positive H2 source remains open.
