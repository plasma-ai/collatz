---
name: theory/models_computation/growing_burst_arithmetic/L8199_native_two_functional_consumer/_proof
title: "Proof of L8199"
desc: "The native two-functional consumer at its stated scope."
tags: []
sources: []
created: "2026-10-28T00:00:00Z"
updated: "2026-10-28T00:00:00Z"
---

# Proof of L8199

***

The two chart recurrences are

    2Y_(j+1)=3Y_j+d_j,       g_(j+1)=3g_j-2d_j.

For a in K, the digit contribution cancels at every row k from b
through M-1. Thus the g evaluation multiplies by 3 at each step,
proving sum a_i g_(M-i)=3^L Gamma(a). Positivity gives

    3^L |Gamma(a)| <= sum_i |a_i|g_(M-i)
      <= (R_N/mu_N)(3/2)^L sum_i |a_i|Y_(b-i).

Division proves the normalized price inequality. This finite inequality
also holds for positive real trajectories with the same digit update;
it does not by itself supply an upper price.

Let E be the rational digit-row span. If the joint image has rank at
most one, some rational (alpha,beta)!=(0,0) annihilates it. Since the
integer kernel spans E's rational orthogonal complement, there is a
polynomial H of degree at most L-1 with

    alpha g_j+beta Y_j=H(S)d_j,       1<=j<=N+1,

where S denotes forward shift. Apply (S-3)(2S-3), using the two
recurrences, for j=1,...,N-1. The result is Phi(S)d_j=0, where

    Phi(X)=(2X^2-9X+9)H(X)+(4alpha-beta)X+3beta-6alpha.

This polynomial is nonzero. If H!=0, its quadratic product has degree
at least two and cannot cancel the remaining linear polynomial. If
H=0, vanishing of both remaining coefficients forces alpha=beta=0.
Its degree is at most L+1.

Let its first and last nonzero exponents be a and a+d. The local
recurrence occupies

    [1+a,N-1+a+d],     1<=1+a<=L+2-d,     d<=L+1.

L8196 applies with N replaced by N-1 and L by L+1. Adjacent scales
therefore glue whenever

    N_t>=L_(t+1)+2,       N_(t+1)>=L_t+2.

The stated aspect and scale spacing ensure these inequalities for all
sufficiently large t. The resulting fixed eventual recurrence gives
eventual cyclicity by L8197. This eliminates the exceptional rank
alternative without bounding recurrence coefficients.

If instead the joint image has rank two, Gamma is nonzero on the
rational subspace K_Q intersect ker(s). Choose such a rational vector
and clear its denominators to obtain the asserted integer vector.
This proof bounds neither its coefficients nor its bill.

For the conditional application, a noncyclic orbit has distinct states
and tends to infinity. A bounded set of positive integers cannot be
visited infinitely often without repetition. L6000 gives

    n_0<=C_j<=C_*:=n_0 exp(K_0/3),
    K_0=8/(1-2^(-1/40)).

Indeed C_j=n_0 product_(h<j,epsilon_h=1)(1+1/(3n_h)); use
log(1+x)<=x and L6000's distinct-prefix reciprocal sum. It follows
that R_N<=C_*/n_0, while mu_N tends to infinity as L tends to infinity.
Every normalized Gamma-nonzero price therefore tends to infinity.
Under the explicitly assumed assertion L8200, its price alternative
fails on all sufficiently large selected scales. Their joint ranks
are at most one, and the preceding gluing conclusion makes the orbit
cyclic, a contradiction.

L8200 is an open hypothesis in this last implication. This proof does
not assert it. A source-zero useful row is one algebraic construction
for its price alternative, not a required restriction on that
alternative. All integer rows retain the original bank and positive
bill of L8197. Gamma is an auxiliary evaluation, not primitive content
or extra conductor precision.
