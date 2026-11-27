---
name: theory/models_computation/sparse_transport/L5166_bounded_height_inverse_closure
title: "L5166: complete bounded-height inverse closure"
desc: "An exact incoming bound gives a complete two-head test and a finite all-depth obstruction at one unchanged positive source."
tags: []
sources: []
id: L5166
statement: "Use Q and pi from L5150 and R(j,v)=2^j*v. For an integer B>=2 put J=floor(log2 B), V_B=floor(B*3^J/2^J), F(B)=floor((V_B+1)/2). Every R(x)<=B has R(Qx)<=F(B). The complete incoming list Qx=(h,u), R(x)<=B is obtained from m_i=2^i*3^(h-i)*u-1, 1<=i<=h, and every ell>=1 with 2^ell*m_i+1<=V_B, by taking j=v3(2^ell*m_i+1)>=1, v=(2^ell*m_i+1)/3^j and filtering R(j,v)<=B. Consequently every Q^2 predecessor of rank at most B is found by incoming enumeration at F(B) followed by incoming enumeration at B. For x0=(16,28223), the first canonical descent is at Q clock 21. Let U={Q^t x0:0<=t<21} and B0=2*max_(u in U)R(u)=14979412324540. The complete inverse closure of U inside R<=B0 has 32868 states, all with R>=1849622528=R(x0), as recomputed by the retained exhaustive evidence. Therefore any smaller-rank state whose Q orbit meets U must have an intermediate Q rank exceeding B0. The last conclusion is confined to these roots and this height envelope."
status: proved
tier: 0
depends_on: [L5150]
created: 2026-10-26T21:30:00Z
updated: 2026-10-26T21:37:56Z
---

# L5166: complete bounded-height inverse closure

[[theory/models_computation/sparse_transport/_index|..]]

[[theory/models_computation/sparse_transport/L5166_bounded_height_inverse_closure/_proof|_proof]]: The all-tail bound, two-step enumeration and exhaustive finite-closure certificate.

***

The general bound is analytic. The numerical closure is an author
computation supported by exhaustive integer enumeration, with no node
cap or ignored halving tail. It is a finite obstruction to short or
height-confined repairs of the
[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/symbolic_prefixes|unchanged-source production gap]].

## Standing and verification

The [proof](_proof.md), including its computational clause, is
author-recorded, tier 0. No independent review or formal verification
is claimed. The full default
[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/prefixes/_index|evidence entry point]]
recomputes the closure and checks the incoming algorithm against a separate
direct-state oracle. Quick mode does not check the closure clause.

## Roadmap

The finite obstruction is proved at its stated scope. Larger intermediate
heights, later roots, and unrestricted compatible partners remain open.
