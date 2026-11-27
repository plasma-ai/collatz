---
name: theory/g2_divergence/L4842_mixed_reset_sign_controls/_proof
title: "Proof of L4842"
desc: "Author proof of L4842: One actual shallow source has positive integrated covariance absorbed by its penalty; another violates a packet count sign, and a forcing-failing tape defeats the strict count-and-halving repair."
tags: []
sources: []
created: 2026-10-28T00:47:37Z
updated: 2026-10-28T00:47:37Z
---

# Proof of L4842

***

Here T(x)=x/2 for even x and (3x+1)/2 for odd x. Set d_t=v2(x_t+1).
A full-pd cut N satisfies d_(N+h)<=d_N+floor(2h/3) for every h>=0.

## Integrated covariance on an actual source

Source26 through its terminal is

    26,13,20,10,5,8,4,2,1.

For N=8, the odd branch has two terms and the even branch six, so
0<=Z<=40, |R|<=24, 0<=Y<=64. Exact Fourier multiplication on the two
torus gives integral R^2=24. To certify Gamma at lambda=1/16, center at
Z=20 and put d0=1+20lambda, tau=lambda/d0, z=20tau=5/9. For
c_m=integral R(Z-20)^m, the absolutely convergent expansion is

    Gamma=lambda/d0^2 sum_(m>=0)(-1)^m(m+1)tau^m c_m.

After M terms its unsigned tail, before the prefactor lambda/d0^2,
is bounded by

    24 z^(M+1)[(M+2)-(M+1)z]/(1-z)^2.

The evidence computes every c_m through M=24 by integer Laurent
polynomial multiplication and encloses Gamma between the two stated
rational numbers. This is a finite exact certificate, not quadrature.
The computational reduction and the finite certificate are author work.
The penalty bound is

    K>=lambda^2*24/[(1+40lambda)^2(1+64lambda)]=3/1960.

Subtracting gives Gamma-K<-1/5000. The full-pd terminal follows from
the future cycle 1,2: its depths alternate1,0.

## Reassociation on an actual source

Source81 through time 16 is

    81,122,61,92,46,23,35,53,80,40,20,10,5,8,4,2,1.

Count the odd and the two halving classes to get o=p=6,q=4. The two
energies are computed by grouping pairs with the same time lag and
spatial difference, retaining both coordinates. Their means are16,
and Z<=6^2+10^2=136. The exact scalar expansion

    lambda y/(1+lambda y)
      =lambda y-lambda^2 y^2+lambda^3 y^3/(1+lambda y)

therefore gives

    Psi>=4lambda^2-136*388lambda^3>3lambda^2

at lambda=4^-9. The terminal 1 is full pd for the same reason as above.
The cut includes distinct states through its first arrival at 1. This
finite sign failure does not contradict a permanent source allowance.

## Strict-count control with failed odd forcing

Let m=32 and list d_j=6j+5 for 0<=j<m followed by
6(10m+2j)+5 for 0<=j<m. For each j place the six output terms

    6(10^9+(3j+1)^2)+5,
    6(10^9+(3j+2)^2)+5,
    6(10^9+(3j+3)^2)+5,
    4d_j, 2d_j, d_j.

The first four belong to B, the fifth to A_1 and the sixth to A_0.
Their time exponents are their positions1 through 384. The outputs
are distinct; the first four are residue 2 modulo 3 except that the
fourth is even, and the last two have residues1 and 2. Every labelled
even transition is halving. The input parities agree with these labels
if the initial state is1. The 255 internal odd transitions fail forcing,
as does that initial transition; this is explicitly a non-orbit.

The even-position pairing gives A_1=s^(-1)A_0(s,u^2) exactly. Direct
integer Fourier counts give the energies in the statement. Since
Z<=256^2+128^2=81920, the expansion above gives

    Psi>=17088lambda^2-81920*473064lambda^3>0

at lambda=4^-11. All these inequalities are rational checks in the
retained evidence. This excludes deleting the odd equations while
keeping distinctness, packet pairing and the favorable count.

## Remaining scope

The covariance Gamma in the first witness is the reset covariance of
L4841, not a differently defined residue-fiber covariance. The local
Psi failures neither refute the full reset Gamma-K nor the cumulative
mass supplier. The second and third certificates lie in a weak-density
range; they are sign refutations, not useful-scale payment estimates.
