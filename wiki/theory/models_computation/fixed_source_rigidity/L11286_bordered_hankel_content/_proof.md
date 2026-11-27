---
name: theory/models_computation/fixed_source_rigidity/L11286_bordered_hankel_content/_proof
title: "L11286: proof"
desc: "An affine Hankel determinant identity with its forced scalar, extra valuation, shifted source chart and odd cofactor price."
tags: []
sources: []
created: 2026-10-29T07:00:00Z
updated: 2026-10-29T07:00:00Z
---

# L11286: proof

***

Let p>q>=2 be coprime, c=p-q, and lambda=p/q. First work at shift 0,
with one integral path q y_(j+1)=p y_j+c e_j through y_(2n-1). Define

    H_n=(y_(i+j+1))_(0<=i,j<n),  Delta_n=det H_n,
    delta_n=Delta_n/c^(n-1),
    D_(n-1)=det(q e_(i+j)-p e_(i+j-1))_(1<=i,j<n),
    B_j=q^j y_j-p^j y0.

The empty determinant is 1. Each B_j is the complete integer carry bank.
The exact identity is

    det(p^(i+j+1)Y+B_(i+j+1))_(0<=i,j<n)
      =q^((n-1)^2)c^(n-1)
       [p D_(n-1)Y+q^(2n-1)delta_n-p y0 D_(n-1)].                (H)

In particular delta_n is an integer. The identity holds for arbitrary
integer e_j, with c nonzero and coprime to q; no binary restriction is
hidden in its algebra.

For integrality, replace rows i>=1, descending, by
q row_i-p row_(i-1). The determinant is multiplied by q^(n-1), and the
last n-1 rows are divisible by c. Since gcd(c,q)=1, c^(n-1)|Delta_n.

For the affine coefficient let v_i=lambda^i. Varying y0 with the digit
word fixed changes H_n by lambda*(Y-y0)vv^t. Its determinant coefficient
is lambda v^t adj(H_n)v. Let T have diagonal 1 and subdiagonal -lambda.
Then Tv is the first coordinate vector. The bottom right block of
T H_n T^t is

    (c/q^2)(q e_(i+j)-p e_(i+j-1))_(1<=i,j<n).

Hence the coefficient is p c^(n-1)D_(n-1)/q^(2n-1), without assuming
invertibility. Scaling rows and columns contributes q^(n^2), and
evaluation at Y=y0 gives (H).

After removing its forced scalar the entire affine pair is

    A=p D_(n-1),  B=q^(2n-1)delta_n-p y0 D_(n-1),
    A y0+B=q^(2n-1)delta_n.                                     (P)

Additional gcd is still to be removed. The apparent quadratic precision
q^(n^2) is not primitive precision: q^((n-1)^2)c^(n-1) is full coefficient
content. Conversely, this does not bound actual valuation by
(2n-1)v2(q); v2(delta_n) must remain until its own content is paid.

## Shifts and original charts

At shift s use the complete path y_s,...,y_(s+2n-1), obtaining A_s,B_s
and delta_(n,s). Put C_s=q^s y_s-p^s y0 and y0=(a N+b)/d, where N is
the unchanged original. The integer original pair is

    A_o=A_s p^s a,
    B_o=A_s(p^s b+d C_s)+B_s q^s d,
    A_o N+B_o=q^(s+2n-1)d delta_(n,s).

Divide by the entire g=gcd(A_o,B_o). For delta nonzero,

    K=(s+2n-1)v2(q)+v2(d)+v2(delta)-v2(g),
    B_prim=(N|A_o|+|B_o|)/g >= |(A_o N+B_o)/g| >= 2^K.           (F)

The exact paid gain is

    (s+2n-1)v2(q)+v2(d)+v2(delta)
      -log2(N|A_o|+|B_o|)+log2(odd(g)).

The tested full charts are (a,b,d)=(1,5,2), (115,251,36), (139,2363,128).
No prime in d or g is dropped. Canonical GE root credit remains an
additional duty: these arbitrary native finite starts were not asserted
to be their true inverse roots.

## Unit cofactor price

Assume q is a power of 2 and delta_n is odd.
Reduce D_(n-1)/delta_n=r/s, gcd(r,s)=1, s>0. Then s is
odd, and (P) is proportional to

    (p r, q^(2n-1)s-p y0 r).

Its exact content is

    h=gcd(p,s)*gcd(r,q^(2n-1)).

After division, the source value has odd part

    s/gcd(p,s).                                                 (O)

Hence its paid gain is at most -log2(s/gcd(p,s)). The determinant's extra
2-valuation is absent on this selected family; its odd denominator is not
a free unit. Original chart and shift substitution still require (F).

There is a second price even on a unit order: before chart substitution,
the surviving primitive precision is

    K=(2n-1)v2(q)-v2(gcd(r,q^(2n-1))).

It need not grow merely because n grows. If r=0 the primitive form is a
constant and K=0. In general a large 2-part of r consumes precision.
Cofinal unit selection alone proves neither a nonzero affine slope nor
unbounded primitive precision for this bordered family. L11283's separate
polynomial pair and its paid bill remain available.
