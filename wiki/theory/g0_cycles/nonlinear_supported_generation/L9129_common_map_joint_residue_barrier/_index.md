---
name: theory/g0_cycles/nonlinear_supported_generation/L9129_common_map_joint_residue_barrier
desc: "A complete 41580-pair classification isolates the joint residue failure of eventually guarded common maps."
tags: []
sources: []
id: L9129
statement: "Set U=22221111, V=222211, W=2222111111. Consider increasing rational affine maps H with literal replacements of each type at exactly that type's length and exponent sum, such that every target prefix, including endpoints, is strictly below the source block maximum for all sufficiently large real boundary x. There are exactly 707 such maps. If q is the least common denominator of the coefficients, its part after removing 2 and 3 is 25,175,7,5,35 for respectively 86,483,18,32,88 maps. The maps with this part 5 pay exactly the input residues 0,1,3,4 modulo 5. None of the 707 maps pays the odd denominator at an integer boundary x=2 modulo 5 and x different from 6 modulo 7. In particular raising a uniform source lower bound cannot supply the missing residue within this fixed-parse common-map model. This classification does not cover source-dependent finite windows, nonlocal peak guards, other parses, or changing boundary maps."
status: proved
tier: 0
depends_on: []
created: 2026-10-29T06:54:05Z
updated: 2026-10-29T06:54:05Z
---

# theory/g0_cycles/nonlinear_supported_generation/L9129_common_map_joint_residue_barrier

[[theory/g0_cycles/nonlinear_supported_generation/_index|..]]

[[theory/g0_cycles/nonlinear_supported_generation/L9129_common_map_joint_residue_barrier/_proof|_proof]]: Exact target enumeration, eventual affine guards and local denominator equations delimit the fixed-map model.

***

The classification separates a finite common-map obstruction from ordinary-source cycle coverage. The [[research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/carry_selection/joint_mixtures/reset_packets/carry_lattices/residue_selection/joint_returns|joint-return tests]] retain a high native input at the missing residue; it is not an ordinary countercycle.

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) and exact checks have no independent whole-statement review. This is not a proof of L526.

## How to verify

Read the proof and run from the repository root:

    uv run --no-sync python -O wiki/research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/carry_selection/joint_mixtures/reset_packets/carry_lattices/residue_selection/evidence/main.py

The [[research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/carry_selection/joint_mixtures/reset_packets/carry_lattices/residue_selection/evidence/_index|evidence scope]] states the finite reductions, exact inputs and limitations.

## Roadmap

The stated construction or finite classification has no mathematical gap at its stated scope. The [[research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/carry_selection/joint_mixtures/reset_packets/carry_lattices/residue_selection/_index|source-conditioned selection sketch]] keeps universal ordinary-source coverage open.
