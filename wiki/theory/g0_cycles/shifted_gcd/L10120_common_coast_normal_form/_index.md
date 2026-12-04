---
name: theory/g0_cycles/shifted_gcd/L10120_common_coast_normal_form
title: "L10120: Valuation-coupled normal form of the common-coast family"
desc: "Valuation-coupled normal form of the common-coast family."
tags: []
sources: []
id: "L10120"
statement: "Keep N, h, k, K and R_t from L10119, and for an integer u put X=3^82*u+N, Z=2^17*X. (1) For every t>=0, R_t(u) is an integer if and only if v2(X)=246+t and 3^(107+t)*odd(X)=-K modulo 2^17; this is exactly one residue class of u modulo 2^(263+t). (2) On that class 2^17*(3^82*R_t(u)+N)=Psi(Z), where Psi(Z)=3^(v2(Z)-156)*odd(Z)+K, and v3(Psi(Z)-K)=v2(Z)-156 whenever 3 does not divide Z. Hence the coast t=v2(Z)-263 is forced by u, and a positive ordinary integer cycle of L10119's returns is exactly a positive integer cycle of Psi all of whose elements have v2(Z)>=263; in odd parts, 2^(e_(i+1))*Y_(i+1)=3^(e_i-156)*Y_i+K. (3) The shape alone admits cycles: for Psi_(c,K',e0)(Z)=3^(v2(Z)-c)*odd(Z)+K' restricted to v2(Z)>=e0, the triples (c,e0,K')=(2,4,59), (3,4,95), (2,3,101) have the cycles 320,464; 128,176; and 176,200. (4) For every fixed depth r there are positive rational closed words over the coasts {159,160}, with 2^B>3^A, whose closing values Z_i all exceed the least positive integer of their depth-r context class. No exclusion of a Psi-cycle is asserted."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T12:37:50Z
---

# L10120: Valuation-coupled normal form of the common-coast family

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L10120_common_coast_normal_form/_proof|_proof]]: Integrality classes, the map Psi, shape cycles and passed floors.

[[theory/g0_cycles/shifted_gcd/L10120_common_coast_normal_form/evidence/_index|evidence/]]: Integrality classes, physical replay, shape cycles and convergent words.

***

The [proof](_proof.md) is elementary 2-adic bookkeeping for parts one and
two, three explicit cycles for part three, and a continued-fraction
construction for part four.

**Dependency roles.** The statement is self-contained for the explicitly
defined maps of
[[theory/g0_cycles/shifted_gcd/L10119_common_coast_closing_divisor/_index|the common-coast cyclic divisor]].
The physical construction in
[[theory/g0_cycles/shifted_gcd/L10117_universal_boundary_rank/_index|the refuted universal boundary rank]]
is context: part one identifies its common dyadic cylinders with the
integrality classes, so the abstract divisor is exactly the physical
family's closing condition.

**Standing.** Author-recorded, tier 0. The exact checks are not an
independent review. The cycle problem for Psi remains open.

**How to verify.** Follow the [local evidence instructions](evidence/_index.md).

## Roadmap

Parts one and two show that the source congruences and the coast length
add no constraint beyond integrality of each return output. Parts three
and four show that neither the shape of Psi nor fixed-depth residue floors
can exclude its cycles. Unbounded-length nondivisibility for this explicit
map remains the open obligation, recorded in the
[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/zero_exit_returns|boundary-return sketch]].
