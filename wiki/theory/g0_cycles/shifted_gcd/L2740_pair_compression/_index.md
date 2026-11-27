---
name: theory/g0_cycles/shifted_gcd/L2740_pair_compression
title: "L2740: Exact compression of all phase-pair certificates"
desc: "L2740: Exact compression of all phase-pair certificates."
tags: []
sources: []
id: L2740
statement: "For a positive word split into m blocks 1^(a_i-1),(1+b_i), with K=sum a_i and cyclic numerators T from L2731, the least certificate in L2739 can be computed using the m stripped block cores, their nonzero stripped differences, and only (m-1)K-m(m-1)/2 cross-block raw-pair representatives: for each pair of blocks i<j, compare phase (l,0) for 0<=l<a_i and phase (0,t) for 1<=t<a_j. Omitted within-block differences cannot improve on a stripped block core. Thus this is an exact minimum, not a sampled certificate test."
status: proved
tier: 0
depends_on: [L2731]
created: 2026-10-27T10:24:13Z
updated: 2026-10-27T10:24:13Z
---

# L2740: Exact compression of all phase-pair certificates

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L2740_pair_compression/_proof|_proof]]: Author-recorded argument for L2740, with its hypotheses and limitations.

***

[[theory/g0_cycles/shifted_gcd/L2731_cyclic_denominator/_index|L2731 supplies the exact exponent-one phase recurrence]]. The [proof](_proof.md) uses only multiplication by powers of two and three. It makes the union-certificate test efficient without establishing its uniform inequality.

**Standing.** Author-recorded, tier 0. No independent review or Lean warrant is claimed.

**How to verify.** Read the argument on this card and its companion page, where present. [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/evidence/_index|the shared exact evidence]] states the exact finite checks and their single command; those checks do not prove an open uniform assertion.

## Roadmap

[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/_index|the shifted-gcd research sketch]] records the remaining global obligation and the tested repairs. The stated result is complete at author standing; it does not settle the global target.
