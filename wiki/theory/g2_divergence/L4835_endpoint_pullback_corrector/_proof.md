---
name: theory/g2_divergence/L4835_endpoint_pullback_corrector/_proof
title: "Proof of L4835"
desc: "Author proof of L4835: Affine successor equations give a signed endpoint cocycle and integer carry coordinates; distinct positive ternary histories have finite real pullbacks at each fixed time."
tags: []
sources: []
created: 2026-10-27T23:19:21Z
updated: 2026-10-27T23:19:21Z
---

# Proof of L4835

Write kappa_t=a^(x_t mod 2)/2. Composition of the original affine branches gives

    2^(N-t)x_N=a^m x_t+c sum_(j<m)a^(m-1-j)2^q_j.

Dividing by a^m gives the claimed R_N(t). Comparing at adjacent times gives the two recurrences. For t<=M<=N, split the sum to obtain

    R_N(t)=R_M(t)+[2^(M-t)/a^(o_M-o_t)]R_N(M).

The sign is c when the interval has an odd step and zero otherwise. Multiplication by a^o_N leaves integer terms, each divisible by a^o_t, because j+1<=o_N-o_t. The carry identity follows by rearrangement. These conclusions are not valid for an arbitrary tape with independently declared successors: at x_0=101,x_1=145 the endpoint pullback is -13/3, whereas its one-bit odd-word expression is 1/3.

For the infinite sum, odd denominators are 2-adic units and successive odd positions tend to infinity. Its tail after time N has valuation at least N. The finite affine identity is

    n+sum_(odd t<N)c 2^t/a^(o_t+1)=2^N x_N/a^o_N,

which is zero modulo 2^N because x_N is an integer. Passing to the 2-adic limit gives n+S_2=0. This uses positive integer integrality at every cut, not a freely varying lift.

For the ternary positive history, the exact multiplicative form is

    sigma_t=n product_(odd j<t)(1+1/(3x_j)).

L4833 gives sum_j 1/x_j<infinity under distinctness. Since log(1+z)<=z for z>=0, this product has a finite positive limit. The finite pullback becomes

    R_N(t)=gamma_t(sigma_N-sigma_t).

This proves the asserted monotone limit for every fixed t. A distinct positive integer sequence that is an orbit tends to infinity: otherwise it visits a finite set infinitely often and repeats a state. Consequently

    gamma_t/gamma_s=(x_t/x_s)(sigma_s/sigma_t) -> 0.

In particular

    o_s-o_t >= (s-t)log_3 2+log_3(x_s/x_t)-log_3(sigma_infinity/n).

This provides no positive uniform drift margin. The exact source charge over [A,B) is sum_(odd t in [A,B))log(1+1/(3x_t)); its total is finite, but no comparison with the conditional-density payment has been proved.

For contrast, a positive ternary cycle of length h with k odd steps has (2^h-3^k)x=B>0. Its repeated pullback diverges because 2^h>3^k. For c=-1 the sign reverses and positive signed cycles remain permitted. The identity and the distinctness hypothesis, not a sign-insensitive convergence assertion, govern the scope.
