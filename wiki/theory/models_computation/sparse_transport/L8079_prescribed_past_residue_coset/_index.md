---
name: theory/models_computation/sparse_transport/L8079_prescribed_past_residue_coset
title: "L8079: Prescribed past residues with exact carry and coefficient costs"
desc: "Prescribed past residues with exact carry and coefficient costs."
tags: []
sources: []
id: "L8079"
statement: "Let A=3^40, B=2^63, M=A-B, d=3^19, rho=A/B. Let one positive integer path satisfy B Y_(i+1)=A Y_i+Md epsilon_i with binary digits. For t,w>=1 and N>=1, let K be the full integral kernel of the width-w windows at positions t,...,t+N-1, with all indicated indices present. Set h=40t-1 and phi(c)=sum c_m Y_(t+m) modulo A^t. The past digits determine phi; its fiber phi(c)=3^h is either empty or a computable full lattice coset. Every vector in it has exact ternary valuation h and B^w divisibility. The proof gives a complete basis, an exact Gram--Schmidt covering bound and integer reverse-carry equations with |k_r|<=(||c||_1/M)(1-(B/A)^r). If the digit segment is p-periodic and w=p-1, every such vector obeys ||c||_1>=3^(40t-20). The coefficient and original-source-height inequalities in the proof are retained; no uniform bound on the covering cost is asserted."
status: "proved"
tier: 0
depends_on: ["L8064", "L8075"]
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T21:37:56Z
---

# L8079: Prescribed past residues with exact carry and coefficient costs

[[theory/models_computation/sparse_transport/_index|..]]

[[theory/models_computation/sparse_transport/L8079_prescribed_past_residue_coset/_proof|_proof]]: Complete author proof with its exact scope.

***

Let A=3^40, B=2^63, M=A-B, d=3^19, rho=A/B. Let one positive integer path satisfy B Y_(i+1)=A Y_i+Md epsilon_i with binary digits. For t,w>=1 and N>=1, let K be the full integral kernel of the width-w windows at positions t,...,t+N-1, with all indicated indices present. Set h=40t-1 and phi(c)=sum c_m Y_(t+m) modulo A^t. The past digits determine phi; its fiber phi(c)=3^h is either empty or a computable full lattice coset. Every vector in it has exact ternary valuation h and B^w divisibility. The proof gives a complete basis, an exact Gram--Schmidt covering bound and integer reverse-carry equations with |k_r|<=(||c||_1/M)(1-(B/A)^r). If the digit segment is p-periodic and w=p-1, every such vector obeys ||c||_1>=3^(40t-20). The coefficient and original-source-height inequalities in the proof are retained; no uniform bound on the covering cost is asserted.

**Dependency roles.** [[theory/models_computation/sparse_transport/L8064_balanced_pair_finite_height_bound/_index|L8064 supplies the native pair recurrence and unchanged-source height]]. [[theory/models_computation/sparse_transport/L8075_window_carry_residue_nonvanishing/_index|L8075 supplies forward divisibility and the source-height consumer]].
## Standing and verification

Complete author-recorded proof, tier 0. No independent review or formal
verification is asserted. The [proof](_proof.md) supplies the general
argument; the finite checks do not supply an asymptotic rate.

[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/window_quotients/_index|The exact evidence reconstructs full integer lattices, fixed sources and arithmetic controls]].

## Roadmap

No obligation remains for this stated finite construction or identity.
[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/affine_quotient_selection|The source-specific selection sketch retains the missing all-height rate and full positive exits]].
