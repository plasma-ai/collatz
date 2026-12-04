---
name: theory/models_computation/L10951_complete_double_odd_product
title: "A complete product for two successive odd-part images"
desc: "A finite arithmetic product retains source, first image, second image, unit residues and canonical halt guards."
tags: []
sources: []
id: "L10951"
statement: "The binary product specified in the proof realizes exactly (n,S(n),S(S(n))) for every ordinary odd unit n>1, with S(n)=oddpart(3n+1), canonical flush and the S(n)=1 guard. After its forced first source digit it has 289 reachable states,578 binary transitions and 96 accepting terminal states,2 of them with S(n)=1. It yields a finite natural representation of q(n)r(S(n)) for finite natural binary readers q,r, but asserts no paying invariant cone."
status: "proved"
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T23:31:54Z
---

# A complete product for two successive odd-part images

[[theory/models_computation/_index|..]]

[[theory/models_computation/L10951_complete_double_odd_product/_proof|_proof]]: A finite arithmetic product retains source, first image, second image, unit residues and canonical halt guards.

[[theory/models_computation/L10951_complete_double_odd_product/evidence/_index|evidence/]]: Exact integer replay of the stated finite obligations.

***

The [proof and conventions](_proof.md) give the precise construction.



**Standing.** Author-recorded, tier 0. The argument and executable checks have
not received independent adversarial review or formal verification. This claim
does not settle Collatz or any ordinary infinite-survivor exclusion.

## Roadmap

The stated proposition is closed at author standing. The
[[research/models_computation/correlated_arithmetic_readouts|whole-integer rank construction]] records its use and the remaining
universal payment and invariant-cone obligations.

The [evidence entry point](evidence/_index.md) replays the finite obligations.
