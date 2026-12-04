---
name: theory/models_computation/L12779_unit_cycle_modulus_above_height
title: "L12779: The unit cycle divisor exceeds its complete height"
desc: "The unit cycle divisor exceeds its complete height."
tags: []
sources: []
id: L12779
statement: "Assume the qualified effective power-separation inequality D>A/(540 k^14) of L9583 for all integers p,k>=1 with Q=2^p>A=3^k. Every nonterminal positive ordinary integer shortcut 3x+1 cycle represented by a word of length p and odd count k has complete maximum M<D=Q-A. Consequently, no closed positive integer output with all phases below M can be obtained from one or more complete source windings solely by inserting blocks whose endpoints are congruent modulo D."
status: proved
tier: 0
depends_on: ["L9583"]
created: 2026-10-29T19:30:00Z
updated: 2026-10-29T19:43:23Z
---

# L12779: The unit cycle divisor exceeds its complete height

[[theory/models_computation/_index|..]]

[[theory/models_computation/L12779_unit_cycle_modulus_above_height/_proof|_proof]]: An exact finite reduction and integer interval injectivity exclude individually neutral insertions.

***

**Standing.** Author-recorded proof, tier 0. No independent examination or
kernel proof is claimed. The finite checks support the stated proof pivots;
they are not a substitute for the general argument.

Assume the qualified effective power-separation inequality D>A/(540 k^14) of L9583 for all integers p,k>=1 with Q=2^p>A=3^k. Every nonterminal positive ordinary integer shortcut 3x+1 cycle represented by a word of length p and odd count k has complete maximum M<D=Q-A. Consequently, no closed positive integer output with all phases below M can be obtained from one or more complete source windings solely by inserting blocks whose endpoints are congruent modulo D.

The [proof](_proof.md) gives the hypotheses and their use. The
[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_quotients/selection/joint_corrections/_index|joint-correction argument]] explains which selector repair
this result constrains and which existence obligation remains open.

**Dependency roles.** [[theory/models_computation/L9583_positive_unit_word_size_bounds/_index|L9583]]
supplies only D>A/(540 k^14), through its stated L328/Rhin published-source
qualification. That qualification is retained; the computation does not
rederive or independently certify the external effective measure.

## Verification

Read the proof and the [[research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_quotients/selection/joint_corrections/evidence/_index|exact evidence coverage]].
From the repository root, run:

    uv run --no-sync python wiki/research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_quotients/selection/joint_corrections/evidence/main.py --section modulus

## Roadmap

The stated argument is complete at author-recorded standing. The universal
unit source selector remains open in the linked research; this result does
not prove or refute L526.
