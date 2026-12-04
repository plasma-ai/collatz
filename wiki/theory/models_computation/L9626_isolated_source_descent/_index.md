---
name: theory/models_computation/L9626_isolated_source_descent
title: "L9626: an isolated carrier admits a polynomial-denominator native descent"
desc: "an isolated carrier admits a polynomial-denominator native descent."
tags: []
sources: []
id: L9626
statement: "At offset d=233 the native word w=0011001101111 has maximum 10540 and admits the native target g=0101011011011 of maximum 6418. In Z[Y]/(Y^8-8192), (Y^7-128Y^3+256Y^2+2048)*F_g=2048*F_w, and the multiplier evaluates to 3083, coprime to the full divisor 1631. The source is isolated among (13,8) necklaces by its irreducible noncyclotomic exponent factor t^6-t^2+1; no distinct same-signature necklace is an S-unit associate. The particular target also fails the shared-factor unit-cofactor and scalar-localization tests."
status: proved
tier: 0
depends_on: [L9624, L9605, L9606]
created: 2026-10-29T11:15:00Z
updated: 2026-10-29T11:17:50Z
---

# L9626: an isolated carrier admits a polynomial-denominator native descent

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9626_isolated_source_descent/_proof|_proof]]: an isolated carrier admits a polynomial-denominator native descent.

***

**Standing.** Author-recorded, tier 0. This is neither an independent
verification nor a solution of the ordinary unit-cycle problem.

The [argument](_proof.md) establishes the stated scope.

**Dependency roles.** [[theory/models_computation/L9624_full_ring_cycle_transfer/_index|L9624]] supplies divisibility transfer; [[theory/models_computation/L9605_terminal_word_completion/_index|L9605]] and [[theory/models_computation/L9606_signed_splice_normal_form/_index|L9606]] supply canonical completion and the signed proper-arc decoder.

[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_quotients/_index|Whole-source quotient selection]] places this result in
the conditional descent argument and states its remaining existence gap.

## Verification

The argument and the [[research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_quotients/evidence/_index|local exact evidence]] are
the current author record. Run from the repository root:

    uv run --no-sync python wiki/research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_quotients/evidence/main.py

The executable checks reconstruct the declared finite witnesses and controls.
They do not replace the general argument or supply a universal selector.

## Roadmap

The stated result is closed at author standing.
The implication from a complete hypothetical nonterminal unit source to a
smaller nonterminal ordinary cycle remains open.
