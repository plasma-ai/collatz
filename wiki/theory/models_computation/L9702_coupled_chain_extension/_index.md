---
name: theory/models_computation/L9702_coupled_chain_extension
title: "L9702: delayed short-gap chains admit a compatible coupled exit"
desc: "The integral H46 dictionary extends by every (BA)^k BABBAB block with a uniform complete-height bound."
tags: []
sources: []
id: L9702
statement: "Let A=(1,2), B=(1,2,4), H(x)=(23x-5)/24, P=32111, R=52111 and S=52112113415, with digit strings denoting exponent words. For every k>=0, H conjugates the source block (BA)^k BABBAB to the positive word P R^k S. At an ordinary cyclic A/B cut x=48w-5, its full target production maximum is 138w-14 for w>=47, strictly below the initial source B production 216w-20. These rows may be added to the A, (BA)^k BA^2 and BBAB rows of L9698 using the same H. Any positive ordinary source cycle of type (n,E), E<2n, admitting a cyclic partition into the enlarged dictionary yields a positive ordinary nonterminal cycle of the same type and strictly smaller complete maximum. No universal partition claim is made."
status: proved
tier: 0
depends_on: [L9698]
created: 2026-10-28T15:47:34Z
updated: 2026-10-28T15:47:34Z
---

# L9702: delayed short-gap chains admit a compatible coupled exit

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9702_coupled_chain_extension/_proof|_proof]]: A common intermediate affine map lets arbitrarily many decreasing BA loops precede the fully charged coupled exit.

***

The [_proof.md](_proof.md) gives the compatible exit and its uniform height
bound. This is author-recorded tier 0 without independent or formal review.

**Dependency role.**
[[theory/models_computation/L9698_integral_delayed_block_descent/_index|L9698 supplies the common integral cut map, existing rows and ordinary endpoint argument]].

## Verification

Run the
[[research/models_computation/native_offset_descent/closed_decoders/transient_states/evidence/_index|exact recurrence and exit-envelope certificates]].

## Roadmap

The conditional extension is complete. The
[[research/models_computation/native_offset_descent/closed_decoders/transient_states/_index|ordinary-source selector]]
remains open beyond the enlarged language.
