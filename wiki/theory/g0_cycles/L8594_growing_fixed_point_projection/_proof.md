---
name: theory/g0_cycles/L8594_growing_fixed_point_projection/_proof
desc: "Growing local-word fixed points admit one surviving-state probability bound."
tags: []
sources: []
created: "2026-10-28T07:09:56Z"
updated: 2026-10-28T07:11:11Z
---

# theory/g0_cycles/L8594_growing_fixed_point_projection/_proof

***

Use [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/mixed_drop/conventions|the literal mixed source and original-family conventions]].
Here D=2^E-3^K, n_i=D*x_i, h_i=floor(log2 x_i), alpha=log2(3), and
N(z)=|z|*|z|_2*|z|_3. A nonzero form is strict when N(T)<1.
Every primitive divisor is the actual integer gcd. Heights and coefficient
recipes are proposed before exposing free block permutations; realization
remains part of the event. These are rational-source statements, with no
assertion that a source is an integer cycle.

## Statement

Fix a constant C0. Let f have height J, and let [a,b] be a nonempty
nonclosing source arc of length r=b-a<=J/1000. Require the endpoint heights
of this arc to be at most C0*(J+1). Write its literal affine map as

    x_b=(3^r*x_a+B)/2^F,   M=2^F-3^r,   phi=B/M.

The probability that ANY such proposed (f,a,b) has N(x_f-phi)<1 tends to
zero along BOD. More precisely, the sum of the probabilities at height J
is bounded by a fixed polynomial in J times exp(-cJ), for an absolute c>0.
The word and phi are the actual word and its actual fixed point. This does
not assert a bound uniform over independently chosen rational shifts.

Here and below N(y)=|y|*|y|_2*|y|_3. The endpoint-height restriction is for
counting; it permits any fixed ratio between the projected and original
heights. It does not cover a shift encoded arbitrarily far above f.

## Arithmetic and conditioning

Every nonclosing exponent lies in {1,2,3}. The arc recursion gives

    0 < B < 2^(3r),  0 < |M| < 2^(3r),  gcd(M,6)=gcd(B,6)=1.

For example, B_(t+1)=3B_t+2^F_t and F_t<=3t prove the bound on B by
induction. Put Y=M*x_f-B. The desired strictness is

    N(Y)<N(M)=|M|.

Since |phi|<2^(3r), its realization at height J gives
log2|Y|-log2|M|>=J-1 for sufficiently large J. Condition on the whole
blocks meeting [a,b], and subsequently on all block types. The coefficients
M,B are then fixed. For permutations of all remaining blocks,

    D*Y=M*n_f-B*D.

The coefficient M is a unit at both relevant primes. The single-state
prefix/suffix decoders therefore apply. The chosen local word deletes at
most r/4+O(1) complete block positions from either decoder. This is how
growing denominators are paid: condition on their actual word and remove
that word's blocks. Do not enumerate exponentially many rational shifts.

## The closing-blocked case has no aligned exception

Let a_f be the backward pullback of zero through the closing step, as in
[[theory/g0_cycles/L8593_growing_nonclosing_support/_index|the growing nonclosing bound]]. Its reduced denominator is EXACTLY 3^(K-f), not merely a divisor
of it: backward induction leaves its numerator nonzero modulo three.
Thus beta=M*a_f-B is nonzero, since M is prime to three. Moreover

    v2(beta) <= log2(64|M|+|B|)+alpha*(K-f)
             <= 3r+2(K-f)+7.

Put m=floor(J/250). If K-1-f<m, this is at most 0.011J+9. On the other
hand, Y-beta=M*(x_f-a_f) has binary valuation at least k>0.02J for large
J. Hence v2(DY)=v2(beta) is bounded as displayed. Strictness forces a
ternary tail of order J. The last m steps before f supply that tail,
discarding the conditioned word and at most bounded boundary blocks.

If K-1-f>=m, the first m steps after f avoid the closing step. A strict
member has a binary valuation at least (J-1)/2 or a ternary valuation at
least (J-1)/(2alpha). The first and last m steps respectively lie in the
required decoding windows. After deleting the local word, each supplies
at least

    (m-r)/4-O(1) >= 3J/4000-O(1)

complete independent block positions. Average their type choices only
after the conditional residue estimate. [[theory/g0_cycles/L8591_single_gap_decoding/_index|The fixed-window type average]] gives the bound
2*(5/8)^(3J/4000-O(1)). The closing-blocked case needs just one tail.

The positions f,a,b and the proposed heights cost a polynomial in J by
height occupation. Realization of their heights remains part of the event,
and is not conditioned on. Summation from b0 to infinity proves the stated growing-word bound.

## Consequence for an original projected form

Suppose two nonclosing local maps have a common fixed point phi, and an
original integer-coefficient zero-sum member reduces exactly to

    T=lambda*(x_f-phi),  lambda in Z[1/2],  lambda != 0.

Then N(lambda)>=1, so T strict implies N(x_f-phi)<1. This is the exact
L8589 implication, now with a growing source word supplied by the growing-word bound above. It
counts the surviving state/word event once, irrespective of the number
of remote presentations producing it. It retains the actual primitive
division because the original combined coefficients are integers.

The retained alias has f=14801, J=5071, local arc [3,4], phi=-1 and
lambda=(5*2^5055-14)/4. It is inside this scope. No claim is made that
every possible common-root configuration has this form.

## Evidence and scope

[[theory/g0_cycles/L8581_mixed_one_drop_sources/_index|L8581 supplies the literal source law and deterministic height geometry]]; [[theory/g0_cycles/L8589_bounded_cluster_norm_projection/_index|L8589 supplies the exact common-fixed-point projection]]; [[theory/g0_cycles/L8591_single_gap_decoding/_index|L8591 supplies the fixed-recipe affine decoder and type average]].

[[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/mixed_drop/single_gap/evidence/_index|The literal exact replay]] preserves the declared
finite domains and counterexamples. The probability estimates are the author
arguments above, not consequences of a finite pass. The q=3,c=1 source and
its ternary decoder do not exclude the native 3x-1 or 5x+1 control cycles.
