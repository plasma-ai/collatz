---
name: theory/models_computation/L9721_guarded_count_debt_row
title: "L9721: An exact guarded transient row with thirteen units of count debt"
desc: "The recurring AB-then-P source guard forces a positive native seventeen-step row and a strict complete-height bound, while its even count changes from 27 to 40."
tags: []
sources: []
id: L9721
statement: "Let P=12122,Q=1212122,A=PPQ,B=PQ and z be a positive integer congruent to 7143206753206272 modulo 2^54. Starting at H(z)=z/128+1, the exact native target exponents are (2,2,2,2,1,2,5,4,6,2,2,1,2,1,4,1,1). The endpoint is 2^(-20)z'+9489/4096, where z'=(3^17 z+2^16)/2^27, and the maximum of every unhalved target production is 3z/128+4. The guard is forced when the integral normalized source follows AB and then P. For a recurring positive ordinary A/B source the row is strictly below its unchanged complete maximum. The source row type is (17,27), the target type (17,40); this is a transient identity, not a closed same-type target."
status: proved
tier: 0
depends_on: ["L9718"]
created: 2026-10-29T10:39:07Z
updated: 2026-10-29T10:40:54Z
---

# L9721: An exact guarded transient row with thirteen units of count debt

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9721_guarded_count_debt_row/_proof|_proof]]: The actual following P fixes eight more source bits, forces all seventeen native exponents and leaves a strictly quantified even-count debt.

***

The [_proof.md](_proof.md) gives the literal row, its source guard and
all-production bound. This is author-recorded tier 0, without independent
or formal verification. Exponent strings are read in application order;
the displayed tuple avoids ambiguity at larger exponents.

**Dependency role.**
[[theory/models_computation/L9718_integer_grouped_selector/_index|L9718]]
supplies ordinary integrality of $z=(13x-319)/93312$, the normalized
P/Q maps and the ordinary greatest-cut floor. The local symbolic row
itself applies to every positive integer in the stated residue class.

[[research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/peak_profiles/source_carries/evidence/_index|The exact executable evidence]]
checks the congruence, every native division, the endpoint, both counts,
every charged production and failure of the unchanged identity under
3x-1 and 5x+1. The
[[research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/peak_profiles/source_carries/_index|research sketch]]
keeps accumulated debt and nonterminal closure open.

## Roadmap

The stated row is complete at author standing. A compatible return that
restores its thirteen excess even steps is not supplied.
