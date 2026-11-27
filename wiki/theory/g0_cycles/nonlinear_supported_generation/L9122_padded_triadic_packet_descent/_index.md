---
name: theory/g0_cycles/nonlinear_supported_generation/L9122_padded_triadic_packet_descent
desc: "A positive three-phase anchor gives strict cycle descent on arbitrary concatenations of one-run-padded packets."
tags: []
sources: []
id: L9122
statement: |
  Let U=1111312123 and V=1221131212. No least-maximum nontrivial
  positive ordinary 3x+1 odd cycle is cyclically tiled by blocks 1^r U,
  where each r is an arbitrary nonnegative integer. For any ordinary
  source with such a tiling and all states at least17, replacing each
  1^r U by 1^r V and using H(x)=(47x+23)/24 gives a closed positive
  ordinary odd target of strictly smaller complete maximum, with a boundary
  at least17 and the same total clock. No universal tiling or support
  conclusion is asserted.
status: proved
tier: 0
depends_on: [L9120]
created: 2026-10-29T00:19:34Z
updated: 2026-10-29T00:22:30Z
---

# theory/g0_cycles/nonlinear_supported_generation/L9122_padded_triadic_packet_descent

[[theory/g0_cycles/nonlinear_supported_generation/_index|..]]

[[theory/g0_cycles/nonlinear_supported_generation/L9122_padded_triadic_packet_descent/_proof|_proof]]: A positive three-phase anchor gives strict cycle descent on arbitrary concatenations of one-run-padded packets.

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
