---
name: theory/models_computation/unit_return_trace/L8148_commuting_radix_height/_proof
title: "Commuting radix chains and the ordinary-height boundary — proof"
desc: "Exact argument, hypotheses, and limitations."
created: "2026-10-28T02:56:41Z"
updated: 2026-10-28T02:56:41Z
---

# Commuting radix chains and the ordinary-height boundary — proof

***

All coordinate denominators of y=L^(-1)kappa divide |D|, which is
coprime to 2m and to every q_i. Reducing L modulo each radix proves
that d^(a) is the canonical digit vector of y, and

    L^(-1)R_a(kappa)=(y-d^(a))/a.

For radix m, (kappa_i-q_i*d_(i+1))/m is an integer in [1-q_i,0];
adding d_i keeps it in [1-q_i,m-1]. For radix two, the numerator
kappa_i+m*d_i-q_i*d_(i+1) is even, bounded below by 1-2q_i and
above by 2m-1. Its half lies in the same interval. Thus B is invariant.
Composed digits in either order are the unique representatives of y
modulo 2m in {0,...,2m-1}^r. Hence R_2 R_m=R_m R_2. More generally
the tail at (u,v) is (y-res_N(y))/N, N=2^u*m^v.

On V=Z[B], put A=S_2-I and E=S_m-I. The finite free complex is

    C_2=V, C_1=V direct-sum V, C_0=V,
    d_1(v,w)=Av+Ew, d_2(z)=(-Ez,Az).

Commutation gives d_1 d_2=0. Each mixed radix map acts diagonally in
all degrees and commutes with the differentials.

## Independent raw representation trace

The lattice quotient is cyclic of order |D|: its coordinate generators
are related successively by the units q_i and m, leaving the sole
relation D. A nonzero quotient class has exactly one representative
in (-1,0)^r. Its carry lies in B. If any coordinate of a lattice tail
is integral then all are, because the phase multipliers are units
modulo |D|. Among corners in {-1,0}^r, a transition 0 to -1 gives
carry -q_i and a transition -1 to 0 gives carry m, both outside B.
Only the constant corners zero and minus one remain.

Every recurrent tail under a mixed radix lies in [-1,0]^r: a periodic
tail is -R/(N^k-1), 0<=R_i<=N^k-1. The displayed representatives
are permuted by division by N, so they give the whole recurrent core.
It is the regular representation of Z/|D| plus one fixed vector.
Division permutes its character basis, fixing exactly the characters
with (N-1)t=0 modulo |D|. This derives the trace 1+gcd(N-1,|D|)
independently of the later finite raw-state checks. The transient quotient
is nilpotent and contributes zero.

## Original-unit anchor and height

Only the e_0 diagonal coefficient can contribute to S_2^u*S_m^v*J_c.
It is one exactly when (x-res_N(x))/N=0. For positive x this is
equivalent to x integral and N>max(x). It is never achieved by a
nonintegral rational x; a denominator-many input has not replaced c.

If max(x)<=H and N>H*max(m,max(q_i)), a nonnegative tail would lie
coordinatewise in [0,H/N]. Its integral carry Ly is then strictly
between -1 and 1 at every coordinate. Thus Ly=0, y=0, and x is
integral. A negative coordinate remains negative under either radix.
This proves the ordinary-height exit without any denominator bound.

For integral maximum H extend B_H(u,v)=1_{2^u*m^v>H} by zero when
either index is negative. The charges

    b_H(u,v)=B_H(u,v)-B_H(u-1,v)-B_H(u,v-1)+B_H(u-1,v-1)

have finite support and total one. Their generating polynomial is
(1-z)(1-w)*sum B_H(u,v)z^u w^v; the complement of the upper set
is finite. At H=1 the charges are +1 at (0,1),(1,0), and -1 at
(1,1). Once integrality is assumed the boundary depends only on m,H.
It cannot exclude one integral control while retaining another.

The unweighted carry sum is not monotone: q=8,m=3,c=1 gives
1,-3,-1,-2,-4,-3. Positive tail height contracts by 1/m even for
rational profiles, so contraction does not distinguish reaching zero
from crossing a negative face. On the lattice quotient the carry map
divides its class by m; it is not a native successor preserving that
class. Any literal intertwining construction remains an additional step.
