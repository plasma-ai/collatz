---
name: theory/g0_cycles/nonlinear_supported_generation/L9123_native_convex_return_obstruction
desc: "Three exact native cycles admit no smaller integer target cycle with any boundary in their source hull."
tags: []
sources: []
id: L9123
statement: |
  For the odd map x -> (3x+k)/2^v2(3x+k), consider k=5,13,71
  and the cycles with exponent words 11111211212321115,12122,
  11211112221124113 respectively. Their (minimum,maximum) pairs are
  (187,2773),(319,557),(3985,34759). All positive integer cycles whose
  maximum is strictly below the respective source maximum have maxima
  {1,5,37,49},{1,13},{71,151,307} respectively, with one cycle per listed
  maximum. Thus no such target has a phase in the source convex hull.
  The source minima exceed17k, so native integrality and normalized
  height alone do not imply a strictly descending hull-intersecting
  target, even with changed clocks or arbitrary donor resets. This
  does not refute a supplier conditioned on a unit-offset integer source.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:19:34Z
updated: 2026-10-29T00:22:30Z
---

# theory/g0_cycles/nonlinear_supported_generation/L9123_native_convex_return_obstruction

[[theory/g0_cycles/nonlinear_supported_generation/_index|..]]

[[theory/g0_cycles/nonlinear_supported_generation/L9123_native_convex_return_obstruction/_proof|_proof]]: Three exact native cycles admit no smaller integer target cycle with any boundary in their source hull.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is a
complete argument for the stated conditional or finite result. No independent
review, formal verification, or proof of L526 is asserted.

The [[research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/carry_selection/joint_mixtures/reset_packets/_index|coarse packet construction]] explains the remaining
ordinary-source coverage problem and the separate frozen-support obligation.

## How to verify

Read the proof and run from the repository root:

    uv run --no-sync python -O wiki/research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/carry_selection/joint_mixtures/reset_packets/evidence/main.py

The [[research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/carry_selection/joint_mixtures/reset_packets/evidence/_index|evidence scope]] distinguishes exact finite
certificates from the general mathematical deductions.

## Roadmap

The stated result has no mathematical gap. Extending it to a universal
ordinary-source supplier remains open in the linked research sketch.
