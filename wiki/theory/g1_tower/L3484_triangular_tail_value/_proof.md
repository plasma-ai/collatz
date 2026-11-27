---
name: theory/g1_tower/L3484_triangular_tail_value/_proof
title: Exact order and prefix transport of triangular auxiliaries
desc: |
  A Gaussian product yields a zero window and an exact first tail order.
  Positive real polynomial evaluations and a quadratic precision surplus
  contradict a fixed positive rational 2-adic seed.
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# Exact order and prefix transport of triangular auxiliaries

Set G(q,Y)=sum_(n>=0) q^(n(n+1)/2)Y^n. The word series of z_0 is
f(q)=(G(q,2)-1)/2. Both the real and the 2-adic series converge at
q=2/3, but their values are never identified.

For integers r>=m>=1 define the Gaussian auxiliaries

    A(q,Y)=sum_(j=0)^m (-1)^j q^((r+1)j) [m choose j]_q Y^j,
    B(q,Y)=[A(q,Y)G(q,Y)]_(Y-degree<=r).

The Gaussian recurrence or the finite-product expansion gives, for n>=m,

    [Y^n](AG)=q^(n(n+1)/2) product_(i=1)^m(1-q^(r+i-n)).

Thus r<n<=r+m is a zero window. For n>=r+m+1 the same coefficient equals

    (-1)^m q^((n-m)(n-m+1)/2+m(r+1))
             product_(i=1)^m(1-q^(n-r-i)).                 (1)

## Degree and exact order

After Y=2, A and B are integer polynomials in q. The degree of
[m choose j]_q is j(m-j), with leading coefficient one. Maximizing the
degree in the summands of B over 0<=j<=min(m,n), n<=r gives the unique
maximum at n=r,j=m. Therefore their maximum degree is

    L=(r(r+1)+m(m+1))/2.

At q=2/3, every product factor in (1) is a 2-adic unit. After multiplication
by 2^n, successive tail valuations differ by n-m+2>0. The first term,
n=r+m+1, consequently gives the exact residual valuation

    T=(r+1)(r+2)/2+m(r+1)+r+m+1.                        (2)

Put a=3^L A(2/3,2) and b=3^L B(2/3,2). Both are integers and odd,
since each polynomial has constant coefficient one. If alpha=-f(2/3),
then G(2/3,2)=1-2alpha in Q_2, and

    2a alpha+(b-a)=0 mod 2^T.                           (3)

All denominator and dyadic-content factors are included here. Removing
an odd common factor from the pair can only improve its primitive bound.

## Real signs and the quadratic surplus

For real 0<q<1, the Gaussian coefficients are bounded by
C_q=product_(i>=1)(1-q^i)^(-1)<infinity, uniformly in m,j. Hence

    |A(q,2)-1| <= C_q sum_(j>=1)(2q^(r+1))^j -> 0

as r tends to infinity. Equation (1) bounds the real residual tail by its
first absolute monomial times a geometric bound, since the ratio of
successive monomials is 2q^(n-m+1). Along r=3k,m=2k this tends to zero
uniformly on the tail. Thus B(2/3,2) tends to the real G(2/3,2)>1.
Eventually a>0 and b-a>0, and their sum is O(3^L).

For this choice of r,m,

    L=(13k^2+5k)/2,
    T=(21k^2+23k+4)/2,
    T-L log2 3=((21-13 log2 3)/2)k^2+O(k) -> infinity,

because 2^21>3^13. This proves unbounded primitive bounds for the pair
(2a,b-a). If alpha=u/v>0 were rational, take u,v>0 coprime with v odd,
as alpha belongs to Z_2. Then 2a u+v(b-a) is a positive integer divisible
by 2^T and of size O_(u,v)(3^L), a contradiction.

## The same original seed after a finite prefix

In the coordinate y=x+1 the shortcut map is y->3y/2 on an odd letter and
y->(y+1)/2 on an even letter. A prefix u of length t with o odd letters
therefore has the affine map

    y_t=(3^o y_0+B_u)/2^t,       B_u>=0.

For formal words this same relation follows without an assumed realizer:
f_(u z_0)=f_u+2^(t-o)q^o f_(z_0) and B_u=3^o f_u(2/3).
The latter is a nonnegative integer because every exponent in f_u is at
most o.

Transport (3) to the initial parameter alpha_0 of u z_0. The integral pair is

    (a_0,b_0)=(3^o*2a, B_u*2a+2^t*(b-a)),
    a_0 alpha_0+b_0=0 mod 2^(T+t).

Its entries are eventually positive and its norm is O_u(3^L). The prefix
cost is fixed, so the same surplus proves the claimed unbounded bounds and
positive-rational exclusion. No tail value is substituted for the original
integer bank. A positive rational initial value would also have positive
rational y_t by this same affine formula.

## H1 and controls

In z_0, run s of s ones starts at r_s=(s^2+s-2)/2. Its score
3s-2r_s=3-(s-1)^2 tends to minus infinity. At position j in that run,
depth is s-j. Comparison with the next run start gives the necessary pd
condition 5j<=2s-1, so every such pd depth is at least (3s+1)/5.
The separating zeros are not pd. A finite prefix only shifts all later
scores by a constant and cannot affect the conclusion that pd depths tend
to infinity. This is a statement about formal parity tapes, with no claim
that they have a positive integer realization.

For q=2/5 the formal identities and dyadic order persist but the leading
surplus is (21-13 log2 5)k^2/2<0. For offset -1 the word identity has the
opposite sign, outside the positive-seed exclusion. Thus this argument
does not exclude the positive cyclic banks of those controls. It also
does not turn an arbitrary H1 word into a triangular tail.
