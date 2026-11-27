---
name: theory/g1_tower/L3482_unsigned_theta_value/_proof
title: An explicit unbalanced auxiliary for a theta phase
desc: |
  Gaussian polynomials give a cancellation window, exact dyadic order,
  bounded positive real evaluations, and a quadratic precision surplus.
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# An explicit unbalanced auxiliary for a theta phase

Fix e in {5,11,17,23}. Write

    F(X,Y)=sum_(n>=0) X^(n^2) Y^n,
    q=2/3,       X=q^12,       Y=16q^e.

We first work with independent formal variables X,Y. No equality between
real and 2-adic sums is assumed.

## Exact cancellation

For integers r>=m>=1, let [m choose j]_Z denote the Gaussian polynomial.
Define

    a_j(X)=(-1)^j X^((2r+1)j) [m choose j]_(X^2),
    A(X,Y)=sum_(j=0)^m a_j(X)Y^j,
    B(X,Y)=[A(X,Y)F(X,Y)]_(Y-degree<=r).

The elementary finite-product identity is

    sum_(j=0)^m a_j(X) X^(j^2) t^j
      = product_(i=1)^m (1-X^(2(r+i))t).

It follows by expanding the product, or by induction using
[m choose j]_Z=[m-1 choose j]_Z+Z^(m-j)[m-1 choose j-1]_Z.
Substitute t=X^(-2n) and multiply by X^(n^2). For r<n<=r+m one factor
vanishes, giving

    A F-B = sum_(n>=r+m+1) c_n(X)Y^n,
    c_n(X)=sum_(j=0)^m a_j(X)X^((n-j)^2).

For n>=r+m+1 the least X-exponent in c_n comes uniquely from j=m.
Indeed the least exponent from index j is
(2r+1)j+(n-j)^2, strictly decreasing for 0<=j<=m in this range.
The Gaussian polynomial has constant term 1. Consequently

    ord_X c_n = (n-m)^2+(2r+1)m,
    [X^(ord_X c_n)] c_n = (-1)^m.                  (1)

## Every denominator and the dyadic order

Specialize X=q^12,Y=16q^e and regard A,B as integer polynomials in q.
The Gaussian polynomial has degree j(m-j) and leading coefficient 1.
For r>=m, the exact maximal q-degree of A and B is

    L=12(r^2+m^2+m)+er.                           (2)

For completeness, the maximal X-degree of a_j is
(2r+1)j+2j(m-j). Its maximum is at j=m. In the coefficient of Y^n in B,
the maximum is attained at j=min(m,n); its largest value over n<=r is
r^2+m^2+m, attained uniquely at n=r,j=m. Adding en preserves the maximum.

The first residual term has n=r+m+1. Equation (1), the factor 16^n, and
v2(q)=1 give the exact residual valuation

    T=12((r+1)^2+(2r+1)m)+(e+4)(r+m+1).           (3)

The first coefficient at that valuation is odd after its displayed power of
two is removed. All other monomials in the same coefficient, and every later
n, have strictly larger valuation. Thus cancellation cannot raise or lower T.

Set a=3^L A(q), b=3^L B(q). These are integers. A has constant coefficient 1
and all other terms have positive q-degree and even coefficient after the
specialization, so a is odd. In particular gcd(a,b) has no dyadic content.
Any odd coefficient content can only improve the primitive estimate below.

## Positive real evaluations

We use the same rational q as a real number only to bound the polynomials.
For 0<X<1, the Gaussian coefficients are nonnegative and
[m choose j]_(X^2)<=[m choose j]_1=binom(m,j). Hence

    |A(X,Y)-1| <= (1+X^(2r+1)Y)^m-1 =: delta_(r,m).

For r=3k,m=2k, delta_(r,m) tends to zero. The real series F is finite and
positive. By the same bound applied to its partial sums,

    |B(X,Y)-sum_(n=0)^r X^(n^2)Y^n| <= delta_(r,m) F(X,Y).

Thus A(q) tends to 1 and B(q) tends to the positive real number F(X,Y).
Both are eventually positive and bounded. This conclusion concerns
polynomial evaluations and the real series used to bound them; it does not
assign a real sign to a general element of Q_2.

## Exclusion of a fixed nonpositive rational

Suppose the 2-adic sum F(X,Y) equals -u/v with integers u>=0,v>0.
The case u=0 is allowed in the argument. The series is a 2-adic unit, so any
nonzero reduced rational representation has odd v. If u=0 one may take v=1.
The nonzero integer

    C=-u*a-v*b

is eventually negative by the preceding real signs. On the other hand,
the 2-adic residual identity gives C=v*3^L*(AF-B), hence v2(C)=T.
There is a constant C_(u,v,e), independent of k, with

    0<|C|<=C_(u,v,e)*3^L.

For r=3k,m=2k, formulas (2) and (3) become

    L=156k^2+(24+3e)k,
    T=252k^2+(116+5e)k+(16+e).

The leading quotient 2^T/3^L tends to infinity because

    2^252 / 3^156 = (2^21/3^13)^12 > 1,
    2^21=2097152 > 1594323=3^13.

The linear terms cannot change that conclusion. Eventually 2^T>|C|>0,
contradicting divisibility. This proves the claimed directional exclusion.

For q=2/5 the same formal cancellation and dyadic order hold, but the cleared
denominator is 5^L and the leading quotient decreases. The proof also says
nothing about a positive rational 2-adic value, or about a combination of
different theta and signed states. Those are separate missing inputs.
