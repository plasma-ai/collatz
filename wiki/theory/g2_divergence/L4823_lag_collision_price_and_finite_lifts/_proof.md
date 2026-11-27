---
name: theory/g2_divergence/L4823_lag_collision_price_and_finite_lifts/_proof
title: "Proof of L4823"
desc: "Author proof of L4823: An exact fourth-moment lower bound and finite-cylinder lift lemma distinguish a necessary collision price from a fixed-source supplier."
tags: []
sources: []
created: 2026-10-27T19:11:37Z
updated: 2026-10-27T19:11:37Z
---

# Proof of L4823

***

All integrals below use normalized Haar measure. Time orthogonality gives integral X=N for X=|F_N|^2, even when spatial states repeat. Parseval applied to |F_N|^2 gives

    E_N=N^2+2 sum_(h>0,delta)a(h,delta)^2
       =2N^2-N+4P_N.

For lambda>0, Cauchy-Schwarz applied to sqrt(X/(1+lambda X)) and sqrt(X(1+lambda X)) yields

    N^2 <= (integral X/(1+lambda X)) (N+lambda E_N).

Integrating the resulting lower bound from lambda=0 to 1 proves

    M_N >= (N^2/E_N)log(1+E_N/N).

All integrands are nonnegative, so exchanging the integrals is justified. Since E_N>=N^2, the inequality M_N<=C implies E_N>=N^2 log(1+N)/C. Substitution into the exact energy identity gives the claimed price for P_N. If P_N=0, the bound is N log(2N)/(2N-1), strictly above log(2N)/2 for N>=2.

This is not a mass upper bound. For N>=4 let A be N^2/2 with probability 2/N and zero otherwise. Let B be N(N-1) with probability 1/(2N-3) and N/2 otherwise. Both are between zero and N^2, have mean N and second moment N^3/2. Nevertheless E log(1+A) tends to zero, whereas E log(1+B)>=(1-1/(2N-3))log(1+N/2) tends to infinity. These distributions are controls on a moment-only inference, not orbit counterexamples.

## Finite parity lifts

Write T_(a,c)(x)=x/2 for even x and (ax+c)/2 for odd x. Let o_t count odd steps before t in the common word. Direct induction, including the terminal state t=M, gives

    x_t(r+2^M m)=x_t(r)+a^(o_t)2^(M-t)m, 0<=t<=M.

For h>=1 and 0<=t<u with u+h<=N-1, equality of two lag displacements is affine in m. Its coefficient is

    2^(M-u-h) [2^(u-t)a^(o_t)(a^A-2^h)
                         -a^(o_u)(a^(A')-2^h)],
    A=o_(t+h)-o_t, A'=o_(u+h)-o_u.

The bracket is odd: its first term is even and its second term is odd. Therefore the coefficient is nonzero. Each triple (h,t,u) excludes at most one positive integer m. There are sum_(h=1)^(N-1)binom(N-h,2)=binom(N,3) such triples. Every other lift has P_N=0.

If a satisfiable property depends only on this fixed finite parity word, it cannot imply a fixed numerical mass cap smaller than N log(2N)/(2N-1) for every realizing seed. Exact depths require enough additional terminal bits to end every odd run being measured; a truncated terminal run does not determine its full valuation.

## Why the fixed-source quantifiers remain

Every positive lift satisfies n_m>=2^M>=2^N, while Jensen gives

    M_N(n_m)<=log(1+N)<=log(1+log_2 n_m).

This is compatible with a permanent source charge of that size. For one fixed n, its lift parameter floor(n/2^M) is zero once M>=bit_length(n). The generic statement about m>=1 then concerns other seeds. A full-pd test may have a finite horizon depending on the state's height, but that does not make it one uniformly fixed finite-word predicate across all unbounded lifts.

The retained eight lifts are exact completed sources with preperiods 6795, 6788, 6519, 7166, 7840, 7156, 7700 and 8702, each of period two. Their original length-1024 prefixes have P_N=0. At later cuts of each same source, its periodic tail supplies at least binom(N-K-2,2) equal-displacement pairs at lag two when N>=K+2. Thus the finite-cut lack of coincidences does not persist cofinally. This conclusion needs no replacement source or independent phase averaging.
