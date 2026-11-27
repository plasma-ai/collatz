---
name: theory/g0_cycles/L1055_proper_prefix_conductor_gcd
desc: "Independent proper-prefix conductors have a uniform subexponential gcd bound."
tags: []
sources: []
id: L1055
statement: "For every eta>0 there exists C_eta>=1 such that, for positive integers A,K,a,k with Delta=2^A-3^K>0, 1<=a<A, 1<=k<K, and Ak-aK nonzero, gcd(2^A-3^K,2^a-3^k)<=C_eta 2^(eta A). In particular the bound holds for every proper prefix when gcd(A,K)=1. The proof imports Levin 2019 Theorem 1.1 for the fixed pair X-1,Y-1 and handles every exceptional translate; it supplies no effective value of C_eta."
status: proved
tier: 0
depends_on: []
created: 2026-10-24T10:53:50Z
updated: 2026-10-24T10:53:50Z
---

# theory/g0_cycles/L1055_proper_prefix_conductor_gcd

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L1055_proper_prefix_conductor_gcd/_proof|_proof]]: Argument and exact scope for L1055.

[[theory/g0_cycles/L1055_proper_prefix_conductor_gcd/evidence/_index|evidence/]]: Exact executable author evidence for L1055.

***

This is a valid fixed-polynomial specialization, uniform in all
four exponents and in the number of word blocks. It bounds a proper-prefix
conductor gcd, not the gcd of the full cycle numerator with its conductor.

**Standing and source.** Author-recorded, tier 0. The published statement of
[[../library/levin_2019_gcd_vojta_blowups/_index|Levin's Theorem 1.1 and Definition 1.4]]
is imported; its full proof is not reconstructed here. The specialization
and the treatment of all exceptional translates are proved locally.
No effective threshold or exceptional list is asserted.

**Exact exception.** If $A=4t,K=2t,a=2t,k=t$, the determinant vanishes
and $4^t-3^t$ divides the full conductor. The identity translate is real;
it must not be discarded. These cells contain the repeated trivial word $(2)$.

Read [_proof.md](_proof.md) and run [the modular controls](evidence/_index.md).
The finite checks do not estimate the unspecified source constant.

## Roadmap

The source-qualified gcd bound is proved at author standing. [[research/g0_cycles/uniform_gcd_cycle_exclusion/_index|the uniform cycle-exclusion sketch]]
explains why fixed products of such pivots do not repair all-word compression,
and why this result alone excludes no hypothetical integer cycle.
