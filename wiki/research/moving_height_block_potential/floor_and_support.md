---
name: research/moving_height_block_potential/floor_and_support
desc: |
  Internal-floor source windows, an all-height power-sign guard and exact support cuts, with the remaining native exit gap.
tags: []
sources: []
created: 2026-10-28T09:45:00Z
updated: 2026-10-28T09:45:00Z
---

# research/moving_height_block_potential/floor_and_support

***

## What the guard proves

The [[theory/models_computation/moving_height_blocks/L9753_first_power_crossing_pays/_index|power-sign theorem]]
shows that for source height h>=64, the first cumulative power contraction
3^T<2^A at an actual boundary through sixteen pays against the unchanged
original. Thus the remaining large-height D16 question is whether such
a native boundary always occurs. Positive carry has been handled on the
contracting-power region; existence of that region along every original
has not. Below height 64, D16 remains unproved here as well.

The proof uses a native O(log x) odd-edge count bound, the original-source
carry reserve, Matveev's published two-logarithm lower bound, and exact
rational separation for the finite height bridge. No density or finite
Collatz verification replaces an individual original. The theorem is
author-recorded and warrants independent scrutiny before substantial
reliance; it has no independent tier.

## Native internal-floor accounting

At every prefix retain (x,n,T,A,q,m), where q=C/3^T and m is the
minimum pre-edge odd integer. Initially q=0,m=x. Keep x unchanged.
The [[theory/models_computation/moving_height_blocks/L9749_internal_floor_source_windows/_index|exact cumulative product]]
gives q<=RT/(3-RT/x) whenever m>=x/R and RT<3x. For fixed R and
boundary count J, a fixed-endpoint inverse query has only polynomially
many candidate entries in the source bit length, followed by native replay.
This is not a polynomial enumeration of all endpoints.

[[theory/models_computation/moving_height_blocks/L9750_unbounded_internal_valleys/_index|A native family refutes a universal fixed R]]:
x_s=(2^(2s)(2^(4s+1)-1)-1)/3 has an unpaid first boundary but internal
minimum 2^(4s+1)-1, and their ratio is unbounded. This family does not
refute a bound conditional on sixteen-boundary survival.

The [[theory/models_computation/moving_height_blocks/L9751_floor_minimum_source_operator/_index|minimum-original recursion with its native floor guard]]
therefore retains R as a parameter. Its update accepts label mu_j^R(y)
only when it is at most both the new endpoint and R times the block's
pre-edge minimum. The label has its own actual history. No histories are
spliced, and no minimum or block endpoint replaces the comparison source.

R=16 covers all retained unpaid calibration prefixes, including the
fourteen-boundary witness and the five sixteen-boundary witnesses. Complete
queries at the two specified heads are empty at lengths two through six
in that region, as [[theory/models_computation/moving_height_blocks/L9752_floor_restricted_head_exclusions/_index|the head certificates]]
state. Their added length-five and length-six clauses must not lose the
floor hypothesis.

## A separate ordinary-descent consumer

A least positive odd counterexample to Collatz, if one exists, has all odd
iterates at least its original. It therefore remains in the R=1 operator
forever. Proving all its cells empty at some fixed horizon would prove
Collatz by strong induction. This is a changed sufficient condition, not
a proof that the sixteen-boundary obligation may ignore internal descent.

For h>=40 and through sixteen actual blocks, L9753 identifies this R=1
region exactly with histories whose prefix power ratios never drop below
1. Such a history has q<=T/3 and the source window
ceil(2^A z/3^T-T/3)<=x<=floor((2^A z-1)/3^T), without a denominator
restriction. The remaining uniform positive-power exclusion is open.

## Discrete support is the tested repair

[[theory/models_computation/moving_height_blocks/L9754_small_carry_prefix_counterplay/_index|The small-carry counterplay]]
keeps cumulative q<16/9, changing integer heights, exact affine transport,
and floor(h/5) native valuations at every proposed block. It still expands
forever when the residual word support is replaced by an interval. Every
proposed transfer is nonnative; the actual displayed source descends in
its first block. Reducing carry width alone does not repair that relaxation.

Writing valuations a_i=1+e_i grades exact support by b=sum e_i.
[[theory/models_computation/moving_height_blocks/L9755_exact_extra_bit_support/_index|The one-extra-bit support and all-height source classification]]
give strict gaps with an exact membership test. They reject the entire
synthetic family. This is a first-tested unbounded support cut, but is not
yet a ranking or exit-time bound.

The tempting extension that bounded carry forces bounded or logarithmic
b is [[theory/models_computation/moving_height_blocks/L9756_native_small_carry_large_support/_index|refuted by native prefixes]].
A word of m ones followed by m entries in {1,2}, with floor(m/2) twos,
gives binom(m,floor(m/2)) actual sources of height
2m+floor(m/2)+1, all remaining above their original with q<2, only two
valuation bits before their first clock. This rules out literal sparse
listing as a universal compression. It gives no lower bound against a
symbolic description of the support, and no universal unpaid completion.

## Next exact question

Construct a parameterized lower envelope using the full residual support
when b grows with the source height. It must be closed under native block
composition while keeping the original threshold and the endpoint
parameter. First test any proposed compression on the complete binomial
family above; it must preserve those genuine prefixes and reject the
synthetic one-extra-bit gaps. The existing support normal form and its
b=1 cut pass these first tests. No uniform Bellman exit inequality on the
growing-b region has yet been obtained, so the repair remains open.

The native 3x-1 cycle minima 5,17 and 5x+1 minima 13,17 survive the R=1
operator. Original 27 under 5x+1 internally descends to 17, while its
R=16 boundary label survives. Carry accounting and the floor alone do
not distinguish these controls. The power-sign theorem explicitly uses
the target map, its positive carry, its native cap and its height range.
