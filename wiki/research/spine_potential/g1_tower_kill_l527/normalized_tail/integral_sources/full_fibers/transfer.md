---
name: research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/transfer
desc: |
  Literal full-prefix tests include shallow formal H1 schedules and
  an exact rank-one counterexample at a prescribed plateau cut.
tags: []
sources: []
created: 2026-10-27T20:02:51Z
updated: 2026-10-27T20:02:51Z
---

# research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/transfer

Let t_j be binary digit-sum parity. The following are exact infinite
formal reset schedules. No ordinary integer realizing them is asserted.

| Profile | Run depths | Extra gaps |
|---|---|---|
| Slow Thue | d_j=1+ceil(j/3)+t_j | g_j=1 |
| Plateau | d_j=1+floor(sqrt(2j)) | g_j=1 |
| Shallow | d_(2i)=1+i+t_i, d_(2i+1)=1 | g_j=1 |
| Bounded gaps | d_j=1+j+t_j | g_j=1+t_j |

Each has formal H1. Apart from the inserted shallow runs, the depths
tend to infinity. From a state with r remaining odd steps, a later
deep run of depth D_next begins after r+C steps, with C uniformly
bounded; C<=3 suffices. Present domination compares the score 3r
with 3D_next-2(r+C), forcing

$$
 5r\geq3D_{\rm next}-2C.
$$

Thus depths at late present-dominated times tend to infinity. Late
even states and the inserted depth-one runs fail the same comparison.
The accumulated clock grows faster than individual depths, so scores
tend to minus infinity and suffix maxima exist cofinally. The average
odd clock per reset tends to infinity while g_j<=2, which gives formal
DIV* for the multiplier cocycle as well. This is a proof about the
formal schedules, not a positive-integer Collatz counterexample.

The [evidence](evidence/_index.md) reconstructs the literal coefficients
at anchors 0 and 8, also 9 for the shallow profile, at D=32,64 and
L=2D-8. It checks the original prefix decomposition coefficient by
coefficient before constructing the full source. The actual row prices
include that same prefix. Removing the shallow runs would change this
source and is not done.

## An exact all-cut rank counterexample

At anchor 8 of the plateau profile, D=32 and L=56, the complete source
has dimension 12 but image rank one. Its reduced pair is

$$
 B=1-2Z^6,\qquad
 A=1+(1-Z)(2Z^5+4Z^{10}+8Z^{15}+16Z^{20}).
$$

It has degree 21 and exact contact 56. The full integer kernel is
reconstructed by HNF and every row reduces to this same rational
function; all rational source pairs are its polynomial multiples
of degree at most 11. At D=64,L=120 the same anchor has rank two.
This refutes rank two at every prescribed cut, not the cofinal
endpoint theorem L3309.

## Endpoint rank and its price

The formal continued-fraction construction of L3309 gives explicit
cofinal rank-two cuts for every nonrational rational-coefficient series.
On the Thue source its first positive denominator degrees are
3,4,11,12,13,16,17,18,19,20. Finite rational truncations are used only
below their certified contact horizon, and the output is checked
against a longer literal series.

The unoptimized convergent pair has paid margin only 2.000373 at
Thue D=40; for the h=4 ramp it is 0.777811 at D=40 and is negative
at D=36. These are failures of the naive basis price, not of endpoint
rank. They justify optimizing the full source and its image fibers.

The remaining transfer input is a quantitative estimate of the full
quotient metric at actual H1 source cuts. Nonrationality alone neither
locates useful cuts in a selected moving window nor bounds the cost
of their coefficient lifts. The fixed-modulus failure in L3301 and
the good-reset contact failure in L3300 retain their original scope.
