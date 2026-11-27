---
name: theory/models_computation/growing_burst_arithmetic/L8218_ceiling_moment_control/_proof
title: "Proof of L8218"
desc: "Exact closure, source bound and the two-stream counting exponent."
tags: []
sources: []
created: "2026-10-29T01:20:00Z"
updated: "2026-10-29T01:20:00Z"
---

# Proof of L8218

***

The ceiling orbit consists of positive integers and y_(i+1)>y_i for all i.
Its digits a_i=q*y_(i+1)-p*y_i lie in[0,q-1]. The recurrence gives

    q*w_(i+1)=p*w_i-d_i,
    q^2*w_(i+1)^2=p^2*w_i^2-2p*w_i*d_i+d_i^2.

For gamma in the stated kernel the last two weighted moments have constant
values c_1,c_2 at shifts0,...,L-1. Define

    F_j=(p^2-q^2)sum gamma_i*w_(i+j)^2-2p*c_1+c_2,
    0<=j<=L.

Direct substitution gives q^2 F_(j+1)=p^2 F_j for0<=j<L. Each value is an
integer and gcd(p,q)=1, so q^(2L)|F_0. In particular the original value is

    F_0=q^2 sum gamma_i*(w_(i+1)^2-w_i^2).

Each coordinate coefficient is positive. Also |d_i|<=D and
w_i<=r^i(w_0+K), by summing the bounded carry. This proves the displayed
full source bound without discarding any denominator or primitive content.

There are n=T+1 coefficient variables. Map the integer box[0,H]^n by the
2(L-1) difference rows. The d^2 rows have ranges O_(p,q)(nH); the wd rows
have ranges O_(p,q)(nH*(w_0+K)*r^(T+L)). Hence the number of images is at most

    (C_0*n*H)^(2(L-1))*((w_0+K)*r^(T+L))^(L-1)

for a fixed C_0 depending only on p,q. Its logarithm is smaller than
n log(H+1) if log H=((5/8)log r+epsilon/2)T and T is sufficiently large:
the leading T^2 coefficients cancel at5/8, while epsilon gives a positive
quadratic margin over the O(T log T) remainder. Taking the integer ceiling
of this H still fits exp(((5/8)log r+epsilon)T). Two box points have the
same image; their nonzero difference belongs to Lambda_T.

Every vector obeying the latter bound has

    log |F_0| <= ((21/8)log r+epsilon)T+O_(p,q)(log T)

when F_0 is nonzero. But log(q^(2L))=(log q)T/2+O_(q)(1). The strict
hypothesis on epsilon makes these inequalities incompatible for large T.
Therefore all such vectors have F_0=0. Finally the allowable epsilon
interval is nonempty precisely when q^25>p^21. This holds for9/8,
243/128 and2187/2048 by exact integer comparison. It fails for3/2.

This result does not say that the whole kernel has zero source functional,
and it does not refute a supplier using additional binary arithmetic.
