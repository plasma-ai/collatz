---
name: theory/models_computation/L9614_native_rounding_splice
title: "L9614: source-generated rounding with an affordable ordinary seed and proper arc"
desc: "source-generated rounding with an affordable ordinary seed and proper arc."
tags: []
sources: []
id: L9614
statement: "For shortcut 3x+233, the source cycle through 1663 has maximum 7228 and gap vector (1,1,2,1,3,1,1,3). Cumulative midpoint rounding against its gap rotation 3, with bits (0,1,0,1,1) at positions 3 through 7, constructs gaps (1,2,1,2,2,2,1,2), numerator 16037 and divisor 1631, giving the native cycle through 1907 of maximum 6418. Among all matching nonempty proper source arcs at all odd target starts of this primitive target display there are 95 certificates; their least canonical power-endpoint prefix maximum is 4354. It is attained by U=1010110, R=110110, source R:2611->3614, seed 2825->2048, Delta=1631, J=8155, h=5 in (0,2611/64), and seed shift t=3. The source maximum cut for this same target has canonical exponent 676 and a 664-bit seed. These are native assertions: at offset 1 the selected numerator has residue 1358 modulo 1631, so no unit transfer follows."
status: proved
tier: 0
depends_on: [L9605, L9606, L9613]
created: 2026-10-29T04:57:34Z
updated: 2026-10-29T05:03:26Z
---

# L9614: source-generated rounding with an affordable ordinary seed and proper arc

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9614_native_rounding_splice/_proof|_proof]]: source-generated rounding with an affordable ordinary seed and proper arc.

***

**Standing.** Author-recorded, tier 0. No independent verification or solution of L526 is asserted.

The [argument](_proof.md) states the complete scope and qualifications.

**Dependency roles.** [[theory/models_computation/L9605_terminal_word_completion/_index|L9605 supplies the least power-endpoint completion at each cut]]; [[theory/models_computation/L9606_signed_splice_normal_form/_index|L9606 supplies the signed splice identities and full phase interval]]; [[theory/models_computation/L9613_cumulative_rounding_certificate/_index|L9613 supplies the source-defined rounding cells and exact acceptance rows]].

[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_rounding/_index|Source cumulative rounding]] places this result in the source-dependent selection argument, whose ordinary unit forcing step remains open.

## Verification

Read the argument and run the [[research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_rounding/evidence/_index|exact local evidence]] from the repository root:

    uv run --no-sync python wiki/research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_rounding/evidence/main.py

## Roadmap

The stated conditional or bounded result is closed at author standing. Its application does not discharge the full unit-source selector.
