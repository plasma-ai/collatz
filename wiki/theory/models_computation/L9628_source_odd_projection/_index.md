---
name: theory/models_computation/L9628_source_odd_projection
title: "L9628: source odd projection gives finite native descent certificates"
desc: "source odd projection gives finite native descent certificates."
tags: []
sources: []
id: L9628
statement: "Given a complete positive ordinary native 3x+d cycle of maximum M, with positive odd d coprime to 3, project each actual odd phase x to the largest positive odd integer at most (x-1)/2, when it exists. Following each seed only while 0<y<M terminates by exit or repetition within M-1 distinct states. Retain the first repeated cycle in source phase order with least period p_prime and odd count k_prime satisfying p_prime<2*k_prime. This finite procedure returns the specified capped native cycles for (d,w)=(235,11100),(233,0011001101111),(233,0000101111111), with source/target maxima 3572/2060,10540/9784,23824/16624. Every accepted cycle has full ordinary native closure and admits the actual source arc 0 with complete signed height and canonical seed cost certificates. Universal success at offset 1 is not asserted."
status: proved
tier: 0
depends_on: [L9605, L9606, L9627]
created: 2026-10-29T11:15:00Z
updated: 2026-10-29T11:17:50Z
---

# L9628: source odd projection gives finite native descent certificates

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9628_source_odd_projection/_proof|_proof]]: source odd projection gives finite native descent certificates.

***

**Standing.** Author-recorded, tier 0. This is neither an independent
verification nor a solution of the ordinary unit-cycle problem.

The [argument](_proof.md) establishes the stated scope.

**Dependency roles.** [[theory/models_computation/L9605_terminal_word_completion/_index|L9605]] and [[theory/models_computation/L9606_signed_splice_normal_form/_index|L9606]] supply completion and the proper-arc decoder; [[theory/models_computation/L9627_integral_source_quotient/_index|L9627]] gives the final polynomial certificate.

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
