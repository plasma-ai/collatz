---
name: theory/models_computation/L10946_guarded_event_compression
title: "Complete event compression on the ordinary guarded relation"
desc: "A regular next-flip flag and exact complete return formula retain one ordinary source."
tags: []
sources: []
id: "L10946"
statement: "For the ordinary guarded relation D and G defined in the proof, writing nu=128m+s and v2(m)=7j+r, the next-event flag E is 1 exactly when r=1 and 243^(j+1)*oddpart(m)+s=0 mod 64. It is a finite binary predicate, is nonincreasing on every D-to-D edge, and has the complete boundary return formula and conditional termination rank stated in the proof."
status: "proved"
tier: 0
depends_on: ["L9500"]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T23:31:54Z
---

# Complete event compression on the ordinary guarded relation

[[theory/models_computation/_index|..]]

[[theory/models_computation/L10946_guarded_event_compression/_proof|_proof]]: A regular next-flip flag and exact complete return formula retain one ordinary source.

[[theory/models_computation/L10946_guarded_event_compression/evidence/_index|evidence/]]: Exact integer replay of the stated finite obligations.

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
