---
name: theory/models_computation/relational_induction/L8230_bounded_word_cover_obstruction
title: "An all-odd prefix with a ternary reserve excludes bounded incoming odd work"
desc: "An integer all-odd prefix excludes smaller ancestors with bounded odd inverse work and arbitrarily many doublings; hence no finite fixed-word catalogue covers size induction."
tags: []
sources: []
id: L8230
statement: >-
  Let T(n)=n/2 for even positive integers and T(n)=(3n+1)/2 for odd positive integers. For integers j,e>=0 and n>0 with n=-1 mod 2^j and 3^e dividing n, every h>0 whose native T-word reaches T^j(n) with at most j+e odd letters satisfies h>=n, with no bound on its even letters. Consequently, for any J,R>=0, all positive n=-1 mod 2^J and n=0 mod 3^R have no smaller merger source at a forward clock at most J using at most R incoming odd letters. This excludes a finite catalogue of fixed-word smaller-source certificates, not parameterized or cyclic proofs with unbounded clocks.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T17:33:05Z
updated: 2026-10-27T17:33:05Z
---

# An all-odd prefix with a ternary reserve excludes bounded incoming odd work

[[theory/models_computation/relational_induction/_index|..]]

[[theory/models_computation/relational_induction/L8230_bounded_word_cover_obstruction/_proof|_proof]]: Proof of L8230, with exact native guards and its stated scope.

***

The [proof](_proof.md) is author-recorded at tier 0. No independent
verification or formalization is claimed.

**Scope.** The bound counts incoming odd letters, not total incoming length. Positive CRT progressions prove the finite-catalogue consequence. An unbounded parameterized clause is outside this obstruction.

**Consumer.** [[research/models_computation/relational_induction/_index|The relational induction sketch]]
uses this result at its stated scope and leaves complete positive coverage open.

## Evidence

From the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/relational_induction/evidence/main.py
```

[[research/models_computation/relational_induction/evidence/_index|The shared exact evidence]]
states its finite domains and distinguishes calibration from the universal
arguments. L8235 additionally uses its exhaustive finite source check as part
of the proof.

## Roadmap

The stated result is complete at author standing. Its broader consumer still
needs a source-priced trace condition across arbitrary later meetings.
