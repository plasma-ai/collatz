---
name: theory/models_computation/L9623_formal_cycle_certificate
title: "L9623: formal affine cycle certificates are powers of formal descendants"
desc: "formal affine cycle certificates are powers of formal descendants."
tags: []
sources: []
id: L9623
statement: "Let w have positive coprime signature (p,k), and let T have positive signature (P,K), with k,K>0. Over A=Z[X^+-1,Y^+-1], an identity S_T/(X^P-Y^K)=f0+f1*S_w/(X^p-Y^k), f0,f1 in A, exists if and only if (P,K)=r(p,k) for an integer r>=1, T=u^r, and s_w divides s_u in Z[t^+-1] under X=t^k,Y=t^p. The same classification holds for polynomial expressions in S_w/(X^p-Y^k) with coefficients in A. It does not classify conditional inverses or numerical source-dependent constructions."
status: proved
tier: 0
depends_on: [L9622]
created: 2026-10-29T11:15:00Z
updated: 2026-10-29T11:17:50Z
---

# L9623: formal affine cycle certificates are powers of formal descendants

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9623_formal_cycle_certificate/_proof|_proof]]: formal affine cycle certificates are powers of formal descendants.

***

**Standing.** Author-recorded, tier 0. This is neither an independent
verification nor a solution of the ordinary unit-cycle problem.

The [argument](_proof.md) establishes the stated scope.

**Dependency role.** [[theory/models_computation/L9622_torsion_exponent_coordinates/_index|L9622]] supplies the coprime Laurent quotient isomorphism.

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
