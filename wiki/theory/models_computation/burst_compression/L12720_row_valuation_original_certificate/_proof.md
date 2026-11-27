---
name: theory/models_computation/burst_compression/L12720_row_valuation_original_certificate/_proof
title: "A row-specific original determinant certificate \u2014 argument"
desc: "Actual coordinate valuations give a sufficient leading-term test for the complete original determinant."
tags: []
sources: []
created: 2026-10-29T19:15:00Z
updated: 2026-10-29T19:15:00Z
---

# A row-specific original determinant certificate — argument

***

Use the [statement](_index.md) and [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/joint_boundaries/conventions|the literal fixed-word profile conventions]].

Write tau=q^(8n)z, Lambda_i(U)=sum_k U_k Y^Phi(i-k), and use
the actual rational partial sums in P and Q. Expanding F_2 Q-P and
using Lambda_i=0 for 1<=i<=n gives, up to sign,

    det((P,Q)(R(q)),(P,Q)(S(q)))
       =sum_(k>=k_0, i>=n+1) tau^k c_i Delta_(k,i)(q),
    Delta_(k,i)=R_k Lambda_i(S)-S_k Lambda_i(R).

This follows directly by writing each remaining series index as 8n+i-k;
no original scalar or prefix term is discarded. The inner series converges
two-adically. For delta>=0 the binary increment law gives

    Phi(n+1+delta-k)>=Phi(n+1-k)-(n-1)delta,
    v2(c_(n+1+delta))-v2(c_(n+1))=(24n+7)delta.

The first inequality uses n+1-k>=1-n and each next binary increment
being nonnegative. Consequently the term at (k,n+1+delta) has valuation
at least

    v2(c_(n+1))+v_tau k+a_k+h+(21n+10)delta.

At (k_0,n+1) its exact valuation is v2(c_(n+1))+v_tau k_0+d.
The two strict inequalities in the statement exclude all other k at
delta=0 and all delta>=1. A unique term of smallest valuation cannot
cancel, which proves the formula.

For the two Gaussian rows on the local word 0^(n-1)1^(2n), all nonzero
coordinate valuations are at least 3n^2, h=3n^2, k_0=0 and d=6n^2.
The competing bounds are at least 6n^2+24n+7 and 6n^2+21n+10.
Thus the test succeeds at every n for that family, including the
coarse-window counterexample. No existence of such a pair for an arbitrary
word is asserted. Row-specific bounds need not transfer unchanged to an
arbitrary integral basis.
