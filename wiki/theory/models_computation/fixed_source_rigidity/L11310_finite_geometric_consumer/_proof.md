---
name: theory/models_computation/fixed_source_rigidity/L11310_finite_geometric_consumer/_proof
title: "L11310: a finite source-sensitive geometric consumer — proof"
desc: "Complete author argument, with the original-source and finite-scope limitations retained."
tags: []
sources: []
created: "2026-10-29T22:04:17Z"
updated: 2026-10-29T22:09:38Z
---

# L11310: a finite source-sensitive geometric consumer — proof

***

Put beta=q/p and c=p-q. Extend the finite word by zero only to define
finite real sums

    delta_j=(c/p) sum_(i>=0) e_(j+i) beta^i, xi=s+delta_0.

The recurrence gives y_j=xi r^j-delta_j. For a contact row lambda,

    Phi=xi Lambda(r)-T,
    T=(c/p) sum_(i>=k) beta^i sum_j lambda_j e_(j+i).

For binary digits the inner sum has absolute value at most
||lambda||_pm. The geometric sum is finite, so

    |T|<beta^k||lambda||_pm.

Since xi>=s>=L0, the asserted geometric guard makes Phi nonzero,
including equality in the guard. No infinite extension, normal order or
nonperiodicity assumption is used.

Set Phi_i=sum_j lambda_j y_(j+i). All k contacts give
q Phi_(i+1)=p Phi_i for 0<=i<k. Integer endpoints and gcd(p,q)=1
therefore give q^k dividing Phi_0. Positivity yields
|Phi_0|<=W. The recurrence and 0<=e_j<=1 give
y_j<(s+1)r^j and hence W<||lambda||_1(s+1)r^R. In particular
the geometric guard and ||lambda||_1(s+1)r^R<=q^k cannot both
hold on this integral finite path.

## The unchanged original and full refund

Define C_j=q^j y_j-p^j y0. Each C_j is an integer determined by
the complete preceding word. Multiplication of the shifted state sum by
q^(m+R), followed by h y0=a n+b, gives exactly

    A n+B=h q^(m+R)Phi_m,
    A=a p^m alpha,
    B=b p^m alpha+h sum_j lambda_j C_(m+j)q^(R-j).

The nonzero state value makes this pair nonzero, so its positive full
gcd g is defined. Dividing both coordinates and the weighted price by
g gives the stated guaranteed valuation K. Cancelling only powers of
two in P/2^K leaves exactly

    odd(h)W/[odd(g)q^k].

Thus a primitive contradictory integer requires the strict original
price W<odd(g)q^k/odd(h). It is not enough to keep the slope valuation
or to rebase at a later state. For GE_bin the true root t has
y=115t-9 and physical original n=36t-5; h=36 retains odd price 9.

## Denominators, alphabet and native lower bounds

If a common odd d clears every rational endpoint, then d Phi is the
integer divisible by q^k: the correct lower bound is dW>=q^k.
For an alphabet 0,...,D with D>=1, the proof instead gives
|T|<D beta^k||lambda||_pm and W<||lambda||_1(s+D)r^R.
Both factors must be paid.

The positive ordinary native charts (a,b,h)=(1,5,2), (115,251,36),
(139,2363,128) give lower bounds L0=3,106,139, respectively,
using their integral chart congruences. Later positive states increase.
For example, at 2187/2048, n=111 modulo128 gives y>=139. The
middle bound includes t=1, y=106; a domain requiring t>1 may use a
larger bound. None of these facts supplies a contact row of small height.

## Exact limits

At 2187/2048 the 27-digit word 000001010000111000111111001,
R=18,k=9, has rank-nine H. The ten shifts of
f=X^9+X^6-X^4-X-1 span its kernel and all read the rational source

    y*=141342017679791077014095527936 /
       50429095204865091494101063253 >1.

Every nonzero row therefore fails the guard with L0=1. Appending ten
zeros makes the order-19 Hankel determinant odd without changing H.
The rational source does not realize that extension; a finite native
ordinary lift does. This refutes a universal single-window GE_1 supplier,
not a cofinal same-source theorem. The row f passes GE_139. Its complete
primitive physical pair has both coefficients negative:

    (-50429095204865091494101063253,
     -727137940331532038437097733029).

It is useful for every positive physical original, but its finite native
realization has price above the divisor floor. At the padded degree 18
the full gcd is 139*2048^9 and K=205; no contradictory integer is obtained.

The full-digit control at 9/8 has source1, states1,...,9 and digits
7,6,5,4,3,2,1,0. With R=7,k=1 and row supported at7, Phi=8.
The uncorrected binary budget 8*(8/9)^7/2 exceeds its norm1, while
the correct alphabet budget 8*(8/9)^7/8 is less than1. This explicitly
separates the binary theorem from the full-digit control.
