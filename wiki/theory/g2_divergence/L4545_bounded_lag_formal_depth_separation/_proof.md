---
name: theory/g2_divergence/L4545_bounded_lag_formal_depth_separation/_proof
title: "Bounded formal lag does not transfer shallow full envelopes \u2014 argument"
desc: "Two explicit formal tapes have bounded count difference and positive exponential multipliers, but opposite full depth-envelope behavior."
tags: []
sources: []
created: 2026-10-27T20:40:00Z
updated: 2026-10-27T20:40:00Z
---

# Bounded formal lag does not transfer shallow full envelopes — argument

***

The statement is [[theory/g2_divergence/L4545_bounded_lag_formal_depth_separation/_index|L4545]].

For a formal binary tape w let d_w(t) be the length of its consecutive
one run starting at t, D_w(t)=sup_{h>=0}(3d_w(t+h)-2h),
O_w(t) its prefix weight, and P_w(t)=3^O_w(t)/2^t. The statements
below concern these formal quantities, not asserted ordinary orbits.

Bounded prefix odd-count difference, positive
exponential branch growth on both tracks, and input H2 do not alone
imply output H2. This is a sharper test of a finite-bank
shortcut, not a counterexample to an actual half-source implication.

For j=1,2,... concatenate the equal-length blocks

    output: 1^(60j) 0^(33j),
    input:  1^(20j) 0 1^(20j) 0 1^(20j) 0^(33j-2).

Both blocks have length 93j and weight 60j. The input-minus-output
prefix count stays in {-2,-1,0} and returns to zero at every boundary.
Both multipliers grow exponentially: 3^20>2^31, the output multiplier
never falls below its value at the start of a block, and the input
multiplier differs by a factor between 1/9 and 1. Since a block's
length is O(j) and elapsed time is O(j^2), these lower bounds give a
positive lower exponential rate. Positive real branch orbits exist
by applying the prescribed positive affine branches; these are not
asserted literal integer orbits.

Let v_j be the input time just after its third run in block j. The
first run of block j+1 contributes

    3*20(j+1)-2(33j-2)=64-6j

to the depth envelope at v_j. The later runs in that block contribute
less. The first-run score of block k+1 minus that of block k is
60-186k<0. Thus the COMPLETE formal input envelope is zero at every
v_j for j>=11, proving H2.

For the output, at offset r<=40j of block j the remaining current
run supplies envelope at least 60j. At offset r>=40j, the first run
of the next block supplies

    180(j+1)-2(93j-r)>=74j+180.

Therefore the output envelope is at least 60j throughout block j
and tends to infinity, proving H1. Every lag label recurs, but each
has unbounded gaps. The 40-block exact first test checks 76260
positions and these inequalities; the infinite conclusions rest on
the displayed formulas.

This does not satisfy the omitted original-source coupling. For
example, if X_0=T(n), Y_0=(n-1)/2 with n odd and depth at least two,
their initial odd-run depths agree. These tapes have initial depths
20 and 60, so they fail that relation already on the first finite
block. They refute a proof from the stated count/growth/envelope
ingredients alone, not a theorem retaining the actual affine carries.
The same formal parity construction and homogeneous multipliers work
as controls for the signed map and, with larger growth, for 5x+1.
No native ordinary orbit is substituted by those formal words.
