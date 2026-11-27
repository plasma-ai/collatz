---
name: theory/models_computation/L9555_dyadic_forest_gluing/_proof
desc: "Returning upper excursions attach to old leaves and reconstruct the complete larger escaping forest."
tags: []
sources: []
created: 2026-10-28T11:10:00Z
updated: 2026-10-28T11:10:00Z
---

# theory/models_computation/L9555_dyadic_forest_gluing/_proof

***

Use the native escaping forest and height characterization of
[[theory/models_computation/L9548_escaping_image_depth/_index|L9548]].
An old root $r$ is odd, $r<Y$, and $T(r)\ge Y$.
An even step in $[Y,2Y)$ returns below $Y$. Two consecutive odd steps
starting in this band leave it upward, since their multiplier is $9/4$
and their additive correction is positive. Direct parity calculation gives
the two returning cases:

$$r\equiv1\pmod4:\quad u=(3r+1)/4,\quad t=2;$$

$$r\equiv3\pmod8,\quad9r+5<8Y:\quad u=(9r+5)/8,\quad t=3.$$

In the first case $Y/2\le u<3Y/4$; in the second
$3Y/4\le u<Y$. Both give $u\equiv1\pmod3$.
Thus neither the even predecessor $2u$ nor an integral odd predecessor
lies below $Y$. Each return is a leaf of the full old inverse graph.
The two formulas are injective and their ranges are disjoint. Every upper
vertex has at most one predecessor below $2Y$, since its even predecessor
lies outside that interval.

If the return $u$ does not escape below $Y$, neither does the old root
escape below $2Y$. Otherwise let $R(u)$ be its old root and $d(u)$ its
forward distance to that root. Put an edge $r\to R(u)$ of weight
$t+d(u)$. If the excursion exits $2Y$, put a terminal edge carrying
its actual exit time. Classify absorption edges and directed cycles,
together with their feeders, as nonescaping. Every other root has a
finite terminal distance $\tau(r)$ equal to the sum of its edge weights.

For a source $x$ in a retained old component, its larger exit time is
its old distance to the root plus $\tau(r)$. The maximum over that
component is $h_Y(r)+\tau(r)$. A source in $[Y,2Y)$ either exits
directly or reaches a lower source in at most two steps; append the
corresponding lower exit time. These cases exhaust all original integers,
giving the exact escape classification and maximum exit time.

For heights, initialize retained lower vertices with their old heights.
Each upper starting source that returns below $Y$ supplies its actual
one- or two-step length at its first return. Process the acyclic retained
root graph toward terminal roots. An edge from $r$ supplies
$h_{2Y}(r)+t$ at its return leaf $u$; propagate this value forward in
the old component, incrementing by one and taking maxima with existing
heights. Upper heights follow their unary predecessor chains. Induction
on the root graph includes all incoming components and all upper sources.
It recovers the exact heights, so L9548 recovers every image rank.

No component or potential cycle is discarded without its native forward
classification. The construction is an identity, not a uniform depth bound.
