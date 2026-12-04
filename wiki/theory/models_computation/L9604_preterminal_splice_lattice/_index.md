---
name: theory/models_computation/L9604_preterminal_splice_lattice
title: "L9604: the preterminal splice lattice"
desc: "The complete edited divisor, a signed endpoint lattice and all phase inequalities give a conditional cycle descent with finite word bounds."
tags: []
sources: []
id: L9604
statement: "For an odd positive offset d, let an ordinary positive shortcut 3x+d source cycle of maximum M be displayed as PR, with P,R nonempty and R mapping m to n with data (a,s,q)=(3^k,S_R,2^r). Let an odd-start nonempty word U have data (A,S,Q). Put Delta=qQ-aA>0 and J=Qm-An-dS. The fixed point of UR is Z=n-ah, its R entry is m-qh, where h=J/Delta. It is integral exactly when Delta divides J, and then every literal phase is integral. Writing each phase as C_j-B_j h, B_j>0, its complete maximum is below M and all phases are positive exactly when max_j((C_j-M)/B_j)<h<min_j(C_j/B_j). For any actual integral prefix U:y->c, define E=q(n-y)-a(m-c). Then Z=y+QE/Delta and integrality is equivalently Delta divides E. If y>1 and E/Delta is a positive integer, a strictly capped output satisfies h nonzero, a|h|<=M-1, q|h|<=M-1, Q(E/Delta)<=M-1-y and A(E/Delta)<=M-1-c. Hence |R|<=floor(log2(M-1)) and |U|<=floor(log2(M-4)). At d=1 this accepted cycle is nonterminal. No universal existence of such U,R is asserted."
status: proved
tier: 0
depends_on: []
created: 2026-10-28T20:20:00Z
updated: 2026-10-28T20:22:08Z
---

# L9604: the preterminal splice lattice

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9604_preterminal_splice_lattice/_proof|_proof]]: Full numerator algebra gives the signed lattice; ordinary integer spacing and affine phase comparisons give the finite caps.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is conditional
on the displayed arithmetic and height tests. It gives no source-forcing
theorem and no proof of the unit cycle conjecture.

The [[research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/_index|source-selection sketch]]
uses this exact criterion, with successful offset-5 and offset-13
certificates. Its terminal seeds can be constructed by
[[theory/models_computation/L9605_terminal_word_completion/_index|L9605]].
The [[research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/evidence/_index|evidence]]
checks complete native phases, both signed intervals and the stated controls.

## Roadmap

The conditional construction and bounds are proved. Selecting an accepted
pair of words from every hypothetical nonterminal unit source is open.
