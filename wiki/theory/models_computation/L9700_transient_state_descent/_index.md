---
name: theory/models_computation/L9700_transient_state_descent
title: "L9700: a transient cut state gives four infinite descent families"
desc: "Two integral cut maps give compatible delayed decoders with a uniform bound on every target production."
tags: []
sources: []
id: L9700
statement: "Put A=(1,2), B=(1,2,4), H(x)=(17x+1)/12 and K(x)=(17x+13)/24. For every k>=0 the four source blocks B^(2k+2)A, B^(2k+1)ABBA, B^(2k+1)A^2BBA and B^(2k+1)A^3BB have H-to-H positive-word decoders 512(121712)^k followed respectively by 12141, 3211132141, 311131132141 and 311111121244; digit strings denote exponent words. A has decoder 21. A positive ordinary 3x+1 cycle of type (n,E), E<2n, with a cyclic partition into these blocks therefore yields a positive ordinary nonterminal cycle of the same type and strictly smaller complete maximum max_i(3x_i+1). At each block input x=48w-5 the full target maximum is 204w-20, below the source production 216w-20. Every cyclic A/B word whose maximal B-runs all have even length admits this partition. Consequently a globally least-whole-height hypothetical nonterminal ordinary cycle cannot have such a partition. No universal source coverage is asserted."
status: proved
tier: 0
depends_on: [L9697]
created: 2026-10-28T15:47:34Z
updated: 2026-10-28T15:47:34Z
---

# L9700: a transient cut state gives four infinite descent families

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9700_transient_state_descent/_proof|_proof]]: Exact two-state identities, a decreasing loop and complete affine envelopes give an ordinary same-type descent.

***

The [_proof.md](_proof.md) gives the exact state identities, ordinary
realization and uniform complete-height estimate for arbitrary loop count.

**Dependency role.**
[[theory/models_computation/L9697_neighbor_predecessor_obstruction/_index|L9697 supplies the ordinary A/B cut lattice]];
the new states avoid an odd-prime residue condition on that lattice.

**Standing.** Author-recorded tier 0, without independent or formal review.
The statement is conditional on a cyclic source partition; it does not
exclude an arbitrary cycle in this language merely by descending to a
cycle outside it.

## Verification

Run the
[[research/models_computation/native_offset_descent/closed_decoders/transient_states/evidence/_index|exact state identities and affine envelope certificates]].
The induction supplies the unbounded quantifier; finite samples do not.

## Roadmap

The stated conditional construction has no remaining author-proof gap.
The [[research/models_computation/native_offset_descent/closed_decoders/transient_states/_index|source-coverage problem]]
still requires a compatible construction for resonant mixed and odd B-runs,
and for ordinary sources outside A/B.
