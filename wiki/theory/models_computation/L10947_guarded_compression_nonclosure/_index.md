---
name: theory/models_computation/L10947_guarded_compression_nonclosure
title: "Guarded compression does not preserve finite binary readouts"
desc: "An ordinary guarded regular family makes binary-length parity after compression non-recurrent."
tags: []
sources: []
id: "L10947"
statement: "On the guarded event domain of L10946, the finite natural binary reader q(u)=bitlength(u) mod 2 composed with C(m)=243^floor(v2(m)/7)*oddpart(m) has no finite rational matrix representation on either the canonical binary source nu=128m+s or the original shortcut source n=(18nu-269)/115."
status: "proved"
tier: 0
depends_on: ["L10946"]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T23:31:54Z
---

# Guarded compression does not preserve finite binary readouts

[[theory/models_computation/_index|..]]

[[theory/models_computation/L10947_guarded_compression_nonclosure/_proof|_proof]]: An ordinary guarded regular family makes binary-length parity after compression non-recurrent.

***

The [proof and conventions](_proof.md) give the precise construction.



**Standing.** Author-recorded, tier 0. The argument and executable checks have
not received independent adversarial review or formal verification. This claim
does not settle Collatz or any ordinary infinite-survivor exclusion.

## Roadmap

The stated proposition is closed at author standing. The
[[research/models_computation/correlated_arithmetic_readouts|whole-integer rank construction]] records its use and the remaining
universal payment and invariant-cone obligations.
