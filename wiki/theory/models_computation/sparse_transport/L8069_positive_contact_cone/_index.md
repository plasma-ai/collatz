---
name: theory/models_computation/sparse_transport/L8069_positive_contact_cone
title: "L8069: Positive contact forms exist at arbitrarily large orders"
desc: "Positive contact forms exist at arbitrarily large orders."
tags: []
sources: []
id: "L8069"
statement: "For any nonzero bounded nonnegative rational coefficient series E(X), and any real q in (0,1), there are arbitrarily large integers r>=1 and integer polynomials P,Q of degree at most 2r such that QE-P has formal order at least 3r+1 and P(q),Q(q)>0. No coefficient bound is asserted. Specializing to integer coefficients, A=3^40, B=2^63, q=B/A, and a negative rational 2-adic value E(q)=s/t with t positive odd, every such degree-d, order-J form gives the nonzero integer I=A^d(sQ(q)-tP(q))<0 with 2^(63J)<=|I|<=max(|s|,t)A^d(||P||_1+||Q||_1)."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T17:43:34Z
---

# L8069: Positive contact forms exist at arbitrarily large orders

[[theory/models_computation/sparse_transport/_index|..]]

[[theory/models_computation/sparse_transport/L8069_positive_contact_cone/_proof|_proof]]: Positive contact forms exist at arbitrarily large orders.

***

For any nonzero bounded nonnegative rational coefficient series E(X), and any real q in (0,1), there are arbitrarily large integers r>=1 and integer polynomials P,Q of degree at most 2r such that QE-P has formal order at least 3r+1 and P(q),Q(q)>0. No coefficient bound is asserted. Specializing to integer coefficients, A=3^40, B=2^63, q=B/A, and a negative rational 2-adic value E(q)=s/t with t positive odd, every such degree-d, order-J form gives the nonzero integer I=A^d(sQ(q)-tP(q))<0 with 2^(63J)<=|I|<=max(|s|,t)A^d(||P||_1+||Q||_1).

## Conventions and scope

Nonzero means at least one positive coefficient. Formal order is the first possibly nonzero power of X. The qualitative result allows rational coefficients; integrality and 2-adic convergence in the second conclusion require the integer coefficient specialization explicitly stated.

## Standing and verification

The proof is complete at author-recorded tier 0. No independent review or formal verification is asserted. The [proof](_proof.md) states the full scope. [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/selection/_index|The exact evidence reconstructs the sources, polynomial forms and control witnesses]].

## Roadmap

[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/arithmetic_selection|The selection sketch keeps the quantitative source estimate and full positive exit occupation open]]. No further step is required for this stated lemma.
