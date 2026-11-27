---
name: theory/models_computation/source_elimination/L10053_native_pair_haar_coalescence
desc: Every fixed integral exponent-carry state absorbs under fair source bits almost surely, but the prescribed four-odd-prefix pair has infinite mean absorption time.
tags: []
sources: []
id: L10053
statement: "For any fixed integers e,c, drive the exact pair decoder of L10050 by independent fair source bits. It reaches (0,0) almost surely. Equivalently, for Haar-almost every x in Z_2 the pair z=3^e*x+c/3^max(-e,0) formally coalesces; the assertion holds after any fixed finite source prefix and simultaneously for every member of any countable family of initial states. For initial state (3,269) conditioned on source prefix 1111, the subsequent formal absorption time tau satisfies P(tau>2k)>=binomial(2k,k)/4^k for k>=1 and E(tau)=infinity. No assertion for every ordinary positive integer, or upper tail rate, is included."
status: proved
tier: 0
depends_on: [L10050]
created: 2026-10-28T17:30:31Z
updated: 2026-10-28T17:30:31Z
---

# theory/models_computation/source_elimination/L10053_native_pair_haar_coalescence

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L10053_native_pair_haar_coalescence/_proof|_proof]]: Conditional Haar cylinders, a weighted exponent-walk occupation bound, return-chain drift and the infinite-mean obstruction.

***

The [proof](_proof.md) uses the embedded exponent walk, conditional
holding times, weighted excursions and a finite carry-set controller.
It is an author-recorded probability argument, with no independent review.

**Dependency role.**
[[theory/models_computation/source_elimination/L10050_native_meeting_cells/_index|L10050 supplies the integral decoder, native-bit coupling and numerical-diagonal distinction]].

Run `uv run --no-sync python -O wiki/research/models_computation/native_quotient/evidence/main.py --part haar`.
The evidence checks finite algebra and exact prefix counts; the universal
probability conclusion rests on the written argument.

## Roadmap

The metric claim is closed at author scope. No pointwise payment follows:
the [[research/models_computation/native_quotient/_index|original-integer supplier and exhaustion obligations]]
remain open. In particular, a finite expected-time charging argument is
unavailable.
