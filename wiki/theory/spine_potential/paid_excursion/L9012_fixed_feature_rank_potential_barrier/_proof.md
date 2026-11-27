---
name: theory/spine_potential/paid_excursion/L9012_fixed_feature_rank_potential_barrier/_proof
desc: "Proof of L9012."
tags: []
sources: []
created: 2026-10-28T07:52:00Z
updated: 2026-10-28T07:52:00Z
---

# theory/spine_potential/paid_excursion/L9012_fixed_feature_rank_potential_barrier/_proof

***

Choose R to be a positive multiple of 24M, and put n=8R-5,
z=9R-5. Native iteration gives

    8R-5 -> 12R-7 -> 18R-10 -> 9R-5.

The word is 110. Its coefficients are 3/2, 9/4 and 9/8, so
it is primitive in the sense of
[[theory/spine_potential/paid_excursion/L9003_primitive_predecessor_rank/_index|L9003]].
The difference z-n=R is divisible by M. Since R is divisible by
eight and by three,

    v2(n+1)=v2(z+1)=2,  v3(n+1)=v3(z+1)=0.

Both h arguments are identical, and therefore

    F(z)-F(n)=log_q((9R-4)/(8R-4)).

As R tends to infinity through multiples of 24M, the ratio tends to
9/8<q. The displayed increment is then strictly less than one.
No boundedness, linearity or regularity of h is required. Every source
in the family is an actual positive integer; it is a moving family
used to refute a universal one-edge assertion, not a fixed-source
asymptotic counterexample.

At q=8/5 the ratio is already smaller for every R>=24. The exact
checks use R=M=6^K for K=3,4,8,16,32,64, which preserve the
same features and strict inequality; for those tests only divisibility
of R by 24 and M is needed. A finite passing rank bound may have slack
at the starting vertex, so no contradiction to L9005 follows.
