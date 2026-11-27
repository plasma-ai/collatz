---
name: theory/g2_divergence/L13014_modular_recovery_slice_count/_proof
title: "Proof of L13014"
desc: "Author-recorded proof of L13014, with finite coverage and remaining implications explicit."
tags: []
sources: []
created: 2026-10-30T13:50:00Z
updated: 2026-10-30T13:50:00Z
---

# Proof of L13014

***

The lower value bound gives u>=dX/(2zP). Since X>=4z,

    v=(uP-d)/Q >= (dX/(2z)-d)/Q >= dX/(4zQ).

Consequently zuv>=d^2 X^2/(8zPQ). Comparing with the power price gives
PQ>=d^2 X^(17/16)/(8z).

Coprimality puts all solutions in the single residue class
u=d P^(-1) modulo Q. The u-window has length3dX/(2zP), so it contains at
most1+3dX/(2zPQ) representatives. Substituting the product lower bound gives
the second count. If X>12^16 that bound is strictly below2, hence the integer
count is at most1. The product bound, and therefore the sharpened count,
uses existence of at least one priced solution in the slice.

The constant term1 cannot be replaced by the fractional window length without
another hypothesis. An exact positive example is

    X=2^96, P=3^12, Q=2^19, d=7153,
    z=7153*2^96/531441, u=v=1.

It satisfies the exact power price and value conditions, d divides the reduced
numerator of z, and the selected residue is exactly1. The relative-window
bound is only3/114448. This is an arithmetic interface example, not an
acquired row on the fixed source of another claim.

The finite checker covers3040 parameter slices with116 priced solutions and
this exact thin-window example. Its checks are diagnostics for the written
quantified proof, not a substitute for it. Neither the divisor nor the native
powers nor z is sampled independently in source exchange; a sum of window
fractions without a distribution premise is not a bound for joint acquisition.
