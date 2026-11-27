---
name: theory/models_computation/sparse_transport/L5160_finite_odd_inverse_constructor
title: "L5160: complete inverse construction at a finite odd budget"
desc: "A first-crossing bound controls every even tail; coupled progressions retain exact ternary guards and size inequalities."
tags: []
sources: []
id: L5160
statement: "For the 3x+1 shortcut map, let M>=H>1 be positive integers and K>=0 an integer. If any positive p<H reaches M in at most K odd letters, there is a first-crossing inverse word with q<=K odd and d even letters satisfying 2^d<H/(M*gamma_H^K), gamma_H=(2H-1)/(3H). Enumerating these finitely many words decides existence without a height cutoff. More generally, fix positive integers j,h and a literal a=j+h letter word from H0=2^j*v0-1 to M0, with b odd letters, h>=1, 0<v0<2^h and gcd(v0,6)=1. For nonnegative integers D,E and v=v0+2^h*3^D*z, z>=0, 3 not dividing v, put H(z)=H0+2^a*3^D*z and M(z)=M0+3^(b+D)*z. Existence of a positive ancestor below H(z) with q<=b+E is describable by finitely many exact congruence guards and integer intervals. Apart from the immediate M(z)<H(z) case, every first crossing has 2^d<Rmax/gamma_H0^(b+E), where Rmax=max(H0/M0,2^a/3^b). Each inverse odd step after q=b+D refines the parameter guard by exactly one ternary digit."
status: proved
tier: 0
depends_on: []
created: 2026-10-26T19:30:00Z
updated: 2026-10-26T19:37:36Z
---

# L5160: complete inverse construction at a finite odd budget

[[theory/models_computation/sparse_transport/_index|..]]

[[theory/models_computation/sparse_transport/L5160_finite_odd_inverse_constructor/_proof|_proof]]: A first-crossing bound controls every even tail; coupled progressions retain exact ternary guards and size inequalities.

***

The finite description concerns a fixed odd budget and a fixed
actual forward clock. It supplies no universal budget or choice of clock.
The terminal parity can vary with z: the lifted root is an actual
shortcut endpoint, not necessarily a complete-burst endpoint.

The positive-source input is retained on each guard. A failed guard or an
uncovered residue does not remove its atom from the transport problem.
The implementation reports caps and unresolved finite exceptions; only
an exhausted search with no such exceptions gives a complete negative.

## Standing and verification

The [proof](_proof.md) is author-recorded, tier 0. No independent review
or formal verification is claimed. The [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/inverse/_index|exact finite checks]]
state their inputs, command and limitations; they do not replace the proof.

## Roadmap

The stated result is proved. The [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/inverse_constructor|production sketch]]
still lacks a universal smaller-record producer and a positive residual
occupation estimate.
