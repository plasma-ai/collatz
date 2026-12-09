---
name: theory/g0_cycles/nonlinear_supported_generation/L9117_equal_clock_transposition_barrier
desc: "Equal-clock block transpositions cannot create a different integral unit-offset cycle."
tags: []
sources: []
id: L9117
statement: |
  For a positive-letter exponent word consisting of m>=3 blocks of
  common length h and exponent sum B, suppose both it and a word obtained
  by transposing two blocks define integral cycles for offset +1 or -1
  and multiplier3. Then the transposed blocks are identical. Consequently
  for m=3 or4 no permutation of the blocks creates a different cycle up
  to rotation. The assertion does not cover arbitrary permutations for
  m>=5, unequal clocks or nonunit offsets.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T20:50:48Z
updated: 2026-12-09T08:08:24Z
---

# theory/g0_cycles/nonlinear_supported_generation/L9117_equal_clock_transposition_barrier

[[theory/g0_cycles/nonlinear_supported_generation/_index|..]]

[[theory/g0_cycles/nonlinear_supported_generation/L9117_equal_clock_transposition_barrier/_proof|_proof]]: Equal-clock block transpositions cannot create a different integral unit-offset cycle.

***

**Standing.** Author-recorded, tier0. The [proof](_proof.md)
states the argument and its scope. No independent review is claimed.

The [[research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/carry_selection/joint_mixtures/_index|joint carry and phase-mixture sketch]]
uses this result while retaining whole ordinary-source coverage and frozen
support as separate open obligations.

## Evidence

Run from the repository root:

    uv run --no-sync python -O wiki/research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/carry_selection/joint_mixtures/evidence/main.py

The [[research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/carry_selection/joint_mixtures/evidence/_index|evidence scope]]
distinguishes finite checks from the written all-period arguments.
This result does not prove L526.

## Roadmap

The stated equal-clock transposition barrier is closed at author standing (tier 0; no independent review or Lean formalization). Whole ordinary-source coverage and frozen-support payment remain open in [[research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/carry_selection/joint_mixtures/_index|the joint carry and phase-mixture sketch]].
