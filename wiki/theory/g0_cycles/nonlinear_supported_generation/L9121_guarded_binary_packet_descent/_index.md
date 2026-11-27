---
name: theory/g0_cycles/nonlinear_supported_generation/L9121_guarded_binary_packet_descent
desc: "Three explicit binary source packets generate closed integral targets with strictly smaller complete maxima."
tags: []
sources: []
id: L9121
statement: |
  Put E=12211121122, F=1222, S=1222122 and let E'=11211321211,
  F'=2131, S'=2131131. No least-maximum nontrivial positive ordinary
  3x+1 odd cycle has an exponent word cyclically tiled by E,F,S.
  More precisely, from any ordinary cycle with such a tiling and all states
  at least17, replace each tile by its primed word and use the boundary map
  H(x)=(39x+19)/32. The result is a closed positive ordinary odd cycle
  with the same total length and exponent sum, with a boundary at least17,
  and with every target phase strictly below the source maximum.
  This does not assert that every binary source is tiled by these words,
  that the target is binary, or that its primes belong to source support.
status: proved
tier: 0
depends_on: [L9120]
created: 2026-10-29T00:19:34Z
updated: 2026-10-29T00:22:30Z
---

# theory/g0_cycles/nonlinear_supported_generation/L9121_guarded_binary_packet_descent

[[theory/g0_cycles/nonlinear_supported_generation/_index|..]]

[[theory/g0_cycles/nonlinear_supported_generation/L9121_guarded_binary_packet_descent/_proof|_proof]]: Three explicit binary source packets generate closed integral targets with strictly smaller complete maxima.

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
