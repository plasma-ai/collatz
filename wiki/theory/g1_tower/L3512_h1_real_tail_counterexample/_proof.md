---
name: theory/g1_tower/L3512_h1_real_tail_counterexample/_proof
title: "A convergent formal H1 word without a uniform depth-tail bound: proof"
desc: An explicit exponential run-gap word has attained pd maxima and a real-convergent deposit whose recentered tails exceed any fixed depth-exponential constant.
tags: []
sources: []
created: 2026-10-27T12:05:55Z
updated: 2026-10-27T12:05:55Z
---

# A convergent formal H1 word without a uniform depth-tail bound: proof

***

The anchor time is
$t_j=(3/2)d_0(2^j-1)$, giving
$3d_j-2t_j=3d_0$ for every $j$. Inside an odd run, advancing one
step decreases the depth by one and increases time by one, so the
discounted score decreases by five. Inside an even run the depth is
zero and the score is strictly below $3d_0$. Every future anchor
attains that common global maximum. Consequently the present is a
maximizer of its future discounted scores exactly at the anchors,
and their depths tend to infinity.

At the $j$th boundary,
$S_j=d_0(2^j-1)$ and $G_j=S_j/2$. The nonconstant term of the
run-gap series there is

$$2^{G_{j-1}}(2^{g_{j-1}}-1)(2/3)^{S_j}
<(8/9)^{S_j/2}.$$

These bounds are summable, so the real full series converges. The
recentered series at a depth-$d$ anchor has first nonconstant term
$(2^{d/2}-1)(2/3)^d$ and all further terms are nonnegative. Its
ratio to $(2/3)^d$ tends to infinity along this same word. This
disproves the stated word-level inference, including attained maxima.
The conclusion is limited to formal words. A hypothetical bound proved
using one positive integer realizer would require additional arithmetic
and is not refuted by this example.
