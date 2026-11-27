---
name: theory/models_computation/sparse_transport/L5161_first_fixed_shadow_cut
title: "L5161: the unique clock of a first fixed-shadow cut"
desc: "Every first complementary value c=1 occurs at one exact inverse clock, giving at most h+1 literal candidates."
tags: []
sources: []
id: L5161
statement: "Let H=2^j*v-1 with integers j>=1, v>0 and gcd(v,6)=1. After its initial j odd shortcut letters and h>=1 further actual letters, let M=(3^b/2^h)*v-c0, where b is the total odd count. On any literal inverse path from M, after q odd and d even letters write n=2^(q+d-h)*3^(b-q)*v-c. Every first visit to c=1 occurs at q+d=h and q<=min(b,h). Its value is n_q=3^(b-q)*v-1. All such visits are found by replaying h actual forward letters from each positive n_q and requiring endpoint M and odd count q. If k=b-q>=1, appending k inverse odd letters reaches the same-unit source state (k,v); it is smaller than (j,v) exactly when k<j. An inverse even letter leaves c=1 permanently, and no c=1 visit is possible once q>b."
status: proved
tier: 0
depends_on: [L5150]
created: 2026-10-26T19:30:00Z
updated: 2026-10-26T19:37:36Z
---

# L5161: the unique clock of a first fixed-shadow cut

[[theory/models_computation/sparse_transport/_index|..]]

[[theory/models_computation/sparse_transport/L5161_first_fixed_shadow_cut/_proof|_proof]]: Every first complementary value c=1 occurs at one exact inverse clock, giving at most h+1 literal candidates.

***

The quotient and its canonical representative H come from
[[theory/models_computation/sparse_transport/L5150_positive_core_reduction/_index|L5150's finite fibers]].
At k=0 the cut is the ordinary integer v-1, if positive; there is no
quotient state with first coordinate zero. Paths that never visit c=1
and fractional exits after a cut remain outside this factorization.

## Standing and verification

The [proof](_proof.md) is author-recorded, tier 0. No independent review
or formal verification is claimed. The [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/inverse/_index|exact finite checks]]
state their inputs, command and limitations; they do not replace the proof.

## Roadmap

The stated result is proved. The [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/inverse_constructor|production sketch]]
still lacks a universal smaller-record producer and a positive residual
occupation estimate.
