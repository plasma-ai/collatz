---
name: theory/g0_cycles/nonlinear_supported_generation/L9127_residue_selected_binary_suppliers
desc: "Five actual residue choices give paid literal substitutions on each of two binary source languages."
tags: []
sources: []
id: L9127
statement: "Let an ordinary positive 3x+1 cycle with all odd states at least 17 admit a cyclic parse into U=22221111 and V=222211, or into W=2222111111 and V. In either case every parse boundary has the same residue modulo 5. The corresponding five-row table in the proof selects one increasing rational affine map and literal same-clock replacements for both types. The resulting closed target is an ordinary positive nontrivial cycle with strictly smaller complete odd maximum. Every target boundary lies strictly inside the source state hull and admits strictly positive dyadic full-period packet weights. Consequently no nontrivial ordinary cycle of globally least complete odd maximum has either parse. This asserts neither universal parse coverage nor frozen prime support."
status: proved
tier: 0
depends_on: []
created: 2026-10-29T06:54:05Z
updated: 2026-10-29T06:54:05Z
---

# theory/g0_cycles/nonlinear_supported_generation/L9127_residue_selected_binary_suppliers

[[theory/g0_cycles/nonlinear_supported_generation/_index|..]]

[[theory/g0_cycles/nonlinear_supported_generation/L9127_residue_selected_binary_suppliers/_proof|_proof]]: Literal tables, all-prefix guards, conductor payment and positive whole-period occupation.

***

The construction uses the source boundary residue to choose one common map before any target is accepted. Its [source-language extension](_proof.md) gives all five residue cases at fixed source clocks.

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) and exact checks have no independent whole-statement review. This is not a proof of L526.

## How to verify

Read the proof and run from the repository root:

    uv run --no-sync python -O wiki/research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/carry_selection/joint_mixtures/reset_packets/carry_lattices/residue_selection/evidence/main.py

The [[research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/carry_selection/joint_mixtures/reset_packets/carry_lattices/residue_selection/evidence/_index|evidence scope]] states the finite reductions, exact inputs and limitations.

## Roadmap

The stated construction or finite classification has no mathematical gap at its stated scope. The [[research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/carry_selection/joint_mixtures/reset_packets/carry_lattices/residue_selection/_index|source-conditioned selection sketch]] keeps universal ordinary-source coverage open.
