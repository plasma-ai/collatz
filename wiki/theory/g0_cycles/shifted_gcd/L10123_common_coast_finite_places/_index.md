---
name: theory/g0_cycles/shifted_gcd/L10123_common_coast_finite_places
title: "L10123: Finite-place and real-floor controls for full closing words"
desc: "Primitive rational closed words pass any fixed finite prime list and arbitrarily high real floors; selected-root cancellation at seven is unbounded."
tags: []
sources: []
id: "L10123"
statement: "Let alpha=3^266/2^422, beta=3^267/2^423 and K=1551848006402113504948370330097145984603738386486617026684794267558205, with affine maps A(Z)=alpha*Z+K and B(Z)=beta*Z+K. (1) For every finite prime set P and real H>0 there is a primitive positive rational closed word A^r B^n, r,n>=1, whose every phase exceeds H and is p-adically integral for all p in P. Its exact two-adic valuations are 422 or 423 as prescribed by its letters. With L10122's retained published-source qualification, it is not an ordinary integral cycle. (2) For every k>=1 there is a positive-closing primitive word A^(j+o) B A^j B, where o=3*7^(k-1) and 0<=j<o is divisible by three, whose counts are coprime and whose raw closing gcd gcd(D,S) is divisible by 7^k. All its closed values are less than 2^422, so it is unconditionally nonordinary. These are controls on local relaxations, not counterexamples to the shifted-gcd bound."
status: "proved"
tier: 0
depends_on: [L10122]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T13:49:34Z
---

# L10123: Finite-place and real-floor controls for full closing words

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L10123_common_coast_finite_places/_proof|_proof]]: Exact seven-adic lifts and a simultaneous finite-place, real-height construction.

[[theory/g0_cycles/shifted_gcd/L10123_common_coast_finite_places/evidence/_index|evidence/]]: Exact seven-adic lifts and a compressed closed word passing four finite places and the real valuation floors.

***

The [proof](_proof.md) constructs complete rational closing words, retaining
the actual modular root and its multiplicity. A fixed finite prime list
cannot furnish a general exclusion even when all those local conditions
and every fixed real floor pass.

**Dependency roles.** The local constructions and their real bounds are
elementary and written out. Only the nonordinary conclusion for the first
family consumes the
[[theory/g0_cycles/shifted_gcd/L10122_common_coast_binary_exclusions/_index|qualified two-run exclusion]].
The second family's nonordinary conclusion uses its explicit real bound.

**Standing.** Author-recorded, tier 0. The [evidence](evidence/_index.md)
retains the compressed counts and rigorous intervals. No independent review
or claim of global cycle exclusion is made.

## Roadmap

The stated local obstructions are proved. Choosing an obstructing prime
from the actual word's complete denominator remains open in the
[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/zero_exit_returns|closing-divisor sketch]].
