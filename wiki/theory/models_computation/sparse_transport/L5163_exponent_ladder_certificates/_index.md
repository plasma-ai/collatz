---
name: theory/models_computation/sparse_transport/L5163_exponent_ladder_certificates
title: "L5163: exact exponent-ladder certificates and their boundary"
desc: "Same-unit smaller states have literal class certificates when both affine itineraries coincide; unrestricted ladder production is convergence-equivalent."
tags: []
sources: []
id: L5163
statement: "Use Q,H and the core D of L5150. For integers j>k>=1, v>0 with gcd(v,6)=1 and Z=3^j*v, let X0=oddpart(Z-1), Y0=oddpart(Z/3^k-1), e0=v2(Z-1), ek=v2(Z/3^k-1). On an odd binary class Z=c mod 2^m fixing e0,ek<m, let F_i(Z),G_l(Z) be their literal affine shortcut iterates for i<=m-e0,l<=m-ek. If F_i=G_l as affine functions, every positive unit in that class gives a Q-merger of (j,v) and (j-k,v). Equality forces q_x=q_y-k and e0+i=ek+l. No such class certificate contains the 2-adic point Z=-1. Convergence of every positive integer is equivalent to every core (j,v) merging under Q with some (j-k,v), 1<=k<j; this equivalence does not restrict the merger to a slope-matched class certificate."
status: proved
tier: 0
depends_on: [L5150]
created: 2026-10-26T19:30:00Z
updated: 2026-10-26T19:37:36Z
---

# L5163: exact exponent-ladder certificates and their boundary

[[theory/models_computation/sparse_transport/_index|..]]

[[theory/models_computation/sparse_transport/L5163_exponent_ladder_certificates/_proof|_proof]]: Same-unit smaller states have literal class certificates when both affine itineraries coincide; unrestricted ladder production is convergence-equivalent.

***

A smaller same-unit partner reduces H+1 by exactly 2^-k. Its
literal merger may therefore enter a record-controlled transport when
the full correction norm and the current stored record pass the guard.
Merger existence alone does not supply that cost test.

[[theory/models_computation/sparse_transport/L5150_positive_core_reduction/_index|L5150]]
supplies the quotient fibers and the B-state merger consumed in the
convergence equivalence. The class certificate is a sufficient producer;
it must not be confused with the unrestricted equivalent condition.
Uniform twins need not be ladders: the mixed-unit OOE family already
sends 27 to 31, with states (2,7) and (5,1).

## Standing and verification

The [proof](_proof.md) is author-recorded, tier 0. No independent review
or formal verification is claimed. The [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/inverse/_index|exact finite checks]]
state their inputs, command and limitations; they do not replace the proof.

## Roadmap

The stated result is proved. The [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/inverse_constructor|production sketch]]
still lacks a universal smaller-record producer and a positive residual
occupation estimate.
