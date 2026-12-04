---
name: theory/g2_divergence/L4587_paid_three_cluster_clock_bound/_proof
title: "Proof: Paid actual-clock bounds for three near-return clusters"
desc: "A complete two-torus digit law and paid quadratic drift give all-offset six-digit bounds for three short clusters."
tags: []
sources: []
created: 2026-10-28T17:42:27Z
updated: 2026-10-28T17:42:27Z
---

# Proof: Paid actual-clock bounds for three near-return clusters

***

Let nonempty A0,A1,A2 be subsets of {0,...,ell}, with 0 in A0, and let

    S=A0 union (d+A1) union (2d+A2),  d>ell,
    alpha=3^k/2^d=1+delta,          delta>0,
    L=3*2^ell,
    J1=2184 L |A1|, J2=2184 L |A2|.

Assume

    delta (J1+J2) <= 1/1000.

Put V=ceil(20/delta), U=L V and

    beta3=(7/9)^6+1/20+45/1000
         =33627179/106288200 < 1/3.

Then on every actual clock sector and every real interval of length U,
the six-digit common-zero event for S has mean at most beta3. In particular,
with r=|S| and H>=20 r U, its phase occupancy is below 2/5. This theorem
does not cover arbitrary support or construct a source certificate.

## Exact carrier, including its offsets

Write rho=log_3 2, epsilon=log_3 alpha, and u=L v. On a fixed sector the
row jd+i, for j=0,1,2, has frequency

    alpha^j m_(j,i),
    m_(j,i)=L*3^ceil(i rho-theta-j epsilon)/2^i.

The price forces delta<1/1000, hence 2epsilon<1. Every m_(j,i) is an
integer: an exponent of -1 is paid by the 3 in L. It is positive and
at most 3L. Within a cluster its 3-adic groups have at most two members,
and a two-member group has ratio two. These facts follow from 2rho>1.

Let c_6 be the six-digit parity code and put

    F_j(t)=XOR_(i in A_j) c_6(m_(j,i)t).

The actual event is exactly

    F_0(v) XOR F_1((1+delta)v) XOR F_2((1+delta)^2 v)=0.

Each F_j is periodic with period one; F_1,F_2 have at most J1,J2
discontinuities per period. The bound uses at most 728 jumps per c_6
period and m_(j,i)<=3L. There is no discarded offset state.

## Complete two-torus digit law

For arbitrary real beta1,beta2 define

    C(psi)=integral_0^1 1_{F_0(t) XOR F_1(t+psi+beta1)
                              XOR F_2(t+2psi+beta2)=0} dt.

The full torus mean of C is at most (7/9)^6, uniformly in these offsets.

To prove this, remove the largest common power of three from all m's.
Multiplication of both torus coordinates by that power preserves Haar
measure. At least one cluster now has a lowest group not divisible by
three. Conditional on the future point (3t,3psi) mod1, the nine preimages
are indexed by a,b in F_3. Higher 3-adic groups are fixed. In an active
lowest group, the single-row digit sign is a nonconstant function of
a+j b with one exceptional residue. For a two-row group the two
frequencies are m,2m and share the same shifted argument. The two
identities in [[theory/g2_divergence/L9433_ternary_refinement_character_law/_proof|L9433]] imply that their product is again nonconstant with
one exceptional residue, up to an overall sign. Independent offsets
inside this pair are neither introduced nor permitted.

Thus the new bit, up to a fixed sign, is the parity of one affine line
in each of a nonempty subset of the directions j=0,1,2. Those directions
are distinct modulo three. For one line either parity has at most six
of the nine preimages. Two nonparallel lines have odd-incidence count
four, so either parity has at most five. Three lines either concur,
giving odd-incidence count seven, or have three distinct intersection
points, giving odd-incidence count three. The maximum is seven in
either case. These counts include every relative affine offset.

