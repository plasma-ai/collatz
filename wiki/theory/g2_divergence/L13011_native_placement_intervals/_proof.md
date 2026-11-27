---
name: theory/g2_divergence/L13011_native_placement_intervals/_proof
title: "Proof of L13011"
desc: "Author-recorded proof of L13011, with finite coverage and remaining implications explicit."
tags: []
sources: []
created: 2026-10-30T13:50:00Z
updated: 2026-10-30T13:50:00Z
---

# Proof of L13011

***

The reduced denominator formula from L12988 gives the two displayed
leadings. Nonnative scaling by1247 cancels exactly gcd(V,1247); all other
changes are native. For q_k/2 replace e by e-1. At the terminal use that
cut's t and s_t, rather than the current ones.

The logarithm of each leading is a sum of positive multiples of
max(affine(k),0). It is convex, so a sublevel set is an interval. The same
holds for incoming, outgoing, auxiliary and terminal bodies simultaneously.
Since r=2^19/3^12<1, y_k=P_t q r^k decreases with k. With
M=10460594176,Q=10460353203,CS=300493331, the target conditions include

    X_t Q/(2M)<=y_k<=2X_t Q/M,
    y_k<=Q X_t^(15/16)/CS, y_k<X_t Q/(4CS).

The terminal value gives another upper bound on a multiple of r^k. These
also define intervals, hence so does their intersection with the leading
constraints. Integer endpoints are tested with exact powers, not rounded
logarithms. Support of the native ratio and target triple does not depend
on k, since their nonnative cores are fixed, but must still be available at
the selected cut.

## The unprepared family

L13010's qB has e=61,f=-48,V=11. For every t=105..148 let K_t be the largest
nonnegative integer with

    11^2*3^(2 max(12K_t-s_t+69,0))<=X_t^3.

The retained exact check gives7<=K_t<=9. For k>K_t the outgoing ternary
part alone exceeds the leading body. For k<=K_t the price is at least the
price at K_t, since r<1. At every one of the44 cuts the program verifies

    (P_t qB r^K_t CS/Q)^16>X_t^15.

This excludes all k>=0, regardless of how they might be acquired. Separate
value/price and leading tests would miss this disjointness. The argument
concerns this fixed family and window, not all variable preparations.

## A repaired placement

The acquired112 output of L13010 has e=44,f=-80,V=1 and real ratio to q0
about0.7015645939. Five native steps at113..117 followed by the target at123,
its complement at124 and recovery at125 pay through126. The independent
row-based replay checks all18 exchanges, actual support and every selected
terminal. The output at120 of the longer preparation has e=141,f=-138,V=1
and instead supports the earlier target at121 and full tail through124.
These are two valid witnesses, not optimality claims.

Within the pure-native interior family, keeping the earliest acquisition
cut for each exact original q_k is sufficient: earlier acquisition can
wait until any later cut where the row pays, and the next edge checks its
predecessor's terminal body. Intervening payment and freshness are not
required. This supplies an exact one-dimensional acquisition check for
this family only. The checker additionally confirms both formulas against
exact rational denominators in the stated finite placement grids.

No theorem here forces these intervals to be nonempty on an arbitrary
least divergent H2 source. The inequalities use acquired e,f,U,V and
q/kappa_t, for which the needed H2/leastness selection remains open.
