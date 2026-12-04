---
name: theory/models_computation/L9625_component_cycle_transfer
title: "L9625: the positive real component does not suffice for cycle transfer"
desc: "the positive real component does not suffice for cycle transfer."
tags: []
sources: []
id: L9625
statement: "For every positive signature (p,k), positive real beta with beta^k=2^p, and words w,g of that signature, if F_g(beta)/F_w(beta) is a unit of Z[beta][1/6], then a positive ordinary unit 3x+1 cycle with word w forces an ordinary integral cycle with word g."
status: refuted
tier: 0
depends_on: []
created: 2026-10-29T11:15:00Z
updated: 2026-10-29T11:17:50Z
---

# L9625: the positive real component does not suffice for cycle transfer

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9625_component_cycle_transfer/_refutation|_refutation]]: the positive real component does not suffice for cycle transfer.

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
