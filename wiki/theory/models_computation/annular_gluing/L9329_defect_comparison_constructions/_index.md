---
name: theory/models_computation/annular_gluing/L9329_defect_comparison_constructions
title: "Integral comparisons for bounded defect bands"
desc: "Saturated defect-family bases and positive middle-band rows give parameterized native source prices."
tags: []
sources: []
id: "L9329"
statement: "For even p>=8, N=6p-2 and d=9p/2-2, start with any binary p-period and flip a subset of [3p,4p-1] containing 4p-1. The degree-d integer comparison kernel has a saturated basis of 3p rows of denominator l1 norm at most 2^(N-d); with one flip the bound is 3p-1. If the only flips are instead p and 4p-1, it has a saturated basis of 3p rows of norm at most 4(p+2)^2. More generally, for any p>=3, a binary word of length N=6p-2 repeating a p-period outside [p,4p-1] has the comparison B=1-X^(5p), A=V sum_(j=0)^4 X^(jp)+E, where V is the period and E the change polynomial. This pair has degree 5p, B(Q/P)>0 and A(Q/P)>=0 for every P>Q. For coprime integers P>Q>=2, every positive integral native source obeys y+1>Q^(6p-2)/[P(P^(5p)+Q^(5p))]>(Q^6/P^5)^p/(2P Q^2)."
status: "proved"
tier: 0
depends_on: ["L9322", "L9326"]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T18:49:55Z
---

# Integral comparisons for bounded defect bands

[[theory/models_computation/annular_gluing/_index|..]]

[[theory/models_computation/annular_gluing/L9329_defect_comparison_constructions/_proof|_proof]]: Exact argument, dependency roles, controls and limits of the stated result.

***

For even p>=8, N=6p-2 and d=9p/2-2, start with any binary p-period and flip a subset of [3p,4p-1] containing 4p-1. The degree-d integer comparison kernel has a saturated basis of 3p rows of denominator l1 norm at most 2^(N-d); with one flip the bound is 3p-1. If the only flips are instead p and 4p-1, it has a saturated basis of 3p rows of norm at most 4(p+2)^2. More generally, for any p>=3, a binary word of length N=6p-2 repeating a p-period outside [p,4p-1] has the comparison B=1-X^(5p), A=V sum_(j=0)^4 X^(jp)+E, where V is the period and E the change polynomial. This pair has degree 5p, B(Q/P)>0 and A(Q/P)>=0 for every P>Q. For coprime integers P>Q>=2, every positive integral native source obeys y+1>Q^(6p-2)/[P(P^(5p)+Q^(5p))]>(Q^6/P^5)^p/(2P Q^2).

## Scope and verification

The [proof](_proof.md) is author-recorded, tier 0.
No independent review or Lean warrant is claimed. The
[[research/models_computation/annular_gluing/coupled_payment/original_bank/balanced_comparisons/evidence/_index|exact witness checks]] preserve their finite scope;
they do not establish a uniform comparison-cost bound or Collatz termination.

## Roadmap

The stated proposition is closed at author-recorded scope.
[[research/models_computation/annular_gluing/coupled_payment/original_bank/balanced_comparisons/_index|The cofinal comparison supplier and whole-bank sketch]]
remain open at the gaps stated there.
