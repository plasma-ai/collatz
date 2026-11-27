---
name: theory/g2_divergence/L4861_bounded_difference_renewal_transport/_proof
title: A renewal envelope for actual bounded-difference returns — proof
desc: Complete argument, hypotheses and limitations of the claim.
tags: []
sources: []
created: 2026-10-27T14:20:00Z
updated: 2026-10-27T14:20:00Z
---

# A renewal envelope for actual bounded-difference returns — proof

***

Put delta=y-x. During any output odd step, if x is odd then
delta'=3delta/2; if x is even then

    delta'=3delta/2+x+1/2.                             (1)

Starting at a selected cut with positive delta, it stays positive
and increases by at least 3/2 throughout an uninterrupted output
odd run. Therefore it cannot be at most B at a second selected cut
at least R steps later in that run.

For -B<=delta<0 and x>=3B at the first cut, suppose q common odd
steps precede the first input-even/output-odd step. Its new difference
is exactly

    (3/2)^q (x+1+(3/2)delta)-1/2 > B.

It subsequently stays positive and grows by (1). If there is no such
mismatch, abs(delta) grows exactly by 3/2 each step. This again
precludes two selected cuts separated by at least R across one
uninterrupted output odd run. The initial integer difference has
absolute value at least one, making (3/2)^R>B the needed threshold.

## The full future envelope

Fix i and an integer u>=t_i. Choose a with t_a<=u<t_(a+1), and
let t_(b+1) be the first cut at least R after t_(a+1). Then
t_b<t_(a+1)+R. An output odd run starting at u cannot extend
past both t_(a+1) and t_(b+1), by the preceding separation estimate.
Since d_y(u)=v2(y_u+1) is exactly its initial odd-run length,

    d_y(u) <= ell_a+R+ell_b-(u-t_a).                   (2)

Put Delta=t_a-t_i and delta0=u-t_a. If E_i is infinite the
claimed inequality is immediate in the extended reals. Otherwise
its definition gives

    ell_a <= (E_i+2Delta)/7,
    ell_b <= (E_i+2Delta+2ell_a+2R)/7.

Use these in (2), multiply by three and subtract 2(u-t_i):

    3d_y(u)-2(u-t_i)
       <= (48/49)E_i+(27/7)R-(2/49)Delta-5delta0.

Taking the supremum over the entire future proves the first bound.
Since E_i>=7ell_i>0 and 27/7<4, it implies D_y(t_i)<=E_i+4R.
If every gap is at most L, equation (2) directly gives
d_y(u)<=2L+R for every u>=t_0.

## Divergence and H2

If x diverges, discard finitely many cuts to ensure x_(t_i)>=3B.
At every remaining cut y_(t_i)>=x_(t_i)-B tends to infinity.
Thus y has an unbounded subsequence. If an ordinary deterministic
positive orbit does not tend to infinity, it revisits some finite set
infinitely often, repeats a state, and becomes periodic. It is then
bounded, a contradiction. Hence y diverges.

A finite liminf E_i gives a cofinal bounded subsequence of complete
D_y(t_i). The equivalence between H2 and finite liminf D in
[[theory/g2_divergence/L4506_depth_envelope_h2_transfer/_index|L4506]]
now proves H2. This is the only external claim consumed in the proof.
The selected cuts all belong to the same originals and fixed relative
clock. No intermediate bound on slopes, intercepts or third-track
carries is required.

## Positivity and controls

Positivity cannot be removed. Start x=-7,y=-3 in the signed-integer
extension of 3x+1. The first track cycles through -7,-10,-5; the
second reaches -1. Their positive differences stay at most nine,
yet the second track has an infinite odd run. These are not positive
ordinary sources. The positive difference estimate (1) has analogues
for 3x-1 and 5x+1; it alone excludes no cycle or divergent orbit.
Identifying the run length with v2(y+1), and the H2 criterion used
here, is specific to the stated 3x+1 setting.

The theorem is a consumer of actual return times. H2 of the input
has not been shown to supply these cuts, bounded differences, or a
cofinal bound on their complete renewal envelope. Replacing E_i by a
truncated future maximum, or pooling cuts across different originals
or clocks, is not justified. No strict weakening of L528 is claimed.
