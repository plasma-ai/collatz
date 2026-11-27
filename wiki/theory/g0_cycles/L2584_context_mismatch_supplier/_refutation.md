---
name: theory/g0_cycles/L2584_context_mismatch_supplier/_refutation
desc: Exact binary word with a single at-scale rectangle, equal paired valuations, and a positive-anchor affine repair.
tags: []
sources: []
created: 2026-10-27T12:12:02Z
updated: 2026-10-27T12:12:02Z
---

# theory/g0_cycles/L2584_context_mismatch_supplier/_refutation

***

Use the primitive exponent word

    (1,1,1,1,2,1,1,2,2,2,2,1,2,2,2,2,2).

It has K=17,E=27,q=5077565 and reduced integer numerators

    (281981411,425510899,640805131,963746479,1448158501,
     1087388267,1633621183,2452970557,1840997309,1382017373,
     1037782421,779606207,1171948093,880230461,661442237,
     497351069,374282693).

All exceed q, and the literal rows close. The spread is
X=2170989146/5077565. The only qualifying simple rectangle,
up to row and column symmetries, is (6,7,11,13) with h=1,
f=5, s=s'=9; here 729>X. The two column valuations are both
10 and the two row ternary valuations are both 1. Hence no
qualifying rectangle has the mismatch required by the statement.

The completeness check enumerates each four-element position set,
each of its three column pairings and both row orientations. The
maximal common past and future windows determine whether the labels
are distinct. Maximal windows suffice for the scale test in a binary
word: increasing h improves its left side, while increasing f changes
abs(s-s') by at most one and multiplies the scale ratio by at least
3/2. Thus no smaller qualifying window is missed. No context cell
is discarded and no output cap is used. The exact word is retained
as `mismatch17` in the shared closure evidence assets.

The tuple value is -718725120, with valuations (13,1) and normalized
core 5849/1015513<1. Its nonzero character has a separate elementary
certificate: unroll the literal rows from an arbitrary positive x at
phase zero. The same four-value form is

    -(1315845*x+1137381)/524288,

which is negative for every positive x. This repairs the particular
witness without repairing the universal mismatch assertion.

The word also passes a two-value sufficient test: its longest repeat
has length 5 and 2*3^5>X. It therefore does not refute a different
supplier restricted to words surviving every pair test. The
[[research/g0_cycles/shared_integer_values/weighted_thresholds/context_rectangles|context
analysis]] states the exact integrality consumer and the remaining gap.
