---
name: theory/models_computation/L9627_integral_source_quotient
title: "L9627: the integral source quotient retains every odd phase"
desc: "the integral source quotient retains every odd phase."
tags: []
sources: []
id: L9627
statement: "Let w have k>0 one positions s_j, Q=2^p, odd multiplier m>0 and odd nonzero offset d, with Q!=m^k. Put X=d*F_w(m)/(Q-m^k). The polynomial G_w defined by d*F_w(Y)+X*(Y^k-Q)=(Y-m)*G_w(Y) has coefficient [Y^(k-1-j)]G_w=2^s_j*x_sj for the word phases and is integral if and only if X is an ordinary integer. If this is a native source and gcd(G_w(m),N)=1, N=abs(Q-m^k)/gcd(abs(Q-m^k),abs(d)), then for any same-signature word g, the polynomial-denominator certificate of L9624 exists exactly when the target has literal native integral closure."
status: proved
tier: 0
depends_on: [L9624]
created: 2026-10-29T11:15:00Z
updated: 2026-10-29T11:17:50Z
---

# L9627: the integral source quotient retains every odd phase

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9627_integral_source_quotient/_proof|_proof]]: the integral source quotient retains every odd phase.

***

**Standing.** Author-recorded, tier 0. This is neither an independent
verification nor a solution of the ordinary unit-cycle problem.

The [argument](_proof.md) establishes the stated scope.

**Dependency role.** [[theory/models_computation/L9624_full_ring_cycle_transfer/_index|L9624]] supplies the forward certificate implication.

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
