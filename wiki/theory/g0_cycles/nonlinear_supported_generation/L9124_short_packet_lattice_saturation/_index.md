---
name: theory/g0_cycles/nonlinear_supported_generation/L9124_short_packet_lattice_saturation
desc: "Actual source recurrences force dyadic saturation of specified short packet lattices."
tags: []
sources: []
id: L9124
statement: "Let integer states obey 2^a_i x_(i+1)=3x_i+k, with positive integer exponents. For a cyclic source with a_i in {1,2} and primitive exponent period greater than four, the columns (1,2^(a_i+a_(i+1)),3+2^a_i,x_i) have rank four modulo every odd prime not dividing k. For any finite or cyclic unit-offset integer source containing the four consecutive exponent patterns 1112,1121,1122,2111, the columns (1,2^S_3(i),C_3(i),x_i), over all available length-three blocks, have rank four modulo every odd prime. In either unit-offset case the integer column lattice becomes Z[1/2]^4 after localization. A right-hand side with first coordinate one in this localized lattice and in the relative interior of the full column hull has strictly positive dyadic coefficients on all columns. No corresponding assertion on a proper face or about cyclic target selection is made."
status: proved
tier: 0
depends_on: []
created: 2026-10-29T03:47:02Z
updated: 2026-10-29T03:47:02Z
---

# theory/g0_cycles/nonlinear_supported_generation/L9124_short_packet_lattice_saturation

[[theory/g0_cycles/nonlinear_supported_generation/_index|..]]

[[theory/g0_cycles/nonlinear_supported_generation/L9124_short_packet_lattice_saturation/_proof|_proof]]: Local recurrences and finite pair graphs prove the stated short-packet lattice saturation.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) uses exact local algebra and a complete eight-graph reduction. No independent verification or proof of L526 is asserted.

The statement concerns one actual integer source. Its full column lattice supplies arithmetic representations; positivity on an exposed face and closed literal assembly require additional input. The [[research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/carry_selection/joint_mixtures/reset_packets/carry_lattices/representations|source-conditioned representation account]] gives the precise scope, and [[research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/carry_selection/joint_mixtures/reset_packets/carry_lattices/selection_failures|literal and face counterexamples]] prevent the stronger inference.

## How to verify

Read the proof and run from the repository root:

    uv run --no-sync python -O wiki/research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/carry_selection/joint_mixtures/reset_packets/carry_lattices/evidence/main.py

The [[research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/carry_selection/joint_mixtures/reset_packets/carry_lattices/evidence/_index|evidence scope]] identifies the finite graph enumeration, determinant certificates, ordinary open witness, and retained controls.

## Roadmap

The stated lattice assertions have no mathematical gap. Selecting a paid integer point on the required literal slice and assembling a closed target remain open in the linked research sketch.
