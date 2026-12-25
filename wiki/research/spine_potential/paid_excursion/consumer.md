---
name: research/spine_potential/paid_excursion/consumer
desc: "The conditional maximum consumer, its source quantifiers, and a finite-census refinement."
tags: []
sources: []
created: 2026-10-28T02:25:59Z
updated: 2026-12-24T10:51:36Z
---

# research/spine_potential/paid_excursion/consumer

***

The upper bound is the open part of the [[research/spine_potential/paid_excursion/_index|whole-target sketch]].
The following lower-bound argument consumes only the stated claims already
present in the corpus and keeps their author standing.

## Shifted carry and the maximum lower bound

For y_u=x_u+1, one-step substitution gives

    y_u=lambda_u*Gamma_u,
    Gamma_u=m+1+sum_(v<u, x_v even) 1/lambda_v.

If sigma=infinity, [[theory/models_computation/pair_trace/L6001_coefficient_stopping_divergence_bridge/_index|L6001 gives a distinct divergent positive orbit]].
Write log(x_u/m)=log(lambda_u)+e_u, where
e_u=sum_(v<u,x_v odd) log(1+1/(3x_v)).
[[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000 bounds the reciprocal sum]],
so e_u increases to a finite limit and x_u/lambda_u=m*exp(e_u)
has a finite limit. Divergence gives lambda_u->infinity, and hence
Gamma_u increases to a finite positive Gamma_infinity. These are the
same carry and integer-rank inputs used by
[[theory/models_computation/pair_trace/L7756_logarithmic_abel_consumer/_index|L7756's Abel consumer]].

L6000 also gives N(X)<=8X^(39/40) for any finite distinct prefix.
Among x_0,...,x_(H-1), some x_j>=(H/8)^(40/39). Let v be the
preceding multiple of four. Then

    lambda_j<=(3/2)^3*lambda_v,
    x_j+1<=Gamma_infinity*lambda_j,  v+1<=H.

Therefore, with the original source and aligned endpoint kept,

    Pi_m(H)>=(1/39)log H-log Gamma_infinity
                 -(40/39)log 8-3log(3/2).

For a finite distinct live prefix the same argument uses its largest
Gamma. Replacing the census by [[theory/spine_potential/paid_excursion/L8993_reinjected_finite_orbit_census/_index|L8993]] gives

    Pi_m(H)>=(1/24)log H-log Gamma_infinity
                 -(25/24)log 36-3log(3/2).

Either contradicts the respective strictly subcritical liminf upper
bound. Conversely finite sigma makes the killed maximum eventually
constant. Together with L6001 this proves the stated all-source
equivalence for the original threshold 1/39 at the qualified premises.
Strengthening a lower consumer does not prove the required upper input.

[[theory/spine_potential/paid_excursion/L15002_uniform_prices_imply_clock_free_price/_index|L15002 (tier 0) makes this comparison uniform in the source]]:
a price lambda_v<=C(m+1)^B(v+1)^theta at every aligned live time of every
positive original, with fixed C>0, B>=0 and 0<=theta<20/19, implies the
clock-free price L9002.

## Scope of height and growth comparisons

For the aligned live set, put
Pi_ht(H)=max log((x_u+1)/((m+1)(u+1))). The exact comparison is

    Pi_ht(H)-log(Gamma_H/(m+1)) <= Pi_m(H) <= Pi_ht(H).

On a survivor these differ by a bounded amount. A bound on the
normalized coefficient maximum gives a polynomial bound on running
height, allowing the three-step alignment loss. The reverse implication
from an unweighted height estimate only at sparse horizons is not proved
by that calculation: each endpoint's factor u+1 has been discarded.
Likewise limsup log(lambda_u)/u>0 alone does not imply a logarithmic
orbit census or exclude long slow portions. Those implications remain
unproved and are not premises.

A lower bound under the infinite-survivor assumption is the consumer half
of a contradiction proof. It does not rule out arithmetic upper bounds
on positive integer sources. Moving sources with long live words also
do not refute a statement quantified over one original at every horizon.

## Further census scope

The same finite compression argument at an odd threshold
1/2<t<log_3 2 gives, with gamma=t*log_2 3<1 and binary entropy h,

    N(X)<=C_t*X^h(t)+O(log X)+N(C'_t*X^gamma).

For alpha>h(t), a strong induction on the integer height X absorbs
the last term into half the proposed C_alpha*X^alpha beyond a fixed
cutoff, and absorbs the first two terms and the finite base interval
into the other half by increasing C_alpha. Constants are uniform in the
finite distinct segment. Taking t up to log_3 2 approaches
h(log_3 2), approximately 0.949955527. This conditional observation
refines only the lower consumer; no upper estimate is obtained from it.
[[theory/g2_divergence/L14150_occupation_of_distinct_orbit_segments/_index|L14150 (tier 0) proves the bound at the exponent h(log_3 2) itself]],
with constant ten for every distinct segment and every X>=1. This exponent
is below 19/20.
