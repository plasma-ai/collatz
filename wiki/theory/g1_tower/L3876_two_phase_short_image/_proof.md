---
name: theory/g1_tower/L3876_two_phase_short_image/_proof
desc: Two shifted stair approximants make the adjacent determinant nontrivial, and three short image vectors give a paid nonzero pair.
tags: []
sources: []
created: 2026-10-28T21:07:58Z
updated: 2026-10-28T21:12:46Z
---

# theory/g1_tower/L3876_two_phase_short_image/_proof

***
## Two shifts make the determinant nontrivial

Write C(m,r,n) for the rational cancellation space in the statement, and
N=m+r. There are r+3 coefficients in a polynomial Q_0 of degree at most
r+2, and only r+2 homogeneous cancellations at degrees
m-2,...,m+r-1. Choose Q_0!=0 in their kernel and let P_0 be the part of
Q_0 F below degree m-2. Then

    deg P_0<m-2, ord_0(Q_0 F-P_0)>=N.

Apply [[theory/g1_tower/L3875_stair_phase_window/_index|L3875]] with
(m_0,r_0,n_0)=(m-2,r+2,r+2). Its hypotheses follow from m>=r+4.
The polynomial

    W_0=Q_0[(1+X)Q_0(tX)+tX^2 P_0(tX)]-P_0 Q_0(tX)

is nonzero, and W_0/X^N has degree at most one. Define

    Q_1(X)=Q_0(tX),
    P_1(X)=(1+X)Q_0(tX)+tX^2 P_0(tX).

The functional equation for F gives
Q_1 F-P_1=tX^2(Q_0 F-P_0)(tX).
Both (Q_0,P_0) and (Q_1,P_1) therefore belong to C(m,r,n).
Here deg P_1<m uses m>=r+4, and deg Q_i<=n uses n>=r+2.

For a positive z, at least one of W_0(z),W_0(tz) is nonzero. On complete
stair rows q^d_i u_i+sigma=2^(1+d_(i+1))u_(i+1), with
d_i=h+floor(i/2), h>=1 and z=2t^h, use the original-source
connectors of L3875. The first phase pair is (q^h Q(z),sigma P(z));
the second is (q^h Q(tz),sigma[(1+z)Q(tz)+t z^2 P(tz)]).
If the first
determinant is zero, the pair attached to (Q_1,P_1) at its first two
phases is exactly the pair attached to (Q_0,P_0) at its second and third
phases. Its determinant is a nonzero scalar multiple of W_0(tz).
Thus the first-adjacent-pair determinant is not identically zero on the
image of C(m,r,n). This proves existence, not a small coefficient bound.

The statement applies to any lattice of rational cancellation polynomials
spanning C(m,r,n) over Q. A sublattice whose rational span is smaller needs
its own nontriviality check. The evaluated image may have a kernel; only
its image rank is used below.

## Three short vectors

Regard a four-coordinate image vector (a,b,c,d) as the matrix with rows
(a,b),(c,d). A rational linear subspace of singular 2 by 2 matrices has
dimension at most two. To prove this, take a nonzero rank-one member and
change row and column bases so that it becomes diag(1,0). Every other
member B then satisfies B_22=0 by applying the determinant to A+xB.
The condition det B=0 becomes B_12 B_21=0. A linear space contained in
the union of these two coordinate hyperplanes lies in one of them:
members with opposite nonzero off-diagonal entries would have a sum in
neither. Its dimension is at most two.

Let Lambda be the integer evaluation lattice, of rank d<=4. Its rational
span contains a nonsingular matrix. Put k=d if d<=2, and k=3 otherwise.
Choose k independent lattice vectors of infinity norm at most lambda_k,
the kth successive minimum in this norm. In the first case their span
is the whole image; in the second it has dimension three. Hence the
determinant is not identically zero on their span.

A homogeneous quadratic polynomial vanishing on each of these vectors
and on each pairwise sum would have all its coefficients zero in this
basis. Thus one of the k vectors or their pairwise sums has nonzero
determinant and norm at most 2 lambda_k. This argument does not assume
that the vectors returned by an LLL computation attain lambda_k.

## The same norm before and after transport

First clear all rational image coefficients with one denominator D.
For phase j=0,1 divide its two columns by their full common gcd G_j.
Let nu_j be a lower bound on both endpoint and residual valuations for
every basis vector after this normalization. It extends to every integer
combination by the valuation inequality. Both finite endpoints and
residuals are those of L3875, on the same original bank u_0.

Put nu=max(nu_0,nu_1). Weight both coordinates at phase j by
2^(nu-nu_j). A weighted vector with norm H has, at either phase,
an integer coefficient pair of norm at most H*2^(nu_j-nu) and a
valid binary valuation at least nu_j. Further primitive division by g
changes the gain by log2(g)-v2(g)>=0. Therefore

    V_j-log2 M_j >= nu-log2 H,
    M_j=max(|A_j|,|B_j|).

Use the nonsingular vector above with H<=2 lambda_k. Its two primitive
pairs cannot both vanish at the fixed u_0, so at least one satisfies

    2^V_j <= |A_j u_0+B_j| <= M_j(u_0+1).

No interval supports or ranks are inferred from these polynomial
coefficients. A uniform upper bound on lambda_k is a separate input.

## Why covolume alone is insufficient

For a fixed positive integer u and V>=1, consider

    Lambda_(V,u)={(a,b,c,d): au+b=cu+d=0 mod 2^V}.

It has basis

    (1,-u,0,0), (0,0,1,-u), (0,2^V,0,0), (0,0,0,2^V)

and covolume 2^(2V). Every vector of norm strictly below 2^V/(u+1)
has both forms zero, so lies in a two-dimensional subspace. Hence
lambda_3>=2^V/(u+1), despite the apparently favorable fourth root of
the covolume. This is a generic fixed-source lattice control, not a
counterexample to a theorem about H1-specific images.

The retained finite evidence checks the shift construction at 24
parameter choices, exact lifts and full prices at six larger stair
images, and this covolume control at u=7. Neither a finite census nor
the determinant nontriviality supplies the remaining asymptotic price.
