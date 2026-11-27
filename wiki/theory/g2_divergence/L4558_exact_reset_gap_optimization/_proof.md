---
name: theory/g2_divergence/L4558_exact_reset_gap_optimization/_proof
title: "Proof of L4558"
desc: "Exact argument and scope of L4558."
tags: []
sources: []
created: 2026-10-26T21:05:28Z
updated: 2026-10-26T21:05:28Z
---

# Proof of L4558

***

For a fixed actual pair on a window reindexed to start at zero, write its relative
multiplier ratio as R_s=P_y(s)/P_x(s), with R_0=1, and set

~~~text
p_s=R_s(x_s+1)>0,  q_s=y_s+1>0.
~~~


Every positive one-point reset slope c at the beginning gives exactly

~~~text
delta_s=q_s-c p_s.                                  (12)
~~~


The least possible absolute gap ceiling on this finite list is

~~~text
M_0=max_(i,j) (q_i p_j-q_j p_i)/(p_i+p_j).            (13)
~~~


This follows by intersecting the intervals
[(q_i-M)/p_i,(q_i+M)/p_i]; every lower endpoint must be no larger
than every upper endpoint. If the initial gap must be at most gamma with gamma<q_0,
add c>=c_min=(q_0-gamma)/p_0. The exact least ceiling then becomes

~~~text
max(M_0, max_i(c_min p_i-q_i)).                      (14)
~~~


There is also an exact finite algorithm for the more relevant ratio

~~~text
R(c)=max_s |q_s-c p_s| / min_(s: q_s-c p_s != 0)
                                  |q_s-c p_s|.      (15)
~~~


If all gaps vanish, set R(c)=1. On each interval cut out by roots of
the individual gaps and intersections of two absolute gaps, the
numerator and denominator in (15) are fixed affine functions with
fixed signs. Their ratio is monotone or constant. Thus its infimum
on c>=c_min is attained at one of

~~~text
c_min, q_i/p_i,
(q_i-q_j)/(p_i-p_j) when p_i!=p_j,
(q_i+q_j)/(p_i+p_j),
~~~


or is the limit max p_i/min p_i as c tends to infinity. Discard
candidates below c_min. Exact zero gaps are omitted only at their
own candidate point, not throughout a neighborhood. This handles
the downward discontinuities at an allowed zero gap. Clearing one
common denominator lets all inner-loop comparisons use integers.
The construction is a finite original-pair optimization, not an
existence theorem for a good pair or cofinal windows.

The statement restricts c_min to be positive. For the unconstrained minimax calculation, all q_i/p_i are positive; an optimum can be chosen between their least and greatest values, so restricting to positive slopes does not change M_0. On an unbounded final cell, the ratio tends to max p_i/min p_i. At a finite root of a gap, the one-sided ratio tends to infinity unless all gaps vanish; at that exceptional point its assigned value is one. Therefore no omitted one-sided boundary value lowers the asserted infimum.


## Scope and controls

This is a finite real-algebraic optimization, applicable independently of Collatz. Only the selection of its p_i,q_i uses the literal ternary pair. It can optimize a bad pair and cannot manufacture an original smaller divergent-H2 source.
