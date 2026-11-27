---
name: theory/g2_divergence/L4578_coherent_moment_occupancy_reduction/_proof
title: "Proof: A growing-moment sufficient condition for phase occupancy"
desc: "A centered moment of order comparable to the clock span controls every short-window maximum and pays all logarithmic phase sectors."
tags: []
sources: []
created: 2026-10-28T11:54:18Z
updated: 2026-10-28T11:54:18Z
---

# Proof: A growing-moment sufficient condition for phase occupancy

***

## A peak bound from a centered moment

For any period-one indicator f, the moving average h_w has
Lipschitz constant at most 1/w. If its maximum is mu+a, then on
the circle it is at least mu+a-|t-t0|/w within distance wa of a
maximizer. Since 0<=a<=1 and w<=1/2, this entire triangle fits.
Therefore for every even p>=2,

    integral_0^1 |h_w-mu|^p >= 2w a^(p+1)/(p+1).

The hypothesis gives

    a^(p+1) <= (p+1)/(2U) * 2^M * 16^(-p)
              <= (1/2)8^(-p).

Thus a<=4^(1/(p+1))/8<=5/32, using p>=6 and (5/4)^7>4.

## Coherent period law and sector weights

The conditional digit law of L9433 extends from three to six layers.
Remove the common lowest power of three from the frequencies. The
lowest occupied plateau has one row or two rows of ratio two.
Conditional on 3y mod 1, the probability of its required parity is
at most 2/3; higher rows depend only on this future coordinate.
Iterating the conditioning through six layers gives

    mu <= (2/3)^6=64/729.

The actual offsets are coherent. The conclusion does not use the
arbitrary-affine 239/729 estimate. Consequently every moving average
is bounded by beta_*=64/729+5/32=5693/23328<1/4.

In u=2^M y, every interval of length U has mass at most beta_* U.
Tiling and integration by parts give, on [a,b],

    integral_a^b f(u/2^M)du/u <= beta_* log(b/a)+U/a.

There are at most M+1 clock sectors. Their left u-endpoints are
at least H. Divide by log 3 and sum to obtain

    phase mass <= beta_*+(M+1)U/(H log 3)
               <= beta_*+1/10<2/5.

## Exact scope of the remaining arithmetic input

A polynomial U(M) satisfying the hypothesis with p comparable to M
would give logarithmic refinement h, uniformly for H=3^h R, R>=1.
A stated affordable rotation-separation budget is another possible
cost model. A full-period U=2^M does not give that improvement.
Small spans not meeting p+1<=2^(M-1) can use the held full-period
estimate. Translated supports preserve phase measure; a monotone
common budget over spans at most M would cover every character.

The needed uniform moment estimate is open. The real phase statement
does not select an original primitive form with nonzero evaluation,
and all original source, coefficient and content charges remain.
