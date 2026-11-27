---
name: theory/g2_divergence/L13013_shallow_anchor_recurrence/_proof
title: "Proof of L13013"
desc: "Author-recorded proof of L13013, with finite coverage and remaining implications explicit."
tags: []
sources: []
created: 2026-10-30T13:50:00Z
updated: 2026-10-30T13:50:00Z
---

# Proof of L13013

***

Condition on the initial bits1^v0. Starts through v already satisfy the
anchor inequality. For each j>v the remaining event is decreasing in the
independent tail bits. Decreasing functions f,g on a finite product space
have nonnegative covariance: induct on the number of bits, using nonnegative
conditional covariances and the fact that both conditional means move in the
same direction on the last bit. Applying this to indicators and intersections
gives the finite product lower bound. Continuity from above gives its infinite
version. The omitted failure probabilities have finite sum and every factor
is positive, so the product is positive.

Let E mean infinitely many occurrences of this anchor. For every K, the
probability of some occurrence after K is at least the probability at0,
by stationarity. Taking their decreasing intersection gives Pr(E)>0.
E depends only on the bits after every K. It is independent of every finite
cylinder, and approximation by cylinders makes it independent of itself.
Thus Pr(E)=Pr(E)^2 and Pr(E)=1. No simulation or positive-density assertion
is needed.

A prefix ending in0 fixes all runs starting inside it. If its internal tests
pass, only starts j>=M can fail. Their failure probabilities are at most
p^(v+2j/3); summing the geometric series gives the stated conditional bound.

For a positive ordinary x, the identity on an odd step
T(x)+1=3(x+1)/2 identifies v2(x+1) with the initial odd-run length.
Both branches obey T(x)+1<=(3/2)(x+1), while v2(y+1)<=log_2(y+1).
Iteration gives the depth bound and the finite cutoff since log_2(3/2)<2/3.
When the input is parity bits rather than integer depths, testing a start j
may require bits through j+floor(v+2j/3). Thus an O(log x) window still
suffices, but its endpoint is not literally the bound on starts.

H2 retains the quantifiers exists V, for every K, exists k>=K satisfying
the anchor predicate. Finiteness of an individual test does not remove them.
Genericity under Bernoulli laws supplies no pointwise assertion about ordinary
sources: their countable set of parity sequences has measure zero for every
0<p<1. The positive-integer size bound has no unrestricted2-adic analogue.
These observations are limits of the inference, not an exclusion of full-H2
forcing by another argument.
