---
name: theory/g0_cycles/nonlinear_supported_generation/L9120_single_anchor_packet_integrality
desc: "One admissible source anchor pays ordinary integrality throughout a closed literal target, including after a finite transient."
tags: []
sources: []
id: L9120
statement: |
  Let x_j be rational source states with a common reduced denominator d,
  and let z=sum_j alpha_j*x_j with all alpha_j in (1/Q)Z. Suppose a finite
  path of branches T_a(x)=(3x+1)/2^a, a>=1, sends z to a positive periodic
  literal word v of length n>=1 and sum B, with D'=2^B-3^n. If gcd(Q,D')=1,
  every phase of v has reduced denominator dividing d. In particular d=1
  makes v an ordinary positive odd integer cycle with exactly its displayed
  valuations. For one ordinary nontrivial source of least odd maximum M,
  such a target contradicts minimality if it has a boundary which is a
  convex combination of source states and its complete maximum is below M.
  This is a conditional consumer, not a universal construction of the target.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:19:34Z
updated: 2026-10-29T00:22:30Z
---

# theory/g0_cycles/nonlinear_supported_generation/L9120_single_anchor_packet_integrality

[[theory/g0_cycles/nonlinear_supported_generation/_index|..]]

[[theory/g0_cycles/nonlinear_supported_generation/L9120_single_anchor_packet_integrality/_proof|_proof]]: One admissible source anchor pays ordinary integrality throughout a closed literal target, including after a finite transient.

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
