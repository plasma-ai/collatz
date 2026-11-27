---
name: theory/models_computation/tao_power_rate/L1163_column_cancellation_countermodel/height_norms
title: Why an unrestricted height norm does not contract
desc: Arbitrarily high starting heights reproduce a cold block even at core one; a linear height tilt alone loses its gain by Jensen.
tags: []
sources: []
created: '2026-10-24T15:42:17Z'
updated: '2026-10-24T15:42:17Z'
---

# Why an unrestricted height norm does not contract

***

Consider a fixed number `L` of successive coefficient transitions
at original conductor `N`, acting on all absolutely summable height
sequences. A step is geometric convolution followed by multiplication
by `e(-3^(j-1)2^(-A)/3^N)`. Its unrestricted `ell^1` norm is at most
one. There is no uniform fixed-block strict contraction as `N` grows.

For a precise witness, take

    k=floor(N log_2(3)/2),       H=2*3^(N-1)-k,

and start with unit mass at height `H`. Euler's theorem gives
`2^(-H)=2^k mod 3^N`. On words with additional total height `A_L<=k`,
the total block phase has an ordinary positive representative at most

    L 3^(L-1)2^k/3^N=O_L(3^(-N/2)).

The complementary probability is exponentially small in `N` for fixed
`L`. Hence the real part of the total output tends to one. Its `ell^1`
norm is at least that real part and at most one, so the block norm tends
to one.

The starting height is exponentially large in `N`. This is an
unrestricted-norm counterexample, not a counterexample for the original
walk started at height zero, or for a norm keeping reachable heights
and their actual probabilities. No inference about a complete compatible
trajectory is made by choosing different extremal columns of operators.

A linear height tilt after discarding phases gives only

    sum_A exp(-sA)|c_n(A)|<=g(s)^n,
    g(s)=E exp(-s a)=1/(2exp(s)-1).

Returning to heights near their mean `2n` costs `exp(2sn)`.
Jensen gives `exp(2s)g(s)>=1` for every real `s` for which the moment
exists. This particular estimate has no exponential saving. A repair
must retain phase cancellation or a further property of actual inputs;
the statement does not exclude other weighted norms.
