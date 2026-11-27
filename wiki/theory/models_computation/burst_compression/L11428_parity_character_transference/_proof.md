---
name: theory/models_computation/burst_compression/L11428_parity_character_transference/_proof
title: "Parity-character transference: proof"
desc: "A Gaussian Poisson-summation argument for one specified parity class."
tags: []
sources: []
created: "2026-10-29T03:00:00Z"
updated: 2026-10-29T03:01:43Z
---

# Parity-character transference: proof

***

Work in the d-dimensional real span of Lambda, a Euclidean lattice of positive rank d, and let
phi:Lambda->Z/2 be nonzero. There is a vector t with

    <t,x> = phi(x)/2 modulo Z,  x in Lambda.

Its class t+Lambda* is well defined. Put

    r=min{||x||:x in Lambda, phi(x)=1},
    delta=min{||y||:y in t+Lambda*}.

Both minima exist and are positive. Every such pair has a half-integral
nonintegral pairing, so r delta>=1/2.

For the other direction, use rho_s(S)=sum_(x in S) exp(-pi||x||^2/s^2).
Poisson summation gives

    rho_s(odd)/rho_s(Lambda)
       = (1-rho_(1/s)(t+Lambda*)/rho_(1/s)(Lambda*))/2.       (G1)

Two elementary consequences of the same formula are

    rho_u(b+Lambda)<=rho_u(Lambda),
    rho_(sqrt(2)u)(Lambda)<=2^(d/2)rho_u(Lambda).             (G2)

The first follows by the triangle inequality on the Fourier phases; the
second follows by scaling Poisson's formula and monotonicity of rho.
All sums converge absolutely. Removing half the Gaussian exponent gives

    rho_s(odd)/rho_s(Lambda)
       <=2^(d/2) exp(-pi r^2/(2s^2)),
    rho_(1/s)(t+Lambda*)/rho_(1/s)(Lambda*)
       <=2^(d/2) exp(-pi s^2 delta^2/2).                    (G3)

Choose s^2=pi r^2/((d+4)log 2). The first bound is 1/4, so (G1) makes
the dual ratio at least 1/2. The second then yields

    r delta <= (log 2/pi)sqrt((d+2)(d+4)) < d.

This proves (CT), without a heuristic on lattice shape or any full-span
bound. No novelty claim is made for the general lattice inequality.


The logarithm is natural. This is an author-recorded proof using Gaussian Poisson summation, not an independent verification. No novelty claim is made for the general lattice inequality. The argument is independent of the sign and multiplier of a dynamical map; it excludes no control cycle.
