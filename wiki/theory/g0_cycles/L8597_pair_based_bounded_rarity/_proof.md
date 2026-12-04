---
name: theory/g0_cycles/L8597_pair_based_bounded_rarity/_proof
desc: "The full pair-based bounded subclass is summably rare, including inactive anchors."
tags: []
sources: []
created: "2026-10-28T07:09:56Z"
updated: 2026-10-28T07:11:11Z
---

# theory/g0_cycles/L8597_pair_based_bounded_rarity/_proof

***

Use [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/mixed_drop/conventions|the literal mixed source and original-family conventions]].
Here D=2^E-3^K, n_i=D*x_i, h_i=floor(log2 x_i), alpha=log2(3), and
N(z)=|z|*|z|_2*|z|_3. A nonzero form is strict when N(T)<1.
Every primitive divisor is the actual integer gcd. Heights and coefficient
recipes are proposed before exposing free block permutations; realization
remains part of the event. These are rational-source statements, with no
assertion that a source is an integer cycle.

We treat bounded members
based on a pair-reduced triangle, including its inactive presentation
anchor. The all-equal fallback is in the same conclusion.

If the perturbation anchor is active, every active state belongs to one
height band of bounded width. The deterministic height-transport estimate
puts the support in a nonclosing interval of bounded length, so [[theory/g0_cycles/L8593_growing_nonclosing_support/_index|the growing nonclosing bound]]
applies. The same applies to the all-equal fallback. A canonical ordinary
pair itself is already included in the held canonical estimates; it also
follows by splitting into short-arc and separated cases here.

If the inactive anchor is used at another height, the form is exactly

    q*(x_a-x_b)+p*(x_c-x_d),

with equal heights within each pair and |p|,|q|<=3. If the two heights
remain within a fixed distance, all states again lie in a bounded
nonclosing interval. Otherwise the lower and upper pairs occupy ordered
nonclosing intervals of uniformly bounded length. Their local integer
slopes M_low,M_top are nonzero: a nonempty multiplier 3^r/2^F is not one.
They belong to a fixed finite collection up to the displayed bounded
coefficients, so both local valuations are O(1).

Let G be the nonclosing gap from the last lower label to the first upper
label. Write r for the gap from the last upper label through the closing
step to the first lower label, F_b for its exponent sum, and a_top,
Phi_low for the upper interval's length and lower interval's exponent
sum. The ACTUAL coefficient is

    A_G=2^(F_b+Phi_low)*M_top + 3^(a_top+r)*M_low.           (E2)

If either gap is a sufficiently small fraction of J, the whole support
fits one of the short intervals already proved in [[theory/g0_cycles/L8593_growing_nonclosing_support/_index|the nonclosing bound]] or [[theory/g0_cycles/L8595_short_closing_wrap_rarity/_index|the closing-wrap bound]]. In
the remaining case both gaps have length at least delta*J for one fixed
delta>0. Since F_b includes k, the first term of (E2) has much larger
binary valuation than the second; since r grows linearly in J, the second
has much larger ternary valuation than the first. Consequently

    v2(A_G)=v2(M_low)=O(1),
    v3(A_G)=v3(M_top)=O(1).

The first and last c_delta*J steps of the nonclosing gap G pay the two
alternative tails. This is SC with both of its dominance hypotheses
proved: the two summands have strictly different relevant valuations.
The fixed-recipe decoder and type average give polynomial(J)*exp(-cJ)
after summing over positions, heights and bounded coefficients. Summing
from the source minimum height, which tends to infinity, proves the claim.


## Evidence and scope

[[theory/g0_cycles/L8581_mixed_one_drop_sources/_index|L8581 supplies the literal source law and deterministic height geometry]]; [[theory/g0_cycles/L8587_one_drop_ordinary_size/_index|L8587 supplies ordinary size and the integer constant alternatives]]; [[theory/g0_cycles/L8591_single_gap_decoding/_index|L8591 supplies the fixed-recipe affine decoder and type average]]; [[theory/g0_cycles/L8593_growing_nonclosing_support/_index|L8593 supplies the growing nonclosing-support bound]]; [[theory/g0_cycles/L8595_short_closing_wrap_rarity/_index|L8595 supplies the short closing-wrap bound]].

[[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/mixed_drop/single_gap/evidence/_index|The literal exact replay]] preserves the declared
finite domains and counterexamples. The probability estimates are the author
arguments above, not consequences of a finite pass. The q=3,c=1 source and
its ternary decoder do not exclude the native 3x-1 or 5x+1 control cycles.
