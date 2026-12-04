---
name: theory/models_computation/L9630_unit_projection_height
title: "L9630: a smaller projected ordinary seed can exceed the source height"
desc: "a smaller projected ordinary seed can exceed the source height."
tags: []
sources: []
id: L9630
statement: "For every odd ordinary positive unit 3x+1 start x>=3 whose forward orbit reaches 1 and has complete maximum M before that first visit, the orbit of the largest odd integer at most (x-1)/2 remains at most M."
status: refuted
tier: 0
depends_on: []
created: 2026-10-29T11:15:00Z
updated: 2026-10-29T11:17:50Z
---

# L9630: a smaller projected ordinary seed can exceed the source height

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9630_unit_projection_height/_refutation|_refutation]]: a smaller projected ordinary seed can exceed the source height.

***

**Standing.** Author-recorded, tier 0. This is neither an independent
verification nor a solution of the ordinary unit-cycle problem.

The [argument](_refutation.md) establishes the stated scope.



[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_quotients/_index|Whole-source quotient selection]] places this result in
the conditional descent argument and states its remaining existence gap.

## Verification

The argument and the [[research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_quotients/evidence/_index|local exact evidence]] are
the current author record. Run from the repository root:

    uv run --no-sync python wiki/research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_quotients/evidence/main.py

The executable checks reconstruct the declared finite witnesses and controls.
They do not replace the general argument or supply a universal selector.

## Roadmap

The stated counterexample is closed at author standing.
The implication from a complete hypothetical nonterminal unit source to a
smaller nonterminal ordinary cycle remains open.
