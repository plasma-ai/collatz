---
name: theory/models_computation/L9631_twisted_cycle_transfer
title: "L9631: an S-unit Galois twist need not preserve native integrality"
desc: "an S-unit Galois twist need not preserve native integrality."
tags: []
sources: []
id: L9631
statement: "For coprime signature (p,k) with even k, let beta^k=2^p. Whenever F_g(beta)=epsilon*F_w(-beta) for a unit epsilon of Z[beta][1/6], a positive ordinary native source word w for 3x+d forces a positive ordinary integral target word g at the same offset d."
status: refuted
tier: 0
depends_on: []
created: 2026-10-29T11:15:00Z
updated: 2026-10-29T11:17:50Z
---

# L9631: an S-unit Galois twist need not preserve native integrality

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9631_twisted_cycle_transfer/_refutation|_refutation]]: an S-unit Galois twist need not preserve native integrality.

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
