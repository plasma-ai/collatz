---
name: theory/models_computation/L9699_signed_preimage_decoder
title: "L9699: signed preimages decide delayed positive-word decoding"
desc: "An exact negative evaluation converts every trailing A-block decoder problem into a signed native return with two specified counts."
tags: []
sources: []
id: L9699
statement: "Let A=(1,2), B=(1,2,4), and let P be a nonempty A/B word of type (m,E), numerator N and signed conductor D=2^E-3^m. Put K=(N+5D)/48, an integer. For an even integer J>0 define H_J(x)=J(x+5)/48-5 and z_0=5+JK/3^m. For every integer j>=0, the affine conjugate H_J F_(P A^j) H_J^(-1) is the map of a positive exponent word if and only if the native 3x-1 path from z_0 stays positive and reaches 5 after exactly m+2j steps with total exponent E+3j. If z_0<=0 there is no such word. The positive word, when it exists, is unique. This is a finite-path equivalence and assumes no global convergence statement for the signed map."
status: proved
tier: 0
depends_on: []
created: 2026-10-28T13:45:00Z
updated: 2026-10-28T14:05:01Z
---

# L9699: signed preimages decide delayed positive-word decoding

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9699_signed_preimage_decoder/_proof|_proof]]: Slope and one signed evaluation determine the entire affine map; a positive decoder has the forced signed native itinerary.

***

The [_proof.md](_proof.md) gives the equivalence, including positivity,
exact native valuations and both return counts.

**Standing.** Author-recorded tier 0. A completed auxiliary signed
path decides all tails for its one source block. There is no assumption
that an arbitrary signed path can be decided by a bounded computation.

## Verification

The [[research/models_computation/native_offset_descent/closed_decoders/evidence/_index|signed-path and independent numerator-peeling checks]]
include the successful $BA^2$ and $BBAB$ words, the all-tail failure of
$BB$ at $J=46$, and every even $2\leq J\leq52$ for the fixed BB block.

## Roadmap

The finite-path equivalence is proved. Its
[[research/models_computation/native_offset_descent/closed_decoders/_index|use in a universal source parser]]
still requires a source-forced choice of blocks and complete height descent.
