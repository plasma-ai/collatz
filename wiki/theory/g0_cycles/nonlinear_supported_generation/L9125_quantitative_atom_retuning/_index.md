---
name: theory/g0_cycles/nonlinear_supported_generation/L9125_quantitative_atom_retuning
desc: "A two-atom retuning gives an explicit complete-maximum contraction with one possible conductor prime."
tags: []
sources: []
id: L9125
statement: "Let a positive rational unit-offset cyclic source be parsed into U=121 and V=131, and let M be its complete odd-phase maximum. Replacing U by 112 and V by 122, with boundary map H(x)=(29x-5)/38, gives a positive closed rational target of the same total clock, with every boundary at least 23/5 and complete maximum at most (29M-3)/38. If the source is ordinary integral, the target is ordinary integral when 19 does not divide the full conductor D, or when one atom boundary is 10 modulo 19. In the resonant case 19 divides D, this residue is necessary and sufficient and is invariant between atom boundaries. If the tiling has r copies of U and s of V, then 19 divides D exactly when r+2s is 0 modulo 18. Consequently an ordinary closed U,V intermediate target Z satisfying this integrality payment and 29M_Z-3<38M_0 contradicts a nontrivial ordinary source with least complete maximum M_0. No universal construction of Z or prime-support assertion is made."
status: proved
tier: 0
depends_on: [L9120]
created: 2026-10-29T03:47:02Z
updated: 2026-10-29T03:47:02Z
---

# theory/g0_cycles/nonlinear_supported_generation/L9125_quantitative_atom_retuning

[[theory/g0_cycles/nonlinear_supported_generation/_index|..]]

[[theory/g0_cycles/nonlinear_supported_generation/L9125_quantitative_atom_retuning/_proof|_proof]]: Exact joins, all-prefix peak guards, and the modulo-19 condition prove the quantitative consumer.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is a conditional, all-length affine construction. No independent review or proof of L526 is asserted.

**Dependency roles.** [[theory/g0_cycles/nonlinear_supported_generation/L9120_single_anchor_packet_integrality/_index|L9120 supplies the closed-word one-anchor denominator argument]] used to pay the retuned ordinary target. The new estimate allows a first generated target to exceed the original maximum within an explicit bound.

The [[research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/carry_selection/joint_mixtures/reset_packets/carry_lattices/retuning|retuning construction and resonance repairs]] retain a high rational control at the exceptional prime and delimit the tested affine alternatives. The [[research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/carry_selection/joint_mixtures/reset_packets/carry_lattices/_index|selection sketch]] keeps generation of the required closed ordinary intermediate target open.

## How to verify

Read the proof and run from the repository root:

    uv run --no-sync python -O wiki/research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/carry_selection/joint_mixtures/reset_packets/carry_lattices/evidence/main.py

The [[research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/carry_selection/joint_mixtures/reset_packets/carry_lattices/evidence/_index|evidence scope]] identifies exact affine prefix checks, the exceptional residue, the native sharp control, and the finite repair classifications.

## Roadmap

The conditional construction has no mathematical gap. A universal source-conditioned supplier of the paid intermediate cycle remains open.
