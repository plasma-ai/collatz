---
name: theory/g2_divergence/L809_principal_block_certificate/moment_certificate
title: Moment ranks for the pulse prefix
desc: |
  Distinct nonzero pole weights and one polynomial inverse coefficient prove the two adjacent moment ranks.
tags: []
sources: []
created: 2026-10-21T00:00:00Z
updated: 2026-10-21T00:00:00Z
---

# Moment ranks for the pulse prefix

***

This is an author derivation by Plasma AI for the exact window of
[the pulse-window proof](_proof.md). It imports no outside recurrence theorem.
Let l_1,...,l_K be distinct primes other than the field characteristic
p, with p odd. Set

    b_n=1-2 sum_i 1_(n=N mod l_i),
    h_j=b_(j+2)-b_(j+1),
    Q_l(t)=1+t+...+t^(l-1),
    C(t)=product_i Q_(l_i)(t), r=deg C=sum_i(l_i-1),
    H_s=(h_(u+v))_(0<=u,v<s).

For the retained input p=23, K=128 and all h_j used by H_r
are differences of the actual source signs, because their indices are
below N. All algebra below is over F_p or an algebraic closure.

## The full moment matrix is nonsingular

The identity

    1_(n=N mod l)=(1/l) sum_(lambda^l=1) lambda^(n-N)

follows from a finite geometric sum. After differencing, the root one
disappears. The remaining roots of all Q_l are distinct, since the
periods are pairwise coprime and none equals p. At such a root belonging
to Q_l the weight in h_j is

    w_lambda=-(2/l)(lambda-1)lambda^(1-N),
    h_j=sum_lambda w_lambda lambda^j.

Every weight is nonzero. With V_(u,lambda)=lambda^u, 0<=u<r,

    H_r=V diag(w_lambda) V^t.

V is a square Vandermonde matrix on r distinct roots, so H_r is
nonsingular. The determinant lies in F_p; nonvanishing in the extension
therefore proves its nonvanishing in that field. This is an exact rank
proof for the declared input, not a probabilistic test or numerical rank.

## The adjacent minor through one inverse entry

Define the polynomial S of degree below r by
S(lambda)=w_lambda C'(lambda) at every root of C. It has no
common root with C. Lagrange interpolation shows that the last
coefficient of the cardinal polynomial for lambda is 1/C'(lambda).
Consequently

    (H_r^(-1))[r-1,r-1]
       =sum_lambda 1/(w_lambda C'(lambda)^2)
       =sum_lambda 1/(S(lambda) C'(lambda))
       =[t^(r-1)] (S^(-1) mod C).                       (1)

Put C_l=C/Q_l. At a nontrivial l-th root,

    Q_l'(lambda)=l lambda^(-1)/(lambda-1),
    S(lambda)=-2 lambda^(-N) C_l(lambda).

The CRT reconstruction of S^(-1) modulo C is therefore

    S^(-1) mod C=sum_l C_l R_l,
    R_l=-(1/2)t^N C_l^(-2) mod Q_l, deg R_l<l-1.       (2)

Each C_l is monic of degree r-(l-1). The coefficient in (1) is
thus the sum of the coefficients of t^(l-2) in R_l. This reduces
one enormous dense minor to K small, exact polynomial inversions.

The checker constructs C_l mod Q_l by multiplying Q_m mod Q_l for
m!=l. In this quotient t^l=1 and Q_l=0, so Q_m reduces to
1+...+t^((m mod l)-1). Its xgcd inverse is checked by an exact
multiplication congruence for EVERY l. No stored inverse value is
trusted.

For a particularly simple final coefficient calculation, let
U_l=C_l^(-2) mod Q_l and append the zero coefficient at degree l-1.
Multiplication by t^N first rotates its l coefficients modulo t^l-1;
reduction modulo Q_l then subtracts the coefficient at l-1 from every
coefficient. Therefore

    [t^(l-2)](t^N U_l mod Q_l)
      =U_l[(l-2-N) mod l]-U_l[(l-1-N) mod l].           (3)

Equations (1)--(3) give exactly the formula in the retained checker.
For the declared periods, N=560749 and p=23, its result is 5.
The cofactor identity now gives

    det H_(r-1)=5 det H_r !=0 mod23.

Eighteen small dense controls compare (1)--(3) with actual inverses
and adjacent determinants over both fields 5 and 23. Their purpose
is to test the phase, reversal and indexing conventions; they are not
substitutes for the displayed general proof or for the large-input
inverse checks.

## The actual difference-complexity jump

C is a normalized recurrence of order r for h_j, since all its
roots occur as the reciprocal recurrence roots too: Q_l is reciprocal.
This also follows by differencing the exact rational formula for b.

An order-(r-1) recurrence on the first 2r-2 terms imposes r-1
linear equations. Their square coefficient matrix is H_(r-1) with
its columns reversed, hence is nonsingular; a normalized recurrence
exists. No smaller order can occur, as it would make that Hankel
matrix singular. Thus L_g(2r-2)=r-1.

An order at most r-1 on the first 2r-1 terms would make H_r
singular, while the exact order-r recurrence already supplies an
upper bound. Thus L_g(2r-1)=r. This proves the actual jump at
N1=2r-2, with prescribed level ceil((N1+1)/2)=r.

## Fullness, nontrapping and the principal space

Reversing M_r's columns gives a_(1+i+j), with 0<=i<r and
0<=j<=2r. For j=0,...,r-1, subtract column j from column j+1;
the top r entries are h_(i+j), so they form H_r. M_r therefore
has rank r. In its ones-row augmentation the same differences have
last coordinate zero. Any original column has last coordinate one,
so the augmented rank is r+1.

These conclusions hold at the same prime as the jump. They imply
the same rational ranks. The long zero interval and the r displayed
shifts of G in [the pulse-window proof](_proof.md) then supply all of S0, with
integrality and the common height already established there. No claim
about lattice saturation or minimal recurrence degree is being used to
manufacture short vectors.
