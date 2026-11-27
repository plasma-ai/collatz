---
name: theory/g1_tower/L3291_mixed_grid_taylor_smith/_proof
desc: |
  Tail moments and convex assignment give exact diagonal Taylor orders;
  strict Monge inequalities then give rank and local Smith pivots.
tags: []
sources: []
created: 2026-10-27T00:04:00Z
updated: 2026-10-27T00:04:00Z
---

# theory/g1_tower/L3291_mixed_grid_taylor_smith/_proof

***

This is an author-recorded proof of the owning statement, with no external
mathematical premise. All valuations in this proof are dyadic. Empty
determinants are one and empty sums are zero.

## Exact phase and tail moments

Use the notation of the statement and define

    B(s,r)=p_(s+r)-p_s-p_r.

Discrete convexity of p follows from e_j=d+ceil(j/h). Direct substitution
in phi_h gives

    B(s+hj,r)=B(s,r)+jr,
    p_(a+i+hj)=p_(a+i)+p_(hj)+(a+i)j.

In particular B(s,r) is nondecreasing in each nonnegative argument. One
must not replace it by floor(sr/h): at h=5,s=2,r=3 its value is zero,
whereas that floor is one.

The series defining rho converges in Z_2 because its lth summand has
order l+p_l. At this bank, cancellation of the finite prefix gives

    w_s(q,-c^d rho)=eta sum_(r>=1) 2^(s+r) q^(-p_r-B(s,r)).

For the m by m grid of shift a, factor 2^(a+i) from row i and 2^(hj)
from column j. The residual matrix factors through the positive levels r:
its weight is 2^r q^(-p_r), its row entry q^(-B(a+i,r)), and its column
entry q^(-jr). Cauchy--Binet is valid by dyadic convergence; at every
bounded valuation only finitely many level sets contribute.

For a chosen increasing set of levels, the least order of each determinant
is bounded below by its minimum assignment cost. Increasing any level
increases the weight order strictly and cannot decrease either assignment
cost. Thus levels 1,...,m give a strict lower bound for every other set.
For those levels the column determinant has unique minimum pairing
j with r=m-j. Its order is sum_(r=1)^m (m-r)r.

The row assignment minimizes sum_i B(a+i,r_pi(i)). The row and column
subtractions in B leave sum_i p_(a+i+r_pi(i)). Its arguments have mean
a+m. Convexity therefore gives a minimum m p_(a+m), attained by
r=m-i. If h divides a+m, p has a strict slope change there: a supporting
line with slope strictly between its left and right slopes touches only
at a+m. Hence this minimizing assignment is unique. Its coefficient is
an odd unit. In that case the least Cauchy--Binet term cannot cancel.

Adding the row and column factors, weights, and two assignment orders
gives

    m a+(h+1)m(m-1)/2
      +sum_(r=1)^m (r+p_r)+sum_(r=1)^m (m-r)r
      +sum_(i=0)^(m-1) B(a+i,m-i) = R(m,a).

This proves v2(Z_(m,a)(rho))>=R(m,a), with equality at the stated kink.
The same lower bound holds for an m by m tail minor using larger
increasing row or column indices: all the minimum costs and the powers
of two can only increase. This observation also covers rectangular
subsets of a larger pencil.

## All Taylor coefficients

After M=rho+Y the homogeneous part of entry s is -c^d q^p_s Y.
In the coefficient of Y^k, put m=n-k and expand by complementary
homogeneous and tail minors. The greatest possible homogeneous q-degree
is

    H(a,k)=sum_(i=m)^(n-1) p_(a+(h+1)i).

It is attained only by the last k rows and columns with their increasing
pairing. The strictness within a minor follows from the ij term in the
phase identity; strictness between index sets follows from e_j>0 for
j>=1. The leading coefficient is an odd unit times a power of q, so its
dyadic order is -H(a,k). Every tail minor has order at least R(m,a).

The last homogeneous rows and columns leave the first m rows and columns
for the tail. If h divides a+m, both least terms are unique, and their
product gives equality in J(a,k)=R(m,a)-H(a,k). Every other Laplace choice
has strictly greater homogeneous order and no smaller tail order, so
cannot cancel it. If m=0, the homogeneous Vandermonde gives equality
without a congruence condition. This proves the full Taylor assertion.

## Rank

Taylor translation acts on coefficient columns by a triangular matrix
of determinant one over Q_2. It therefore preserves the coefficient
determinant; no assertion that rho is rational is needed.

For 0<=k<n, writing m=n-k, direct subtraction gives

    J(a+1,k+1)-J(a+1,k)-J(a,k+1)+J(a,k)
      =-1-m(e_(a+m+1)-e_(a+m))-e_(a+(h+1)(m-1)+1)<0.

Uncrossing an inversion strictly reduces the assignment cost. Thus the
identity permutation uniquely minimizes the sum of the J bounds in the
coefficient determinant of shifts b,...,b+n. On that diagonal a=b+k,
so every kink is b+n. If h divides b+n, every selected bound is exact.
There is exactly one least determinant term, proving independence and

    v2 det([M^k]Z_(n,b+a))_(0<=a,k<=n)=sum_(a=0)^n J(b+a,a).

## Integer normalization and uniform jets

Every exponent of q appearing in a coefficient of Z lies between zero
and E_a: increasing pairing maximizes the sum of entry degrees.
Consequently 2^E_a Z is integral. Its leading coefficient is odd,
because the homogeneous determinant has a unique term of q-degree E_a.
Its full integer coefficient gcd C_a is therefore odd. Primitive
division has no dyadic cost. Both E_a and R(n,a) increase with a, so
V=max_(0<=a<=n)(E_a+R(n,a))=E_n+R(n,n), as used in the alignment.

Each S_a has kth Taylor order at least

    t(a,k)=V-R(n,a)+J(a,k).

The exact telescoping identity

    R(m,a)-R(m-1,a)
      =a+1+(h+2)(m-1)+m(m-1)/2+m e_(a+m)

shows that R(n,a)-J(a,k) is nondecreasing in a. Its maximum is the
stated Gamma_k at a=n. All integer combinations inherit the bound, and
integrality of rho gives the additional lower bound zero. Setting k=1
gives ell in the index page; at h=5,d=1,5|n substitution gives its
displayed quadratic expression.

## Exact local Smith factors

Assume h|n. Translation at rho is in GL_(n+1)(Z_2), so the translated
aligned matrix has the same local invariant factors as its integer
coefficient matrix. Its entry orders are at least t(a,k), with equality
on a=k. The loss identity shows that t is nonincreasing in a and
strictly decreasing in k. Its adjacent mixed differences are the same
strictly negative differences as those of J.

The bottom-right entry is therefore a pivot of globally least order.
Clear its row and column over Z_2. For a,k<n, the subtracted correction
has order at least

    t(a,n)+t(n,k)-t(n,n)>t(a,k),

by summing the strict mixed differences over the intervening rectangle.
All lower bounds, and all diagonal equalities, survive in the remaining
leading square. Repeating gives pivots s_n,s_(n-1),...,s_0, where
s_k=t(k,k). Each pivot divides every entry remaining at its stage, and
the pivot orders strictly increase. These are precisely the Smith orders.
Finally J(a,0)=R(n,a) gives s_0=V, while J(n,n)=-E_n gives s_n=0.

No part of this calculation bounds real integer lifts of the off-diagonal
data. In particular local diagonalization does not provide a short
spanning basis over the ordinary integers.
