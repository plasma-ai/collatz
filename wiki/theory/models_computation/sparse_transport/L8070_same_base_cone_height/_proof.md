---
name: theory/models_computation/sparse_transport/L8070_same_base_cone_height/_proof
title: "Positive-cone existence alone does not control coefficient height"
desc: "Positive-cone existence alone does not control coefficient height."
tags: []
sources: []
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T17:43:34Z
---

# Positive-cone existence alone does not control coefficient height

***

The recurrence is h_next=ceil(Ah/B)>h. Iterating gives the finite identity

    sum_(j<L)d_j q^j+A=A q^L h_L.

Its right side tends to zero in Q_2 because h_L is an integer, giving
E(q)=-A there. The digits are nonnegative and bounded, and d_0>0, so the
real sum is positive and finite. L8069 gives positive-sign forms at
arbitrarily large orders. Its integer inequality with s=-A,t=1 yields

    ||P||_1+||Q||_1>=B^J/A^(d+1).

For d<=2r,J=3r+1 this forces exponential norm growth at rate at least
189-80 log_2 3 bits per r. Thus bounded nonnegative digits, the same q
and qualitative cone existence do not imply a subexponential norm.
The binary restriction or actual original admission would have to enter
an estimate that escapes this control.

## An explicit empty finite cone

The first fourteen h values are

    1,2,3,4,6,8,11,15,20,27,36,48,64,85.

Their thirteen digits d_j=B h_(j+1)-A h_j give contact order at least 13
with Q0=1-X-X^2+X^4 and
P0=(2B-A)-(A-B)X-B X^2+(A-B)X^3. Direct multiplication gives

    P0+A Q0=(A X-B)(X^3+X^2-X-2).

The polynomial Q0 does not vanish at q: it is monic with constant 1,
whose rational roots could only be 1 or -1. Hence P0(q)=-A Q0(q)!=0.

For ANY other pair (P,Q) of degree at most 8 with contact 13, the
polynomial P Q0-P0 Q has degree at most 12 and is divisible by X^13.
It is therefore zero. Evaluation shows P(q)=-A Q(q), including pairs
whose evaluation is zero. No pair has both values positive. This proof
does not rely on a chosen lattice basis being complete.

The full saturated-kernel and module computations reproduce this witness:
the module row degrees are 9 and 4. At the other tested orders
r=1,2,3,5,6,8,10,12,16, positive forms have norm bit lengths
125,188,250,375,438,562,687,812,1061 and fail the required height surplus.
The control does not refute qualitative existence at arbitrarily large
orders, finite-order nonemptiness for binary coefficients, or a bound
using the actual 3,+1 source guards.
