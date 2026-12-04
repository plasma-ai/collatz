---
name: theory/models_computation/L9624_full_ring_cycle_transfer
title: "L9624: full-ring polynomial denominators transmit native cycle divisibility"
desc: "full-ring polynomial denominators transmit native cycle divisibility."
tags: []
sources: []
id: L9624
statement: "Fix two words w,g of signature (p,k), k>0, odd m>0 and odd nonzero d, D_m=2^p-m^k nonzero, N=abs(D_m)/gcd(abs(D_m),abs(d)). A certificate B*F_g=C*F_w in Z[Y]/(Y^k-2^p), with gcd(B(m),N)=1, transmits D_m|d*F_w(m) to D_m|d*F_g(m). All such certificates form an integer kernel, and one with unit evaluation exists exactly when gcd(N,B_1(m),...,B_s(m))=1 for an integral kernel basis. If the source resultant is nonzero and every prime q|N is prime to 2k, existence is also equivalent to v_q(F_g(alpha_q))>=v_q(F_w(alpha_q)), where alpha_q is the unique q-adic root of Y^k=2^p congruent to m modulo q."
status: proved
tier: 0
depends_on: []
created: 2026-10-29T11:15:00Z
updated: 2026-10-29T11:17:50Z
---

# L9624: full-ring polynomial denominators transmit native cycle divisibility

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9624_full_ring_cycle_transfer/_proof|_proof]]: full-ring polynomial denominators transmit native cycle divisibility.

***

**Standing.** Author-recorded, tier 0. This is neither an independent
verification nor a solution of the ordinary unit-cycle problem.

The [argument](_proof.md) establishes the stated scope.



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
