---
name: theory/g0_cycles/nonlinear_supported_generation/L9113_rotation_splice_barrier
desc: "Whole rotations spread any nontrivial splice, and contracting whole-cycle blocks cannot lower every constituent maximum."
tags: []
sources: []
id: L9113
statement: |
  Fix a cyclic affine-word orbit with distinct real states and row maps
  x -> (q*x+d)/2^a, q>0, with positive prescribed exponents and full
  multiplier rho!=1. A closed word formed by concatenating complete
  rotations of that orbit's word either repeats one source phase or has
  maximum strictly above the source maximum and minimum strictly below
  its minimum. More generally, a closed concatenation of affine word
  blocks, each of multiplier in (0,1), has maximum at least M whenever
  the fixed-point orbit of every constituent block has maximum at least M.
  The comparison uses all boundary and intermediate values of each block;
  no integrality, support or target-existence conclusion is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T19:10:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g0_cycles/nonlinear_supported_generation/L9113_rotation_splice_barrier

[[theory/g0_cycles/nonlinear_supported_generation/_index|..]]

[[theory/g0_cycles/nonlinear_supported_generation/L9113_rotation_splice_barrier/_proof|_proof]]: Whole rotations spread any nontrivial splice, and contracting whole-cycle blocks cannot lower every constituent maximum.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) gives the
stated argument and its exact scope. No independent or Lean review is claimed.

The [[research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/carry_selection/_index|source-conditioned carry sketch]] explains which
construction this result constrains and keeps ordinary source selection
and frozen-support payment open.

## Evidence

Run the [[research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/carry_selection/evidence/_index|exact witnesses and complete finite graph checks]]:

    uv run --no-sync python -O wiki/research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/carry_selection/evidence/main.py

## Roadmap

The stated rotation-splice barrier is closed at author standing (tier 0; no independent review or Lean formalization). Ordinary source selection and frozen-support payment remain open in [[research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/carry_selection/_index|the source-conditioned carry sketch]]. This result does not prove L526 or supply a smaller ordinary cycle.
