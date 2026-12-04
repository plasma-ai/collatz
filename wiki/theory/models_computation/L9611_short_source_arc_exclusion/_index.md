---
name: theory/models_computation/L9611_short_source_arc_exclusion
title: "L9611: conditional exclusion of individual short source-divisor payments"
desc: "conditional exclusion of individual short source-divisor payments."
tags: []
sources: []
id: L9611
statement: "Let one hypothetical nonterminal ordinary positive shortcut 3x+1 cycle have word length p, odd count k, Q=2^p, A=3^k and D=Q-A. Assume the explicit effective separation inequality D>A/(540 k^14). If V is a nonempty proper source arc of length h, starting at its actual label x_V, contains an odd step and satisfies 2^h<x_V, then its unit affine numerator satisfies 0<S_V<D; in particular D does not divide S_V. The finite part for 18<=k<=4095 needs no effective separation premise. The statement concerns individual full-D payments, not weighted sums of arcs or proper divisors of D."
status: proved
tier: 0
depends_on: [L9583]
created: 2026-10-29T04:57:34Z
updated: 2026-10-29T05:03:26Z
---

# L9611: conditional exclusion of individual short source-divisor payments

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9611_short_source_arc_exclusion/_proof|_proof]]: conditional exclusion of individual short source-divisor payments.

***

**Standing.** Author-recorded, tier 0. No independent verification or solution of L526 is asserted.

The [argument](_proof.md) states the complete scope and qualifications.

**Dependency roles.** [[theory/models_computation/L9583_positive_unit_word_size_bounds/_index|L9583 supplies the elementary rotated numerator bound and the qualified provenance of the explicitly assumed effective separation estimate]].

[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_rounding/_index|Source cumulative rounding]] places this result in the source-dependent selection argument, whose ordinary unit forcing step remains open.

## Verification

Read the argument and run the [[research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_rounding/evidence/_index|exact local evidence]] from the repository root:

    uv run --no-sync python wiki/research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_rounding/evidence/main.py

## Roadmap

The stated conditional or bounded result is closed at author standing. Its application does not discharge the full unit-source selector.
