---
name: theory/models_computation/L9698_integral_delayed_block_descent
title: "L9698: integral delayed blocks give strict whole-height descent"
desc: "One integral cut transformation handles all short-gap chains and a compatible adjacent-block word, with every production charged."
tags: []
sources: []
id: L9698
statement: "Let A=(1,2), B=(1,2,4), G_k=(BA)^k BA^2 for k>=0, and C=BBAB. Suppose a positive ordinary 3x+1 cycle of type (n,E), E<2n, admits a cyclic partition into A, G_k and C. At each block cut put H(x)=(23x-5)/24. Replacing A by A, G_k by (3,2,1,1,1)(5,2,1,1,1)^k(3,2), and C by (3,2,1,1,2,1,1,3,4,1,5) constructs a positive ordinary nonterminal native cycle of the same type and strictly smaller complete maximum max_i(3x_i+1). No odd-prime coprimality condition is needed. Every cyclic A/B word with E<2n and no adjacent B blocks admits such a partition. Therefore a globally least-whole-height hypothetical nonterminal ordinary cycle cannot belong to this covered language; this does not exclude all ordinary cycles in that language without the global minimality hypothesis."
status: proved
tier: 0
depends_on: [L9697]
created: 2026-10-28T13:45:00Z
updated: 2026-10-28T14:05:01Z
---

# L9698: integral delayed blocks give strict whole-height descent

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9698_integral_delayed_block_descent/_proof|_proof]]: Three affine identities induct over arbitrary short-gap chains, and exact production bounds certify an ordinary same-type descent.

***

The [_proof.md](_proof.md) gives an induction valid for every $k$, ordinary
recovery from integer endpoints, and complete production envelopes.

**Dependency role.**
[[theory/models_computation/L9697_neighbor_predecessor_obstruction/_index|L9697 supplies the ordinary A/B cut lattice and the literal neighbor obstruction that this construction complements]].
Here $B=(1,2,4)$; it is different from the $B=(1,2,2)$ used in L9694.

**Standing.** Author-recorded tier 0. No independent or formal verification
is claimed. The universal ordinary-source selector remains open.

## Verification

Run the exact
[[research/models_computation/native_offset_descent/closed_decoders/evidence/_index|affine identities, production inequalities and rational calibration checks]].
The finite checks supplement the all-$k$ proof; they do not prove source coverage.

## Roadmap

The stated conditional theorem has no remaining author-proof obligation.
The [[research/models_computation/native_offset_descent/closed_decoders/_index|closed-parser sketch]] requires compatible coupled words for the uncovered
adjacent-$B$ patterns and a selector for ordinary sources outside this alphabet.
