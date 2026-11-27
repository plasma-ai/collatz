---
name: theory/g2_divergence/L4567_closed_return_completion_charge/_proof
title: Closed pole returns cancel the signed completion charge — proof
desc: Complete author-recorded argument with its exact ordinary-source scope.
tags: []
sources: []
created: '2026-10-27T03:43:21Z'
updated: '2026-10-27T03:43:21Z'
---

# Closed pole returns cancel the signed completion charge — proof

***

Write z_x=x+1, z_y=y+1. The literal parity bits epsilon,tau give

    z_x'=(3^epsilon*z_x+1-epsilon)/2,
    z_y'=(3^tau*z_y+1-tau)/2.

Dividing by each ORIGINAL multiplier proves

    Delta K_x=(1-epsilon)/P_x,
    Delta F=(1-tau)/P_y-c*(1-epsilon)/P_x.

Both terms are nonnegative before the subtraction. The triangle inequality
and telescoping give the displayed total-variation bound. No parity is chosen
freely here. Equivalently, propagate a=c*P_y/P_x and
delta=z_y-a*z_x. Their actual affine recursion is

    a'=3^(tau-epsilon)*a,
    delta'=[3^tau*delta+(1-tau)-a'*(1-epsilon)]/2,
    F=delta/P_y.

For the pole P(x)=(17x-15)/32, z_y=(17/32)*z_x.
[[theory/g2_divergence/pole_excursions/L4605_closed_excursion_depth_obstruction/_index|L4605 supplies the closed words U_r,Z_r, equal endpoint counts, their common-one ramp, and arbitrarily large literal ordinary realizers]].
The ramps have equal counts; the closed words return to the same pole with
equal counts. Hence P_x=P_y and F=0 at both excursion endpoints. The first
pair in U_r,Z_r is input one/output zero, so Delta F=1/P_y>0 there.
The total variation is therefore positive although the signed sum is zero.

For fixed r, the ramp and both complete words are fixed. All increments
depend only on their parity prefixes, not on the chosen integer realizer.
L4605's power-of-two input completions provide arbitrarily large n while
preserving D(T^R(n))=15 and the output burst of length6r, giving its lower
bound18r-2. Thus the fixed positive variation divided by n+1 tends to zero.
The input completions converge; convergence of every companion in this
all-parameter family is neither used nor asserted.

This rules out the stated local toll. Absolute variation remains a possible
instrument only with a new lower bound on one prescribed infinite source.
The written argument supplies no such bound.

For a common odd step under odd multiplier q and additive constant b,
the shifted recurrence acquires eta=(b+2-q)/2. Its gap update contains
eta*(1-a). The unchanged zero-pole formula has residual -1/2 at
x=3,y=1,a=1/2 for both 3x-1 and 5x+1, and zero for 3x+1.
This charge calculation is not a cousin-map convergence argument.
