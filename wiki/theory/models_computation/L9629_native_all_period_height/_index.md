---
name: theory/models_computation/L9629_native_all_period_height
title: "L9629: native high-density source data do not force descent at any period"
desc: "native high-density source data do not force descent at any period."
tags: []
sources: []
id: L9629
statement: "Every primitive positive ordinary shortcut 3x+d cycle, with positive odd d coprime to 3, least signature (p,k), full divisor D=2^p-3^k>0, primitive conductor d=D/gcd(D,S), minimum greater than d, p<2k and complete maximum M<2^p, admits at the same offset a positive ordinary cycle of complete maximum below M whose least signature (p_prime,k_prime) satisfies p_prime<2*k_prime. All output periods and repetitions are allowed."
status: refuted
tier: 0
depends_on: []
created: 2026-10-29T11:15:00Z
updated: 2026-10-29T11:17:50Z
---

# L9629: native high-density source data do not force descent at any period

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9629_native_all_period_height/_refutation|_refutation]]: native high-density source data do not force descent at any period.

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
