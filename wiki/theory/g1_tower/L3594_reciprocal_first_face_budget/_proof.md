---
name: theory/g1_tower/L3594_reciprocal_first_face_budget/_proof
desc: The first Newton face bounds primitive dyadic order per actual degree for all same-source reciprocal sections.
tags: []
sources: []
created: 2026-10-27T08:16:24Z
updated: 2026-10-27T08:16:24Z
---

# theory/g1_tower/L3594_reciprocal_first_face_budget/_proof

Fix Y>=1 integral, an integral formal power series A(q) with A(0)!=0, k=v2(A(0)), and
v2(A_j)+j>=k for every nonzero coefficient A_j. Put f=A-Y and theta=2/p
for an odd integer p>=3. The following source specialization explains why
the hypothesis occurs in the Collatz application; the algebraic argument
only uses the displayed first-face inequality.

## First-face hypothesis supplied by the actual word

Put k=v_2(A(0)), with A(0) nonzero. The actual first even run has length g
(possibly zero), followed by an odd run of length d. Then

    c_0=2^g-1,   k=g+d,
    c_j=0 for 0<j<d,
    v_2(c_j)>=g for every j>=d with c_j nonzero.

Consequently v_2(A_j)+j>=k for every nonconstant coefficient. Equivalently

    A(2q)/2^k is a formal power series over Z_(2) with odd constant term.

Here Z_(2) means rational numbers with odd denominator. This is a literal
first-block property; no tending-depth or asymptotic premise is used.
For the general statement, the first-face inequality is an explicit hypothesis. The same inversion proof works at theta=2/p for every odd p.

For h_l=A^(-l), inversion in this local ring gives

    v_2([q^j]h_l)+j >= -lk.

Thus every rational truncated value H_(l,n)=[h_l]_(<=n)(theta) has
v_2(H_(l,n))>=-lk whenever it is nonzero. Set H_(0,n)=1.

## Full polynomial and actual-degree bound

For integers r>=1,n>=0 define

    C_(r,n)(Z) = sum_(l=0..r) binom(r,l) (Z-Y)^l H_(l,n).

It is exactly the q-degree-at-most-n projection of
A(q)^(-r)(Z+f(q))^r evaluated at theta. In particular C_(r,n)(Y)=1.
Let m be its actual degree after every exact coefficient cancellation.
The powers (Z-Y)^l are a basis, so H_(l,n)=0 for all l>m. Every
coefficient of C_(r,n) therefore has two-valuation at least -mk.

Clear rational coefficients by any positive integer L and divide the
resulting integral polynomial by its full content g. The primitive
polynomial P has

    P(Y)=L/g != 0,
    v_2(g)>=max(0,v_2(L)-mk),
    v_2(P(Y))<=mk.

For m>0, even the *actual*, rather than merely certified, valuation margin
per degree satisfies

    (v_2(P(Y))-log2 ||P||_1)/m <= k.

For m=0 the positive-clearing primitive polynomial is 1 and has valuation zero.
Allowing r to grow or hoping for degree release does not remove the bound.
It is sharp at n=0: the primitive polynomial is
sign(A(0))^r (Z+c_0)^r, whose value at Y is |A(0)|^r and whose degree is r.
Clearing only selected primes or crediting a pole's raw denominator as new
precision would miss the full-content cancellation above.


The proof uses v2(theta)=1, so the replacement of 3 by any odd p does
not alter it. The sharp n=0 example holds for the integral coefficient
c_0=A(0)-Y. The finite checker is calibration; the local-ring inversion
and full-content argument prove the all-order statement.
