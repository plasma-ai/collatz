---
name: theory/models_computation/sparse_transport/L5159_all_clock_ternary_reserve
title: "L5159: an all-clock ternary reserve"
desc: "An original ternary congruence excludes every smaller positive ancestor through its odd-letter reserve, including interior burst roots."
tags: []
sources: []
id: L5159
statement: "Let T(n)=(3n+1)/2 for odd n and n/2 for even n. Let i,D be nonnegative integers and let t>2 be an integer divisible by 2^i with t congruent to 2 modulo 3^D. Set H=t-1 and n_i=(3/2)^i*t-1. If a positive integer p reaches n_i by a literal T-word containing at most i+D odd letters, then p>=H, with no bound on its even letters or total length. For a core state (j,v), t=2^j*v and D=v3(t-2), every smaller positive ancestor of (3^j*v-1)/2 needs more than j+D odd letters."
status: proved
tier: 0
depends_on: []
created: 2026-10-26T19:30:00Z
updated: 2026-10-26T19:37:36Z
---

# L5159: an all-clock ternary reserve

[[theory/models_computation/sparse_transport/_index|..]]

[[theory/models_computation/sparse_transport/L5159_all_clock_ternary_reserve/_proof|_proof]]: An original ternary congruence excludes every smaller positive ancestor through its odd-letter reserve, including interior burst roots.

***

A core state means j>=2, v>0, gcd(v,6)=1 and 3^j v=3 mod 4.
A literal word follows the parity of each actual positive integer. The
bound is on its odd letters, not its total clock. The first conclusion
also applies to an interior root with i<j.

At the next odd letter the comparison point can acquire a denominator
three. No exclusion beyond the stated reserve is asserted. This is a
barrier for a specified inverse supplier, not for all symbolic transport.

## Standing and verification

The [proof](_proof.md) is author-recorded, tier 0. No independent review
or formal verification is claimed. The [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/inverse/_index|exact finite checks]]
state their inputs, command and limitations; they do not replace the proof.

## Roadmap

The stated result is proved. The [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/inverse_constructor|production sketch]]
still lacks a universal smaller-record producer and a positive residual
occupation estimate.
