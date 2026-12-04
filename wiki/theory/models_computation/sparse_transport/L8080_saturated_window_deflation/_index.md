---
name: theory/models_computation/sparse_transport/L8080_saturated_window_deflation
title: "L8080: Saturated window deflation and polynomial short primitive images"
desc: "Saturated window deflation and polynomial short primitive images."
tags: []
sources: []
id: "L8080"
statement: "Let A>B>=1 be coprime integers, M=A-B>1, and let epsilon be a binary sequence with all indicated digits available. Define K(N,w,t), U(c), V(c) and Phi(c) by the explicit window and affine formulas in the proof. For N>=2,w>=1,t>=0, the full integer lattice ker(Phi|K(N,w,t)) equals (BX-A)K(N-1,w+1,t), with M||h||_1<=||(BX-A)h||_1<=(A+B)||h||_1. For every w>=1 there exist s>=0 and a nonzero c in K(2w-s,w+s,t) with Phi(c) nonzero, ||c||_1<=4w^2/M^s and M^s<=4w^2. No additional digit positions are required. Nonzero Phi is not asserted to give nonzero evaluation on an actual source."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T21:37:56Z
---

# L8080: Saturated window deflation and polynomial short primitive images

[[theory/models_computation/sparse_transport/_index|..]]

[[theory/models_computation/sparse_transport/L8080_saturated_window_deflation/_proof|_proof]]: Complete author proof with its exact scope.

***

Let A>B>=1 be coprime integers, M=A-B>1, and let epsilon be a binary sequence with all indicated digits available. Define K(N,w,t), U(c), V(c) and Phi(c) by the explicit window and affine formulas in the proof. For N>=2,w>=1,t>=0, the full integer lattice ker(Phi|K(N,w,t)) equals (BX-A)K(N-1,w+1,t), with M||h||_1<=||(BX-A)h||_1<=(A+B)||h||_1. For every w>=1 there exist s>=0 and a nonzero c in K(2w-s,w+s,t) with Phi(c) nonzero, ||c||_1<=4w^2/M^s and M^s<=4w^2. No additional digit positions are required. Nonzero Phi is not asserted to give nonzero evaluation on an actual source.

**Scope.** The proof is elementary over the integers and uses no external result or unproved selector. Native-source applications retain their separate original-height hypotheses.
## Standing and verification

Complete author-recorded proof, tier 0. No independent review or formal
verification is asserted. The [proof](_proof.md) supplies the general
argument; the finite checks do not supply an asymptotic rate.

[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/window_quotients/_index|The exact evidence reconstructs full integer lattices, fixed sources and arithmetic controls]].

## Roadmap

No obligation remains for this stated finite construction or identity.
[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/affine_quotient_selection|The source-specific selection sketch retains the missing all-height rate and full positive exits]].