The conditional probability of any required bit is therefore at most
7/9. Tripling the two coordinates multiplies the offsets by three and
preserves the form of every cluster. Iterating over six digits proves
the stated torus bound. Higher groups contribute future-dependent
targets and do not invalidate this conditioning.

The retained exact evidence enumerates all 3,9,27 affine-line arrangements for
one, two, three directions, giving maxima 6,5,7 exactly.

## Actual-window comparison

Fix any starting v=x and write psi=delta(v-x). Absorb the possibly huge
initial phases into

    beta1=delta*x,
    beta2=(2delta+delta^2)*x.

Only the last cluster has a residual nonlinear displacement, namely
delta^2(v-x). First remove that displacement. Let a=1+2delta. Across
the length-V interval the possible jump crossings of F_2 number at most

    J2*((a+delta^2)V+2).

Each disagreement interval has length at most delta^2 V/a. After
division by V the error is at most

    J2 delta^2 V * (1+delta^2/a+2/(aV))
        <= 2 J2 delta^2 V.

Here 0<delta<=1, a=1+2delta and V>=20 give
delta^2/a<=1/3 and 2/(aV)<=1/10. This estimates the complete jump set,
including interval endpoints, rather than replacing the offset by zero.

For the remaining linear carrier, split into V unit intervals and freeze
psi only within each interval. The change costs at most

    (J1+2J2) delta

in average. Translation of the cluster codes also shows that C is
(J1+2J2)-Lipschitz. Replacing the frozen samples by their beat integrals
costs a further (J1+2J2)delta/2. Since C is period one, takes values in
[0,1], and has full mean at most (7/9)^6, averaging over delta V>=20
costs at most 1/20 above that mean. Consequently the actual mean is at most

    (7/9)^6+1/20+(3/2)(J1+2J2)delta+2J2 delta^2 V.

As V=ceil(20/delta), delta^2 V<=20delta+delta^2<=21delta. The final
two errors are at most

    delta*((3/2)J1+45J2)
       <=45 delta(J1+J2)<=45/1000.

This proves the all-offset window bound. [[theory/g2_divergence/L4582_finite_fourier_phase_occupancy_criterion/_proof|L4582's logarithmic integration]]
over at most r sectors then gives phase mass

    <= beta3+r U/(H log3) < beta3+1/20 <2/5.

## First tests and the boundary of the extension

The exact price fixture uses ell=0, all A_j={0},
d=16785921,k=10590737. Exact integer exponentiation verifies the price
inequality. Its values are

    J1=J2=6552,
    V=382405366, U=1147216098,
    h=23, H=3^23=94143178827,
    beta3+3U/H=738364837457/2092070640600 <2/5.

The theorem, not a traversal of this huge interval, proves its all-offset
assertion. The test retains every exact price and rechecks the inequality.

The dense support {0,...,8} is a separate finite calibration, not an
instance of this near-return hypothesis at a cheap cluster width. Its
all-sector, all-offset U=9 maximum is 41699/1594323, retained in
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/quantitative_banks/coherent_occupancy/resonance_components|the direct-window calibration]]
and recomputed by that account's evidence entry point.
No several-cluster coverage theorem for that growing dense family follows.

A direct extension of the one-layer argument to six arbitrary cluster
directions fails. At j=0,...,5 with zero affine shifts, the directions
j and j+3 coincide modulo three; their bits cancel. On the nine
preimages the parity is identically zero. This is an exact failure of a
uniform one-layer contraction in that model, not an actual-clock
counterexample or a prohibition on longer carry blocks. A four-direction
model has the separate L4581 bound. Any all-support repair must retain
the several-layer carry dependence or another arithmetic restriction.

## What this changes in the whole sketch

The paid occurrence link Q extends from two near-return clusters to
three. Complete content, the original seed height and nonvanishing do
not enter this occurrence estimate and remain obligations in S2.
The ternary plateau property is consumed explicitly. It cannot be
carried to multiplier five by retaining the same constants and proof.
