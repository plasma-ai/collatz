---
name: theory/models_computation/growing_burst_arithmetic/L8218_ceiling_moment_control
title: "L8218: The quadratic count on an infinite ceiling control"
desc: "L8218: The quadratic count on an infinite ceiling control."
tags: []
sources: []
id: "L8218"
statement: "Let p>q>=2 be coprime integers with q^25>p^21. Set r=p/q, R=p-q, y_0=1, y_(i+1)=ceil(p*y_i/q), w_i=y_i+1 and d_i=R-(q*y_(i+1)-p*y_i). For T>=4, L=floor(T/4), let Lambda_T be the integer kernel of the differences of the two streams w_i*d_i and d_i^2 at shifts1,...,L-1 on coordinates0,...,T. Put F(gamma)=sum gamma_i*((p^2-q^2)*w_i^2-2p*w_i*d_i+d_i^2). Then q^(2L) divides F(gamma). With K=(q-1)/R, D=max(R,q-1-R), C=p^2-q^2+2pD+D^2, one has |F(gamma)|<=C*(w_0+K)^2*sum |gamma_i|r^(2i). For every epsilon with0<epsilon<(log q)/2-(21/8)log r, and every sufficiently large T, Lambda_T contains a nonzero gamma with max|gamma_i|<=exp(((5/8)log r+epsilon)T), while every gamma satisfying that height bound has F(gamma)=0. Thus the quadratic conductor and this generic two-stream box count do not supply a nonzero source value, even for one infinite positive integer source."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-29T01:20:00Z"
updated: 2026-10-29T01:40:10Z
---

# L8218: The quadratic count on an infinite ceiling control

[[theory/models_computation/growing_burst_arithmetic/_index|..]]

[[theory/models_computation/growing_burst_arithmetic/L8218_ceiling_moment_control/_proof|_proof]]: Exact closure, source bound and the two-stream counting exponent.

***

Let p>q>=2 be coprime integers with q^25>p^21. Set r=p/q, R=p-q, y_0=1, y_(i+1)=ceil(p*y_i/q), w_i=y_i+1 and d_i=R-(q*y_(i+1)-p*y_i). For T>=4, L=floor(T/4), let Lambda_T be the integer kernel of the differences of the two streams w_i*d_i and d_i^2 at shifts1,...,L-1 on coordinates0,...,T. Put F(gamma)=sum gamma_i*((p^2-q^2)*w_i^2-2p*w_i*d_i+d_i^2). Then q^(2L) divides F(gamma). With K=(q-1)/R, D=max(R,q-1-R), C=p^2-q^2+2pD+D^2, one has |F(gamma)|<=C*(w_0+K)^2*sum |gamma_i|r^(2i). For every epsilon with0<epsilon<(log q)/2-(21/8)log r, and every sufficiently large T, Lambda_T contains a nonzero gamma with max|gamma_i|<=exp(((5/8)log r+epsilon)T), while every gamma satisfying that height bound has F(gamma)=0. Thus the quadratic conductor and this generic two-stream box count do not supply a nonzero source value, even for one infinite positive integer source.

Author-recorded, tier0. The [[theory/models_computation/growing_burst_arithmetic/L8218_ceiling_moment_control/_proof|complete argument]] has no independent review or Lean warrant.

## How to verify

Read the proof and run the [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/alphabet_and_moments/evidence/_index|exact finite evidence]]. Finite checks do not establish an asymptotic result.

## Roadmap

The stated result is complete at author standing. The [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/alphabet_and_moments/_index|source-price sketch]] retains the open fixed-source estimate.
