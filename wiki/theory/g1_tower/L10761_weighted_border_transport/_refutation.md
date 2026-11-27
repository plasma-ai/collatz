---
name: theory/g1_tower/L10761_weighted_border_transport/_refutation
desc: The exact plateau has an odd first coordinate and an even residual coefficient, making the proposed half-border nonintegral.
tags: []
sources: []
created: 2026-10-29T00:20:00Z
updated: 2026-10-29T00:20:00Z
---

# theory/g1_tower/L10761_weighted_border_transport/_refutation

***

Take Q=1-8X^10 and R=1+6X. Multiplying by the stated
truncation gives

    QG-R=-3072X^31-4096X^40.

Thus the pair has the required contact and degrees, q_0=1,
ell=-3072, and (q_0+ell)/2=-3071/2 is not integral. This is
an exact counterexample to the statement, including its full
specialized integer coefficients.

The polynomial is the normalized weighted source of the local
plateau with repeated blocks O^9 E O E^2, after its initial X^9
factor is removed. For a general shortcut word the true source is
f_j=eta 2^J_(j-1)(2^e_j-1), not an all-odd sign word. The full
source with q=2/a is retained, including the removed X factor when
returning to the original bank. For varying depths with gaps g_i=2,
the accumulated normalized multiplier is 8^h(2/a)^(sum_(i<=h)(d_i+1));
the factor8^h cannot be dropped.

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/degree_extension/primitive_cross_roots/short_spaces/weighted_sources|The weighted finite tests]] also show
rank-one contact bands and the cost of widening them. A failed
odd-symbol transfer or a negative displayed margin is not a lower
bound on optimal primitive pairs and does not refute L1467.
