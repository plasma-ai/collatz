---
name: theory/models_computation/L9622_torsion_exponent_coordinates
title: "L9622: integral exponent coordinates retain the torsion component"
desc: "integral exponent coordinates retain the torsion component."
tags: []
sources: []
id: L9622
statement: "For positive p,k, put g=gcd(p,k), p=g*p0, k=g*k0 and choose a*k0+b*p0=1. The Laurent algebra Z[X^+-1,Y^+-1]/(X^p-Y^k) is Z[t^+-1,z^+-1]/(z^g-1), with t=X^a*Y^b, z=X^p0*Y^(-k0), X=t^k0*z^b and Y=t^p0*z^(-a). For N dividing 2^p-m^k and gcd(N,2m)=1 the actual evaluation is t=2^a*m^b, z=2^p0*m^(-k0). When g=1, every word numerator is divisible by R_k(t)=1+...+t^(k-1), and R_k at that evaluation is a unit modulo N."
status: proved
tier: 0
depends_on: []
created: 2026-10-29T11:15:00Z
updated: 2026-10-29T11:17:50Z
---

# L9622: integral exponent coordinates retain the torsion component

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9622_torsion_exponent_coordinates/_proof|_proof]]: integral exponent coordinates retain the torsion component.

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
