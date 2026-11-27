---
name: theory/models_computation/L11231_centered_native_filter_price/_proof
title: "Proof of the complete centered filter price"
desc: "Exact endpoint algebra and polynomial division give the full conductor and a constant weighted inverse-lift loss."
tags: []
sources: []
created: 2026-10-29T05:59:25Z
updated: 2026-10-29T05:59:25Z
---

# Proof of the complete centered filter price

***

This is the author-recorded proof of
[[theory/models_computation/L11231_centered_native_filter_price/_index|L11231's complete finite-source statement]].
Use the parameters and the full endpoint range in that statement.

## Endpoint algebra and quotient

The source recurrence gives

    q b_(i+1)=p b_i+R h_i,
    A_i=q(b_(i+1)-b_i)/(2R),
    Z_i=q(b_(i+1)+b_i)/2.

In particular A_i and Z_i are divisible by q: the native residue of y_i
is zero modulo q when e_i=0 and -1 modulo q when e_i=1. For any joint pair,

    U(S)A_j+V(S)Z_j = q W(S)b_j/(2R), 0<=j<=K.         (1)

The identity uses b_N at its last endpoint. If W=0, evaluation at X=1
forces V(1)=0, so V=(X-1)T by monic integral division. Substitution gives
U=-R(X+1)T. Conversely every such pair is a zero identity by (1).
The degree bounds give deg T<=L-1 and kernel rank L.

Every image W has W(1)=2R V(1). Conversely, for W(1)=2Rk set

    V=k, U=[W-Rk(X+1)]/(X-1).

The numerator vanishes at one, so this is integral with degree at most L.
Thus the image is exactly the claimed augmentation sublattice. Under K
centered constraints its index in the full integral centered kernel is at
most230, not necessarily230. Over the rationals the map is surjective.
The joint correction at shift j is

    sum_i u_i(e_(i+j+1)-e_(i+j))
      +R sum_i v_i(e_(i+j+1)+e_(i+j)-1) = W(S)h_j/2.

Consequently the joint correction matrix and the K by L+2 centered
matrix have the same rank; the joint kernel has rank
L+(L+2-rank of the centered matrix).

## Complete conductor and primitive direction

Since K>=1, the first centered constraint and h_i odd imply W(1) even.
All b_i are odd, so every E_j=W(S)b_j/2 is integral. Applying W to the
recurrence gives q E_(j+1)=p E_j for 0<=j<K. Coprimality of p and q and
integrality of E_K imply q^K divides E_0. Since
A_i=(b_i+h_i)/2, the first constraint gives E_0=W(S)A_0.

If W is a joint image, b_i=-17 modulo230 and W(1) is divisible by230,
so E_j is divisible by R. Formula (1) gives S_j=q E_j/R. Since q and R
are coprime, q^(K+1) divides S_0. This includes the last native factor
q present in S_K. It cannot be replaced by an unpriced dropped endpoint.

For an arbitrary centered W, the polynomial230W is in the joint image.
Its joint value is q(230W)(S)b_0/(2R)=2qE_0. The two affine expressions
at the same n therefore have the same primitive integer pair, up to sign.
Their full scalar denominators and contents remove the factor2q in both
valuation and magnitude. For E_0=(g/d)(a n+b), with g>0, d the full
clearing denominator and gcd(a,b)=1, one has

    v2(a n+b)>=7K+v2(d)-v2(g)

when a n+b is nonzero. A zero evaluation still satisfies divisibility,
but supplies no integer separation.

## Constant weighted inverse-lift price

The explicit quotient coefficients are

    u_0=W(1)/2-w_0, u_i=sum_(j>i)w_j for 1<=i<=L,
    V=W(1)/(2R).

In H_lambda(U)+cH_lambda(V), triangle inequality charges |w_0| at most
1/2+c/(2R)=p/R. For j>=1 it charges |w_j| at most

    1/2+c/(2R)+sum_(i=1)^(j-1)lambda^i
       =(q/R)lambda^j.

This proves both bounds in the statement without a degree factor. The
polynomial230W has a larger scalar norm, but the exact same scalar also
appears in the affine value and is paid in its primitive normalization.

## Nonzero guards and magnitude

The congruence b_i=-17 modulo230 and W(1) even give
E_0=-17W(1)/2 modulo115. Since17 is a unit modulo115,
W(1)/2 not divisible by115 is sufficient for nonzero evaluation.

For the other guard extend the finite digit word arbitrarily to binary
digits and set d_i=(R/p)sum_(r>=0)e_(i+r)(q/p)^r. The series converges
absolutely and 0<=d_i<=1. Directly from the recurrence,

    y_i=lambda^i(y_0+d_0)-d_i,
    b_i=2lambda^i(y_0+d_0)-(2d_i-1)

through the actual endpoint range. At endpoint K the main term in E_K
has absolute value at least y_0 lambda^K |W(lambda)|; the error is at
most ||W||_1/2. The stated strict inequality forces E_K and hence E_0
to be nonzero. This extension does not change any actual finite endpoint
or replace the original by a new lift.

Finally the recurrence and e_i<=1 give
y_i<=lambda^i(y_0+1)-1. Thus

    |E_0| <= sum_i |w_i|(y_i+1/2)
           <=(y_0+1)H_lambda(W)-||W||_1/2.

Multiplication by d/g gives the complete primitive ceiling. Every
coefficient, denominator, content and actual endpoint is retained. Neither
the congruence guard nor the terminal-tail guard asserts that an affordable
useful row always exists.
