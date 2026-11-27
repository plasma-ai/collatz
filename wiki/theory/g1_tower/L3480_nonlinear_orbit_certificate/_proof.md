---
name: theory/g1_tower/L3480_nonlinear_orbit_certificate/_proof
title: Proof of the nonlinear orbit-value certificate
desc: Exact polynomial factorization, even-count convolution, and a finite positive-orbit bound.
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# Proof of the nonlinear orbit-value certificate

***

This proves
[[theory/g1_tower/L3480_nonlinear_orbit_certificate/_index|L3480's finite certificate statement]].
All series identities below can be read modulo q^(M+1).

## Orbit identity and factorization

Write y=(p-2)x+e. An odd step sends y to py/2, and an even step sends
y to (y+e)/2. At odd step n, y=Y_n is even. The e_n=E_n-E_(n-1)
even steps since the preceding odd step give

    2^e_n Y_n = pY_(n-1)/2 + e(2^e_n-1).

Thus W_n=2^E_n Y_n/2 is an integer divisible by 2^E_n and

    2W_0=N+e c_0,       2W_n=pW_(n-1)+e c_n,
    (2-pq)W=N+e f.                                      (1)

Let P(q,z)=sum_(k=1)^D A_k(q)z^k and put

    S(q)=sum_(k=1)^D A_k(q) sum_(j=0)^(k-1) f(q)^(k-1-j)(-eN)^j,
    X(q)=W(q)S(q).

Factoring the difference of powers gives

    P(q,f)-P(q,-eN)=(f+eN)S=e(2-pq)X.                   (2)

Since P(q,-eN) has degree at most L and the window of P(q,f) vanishes,

    2X_n=pX_(n-1)       for L<n<=M.                     (3)

Truncating (2) at degree L gives

    B-P(q,-eN)=e(2-pq)X_(<=L)+e p X_L q^(L+1).

Evaluation at q=2/p and multiplication by p^L give

    C=-e 2^(L+1)X_L.                                   (4)

This uses polynomial evaluations only. No evaluation of the infinite W series
at 2/p in either completion is required.

## The extra divisibility

Every nonzero c_n has valuation exactly E_(n-1), since
c_n=2^E_(n-1)(2^(E_n-E_(n-1))-1). Each monomial contributing to a
coefficient of W f^(r-1), r<=D, therefore has valuation at least

    E_n0 + sum_(i=1)^(r-1) E_(ni-1).

Define sigma_D(m) by minimizing that expression over r<=D and partitions of m.
It is nondecreasing in m: any partition of m+1 can have one positive coordinate
reduced by one, which does not increase any E term, and produces a partition
of m. Coefficients of A_k have nonnegative valuation, as do powers of the
integer N. Thus X_M is divisible by 2^sigma_D(M-L).

At least one part of a partition of m into r<=D parts is at least ceil(m/D).
Its contribution is at least E_(ceil(m/D)-1), proving the simpler lower bound.
Equation (3) gives

    2^(M-L)X_M=p^(M-L)X_L.

Since p is odd, (4) is divisible by 2^(M+1+sigma_D(M-L)).
Zero coefficients and a zero certificate satisfy this statement as well.

## A finite bound at the real place

Now take e=1. All W_n are positive, and (1) gives
W_(n-1)<=(2/p)W_n. Put q_0=2/p, F_L=f_(<=L)(q_0), and
alpha_L=N+F_L>=2. The same recurrence telescopes to

    2^(L+1)W_L=p^L alpha_L.                             (5)

Taking absolute values term by term in X_L, using W_(L-i-u)<=q_0^(i+u)W_L,
and using nonnegativity of the coefficients of f, gives

    |X_L| <= H W_L (sum_(i>=0)q_0^i)
                 sum_(k=1)^D sum_(j=0)^(k-1) N^j F_L^(k-1-j).

For every k the inner sum is at most alpha_L^(k-1), by the binomial theorem.
The sum over k is strictly less than 2 alpha_L^(D-1), because alpha_L>=2.
The geometric factor is p/(p-2). Combining with (4) and (5) proves

    |C| < (2p/(p-2)) p^L H alpha_L^D.                   (6)

Let t_L=L+E_L. Along the real finite orbit,
y_t/(p^O(t)/2^t) stays fixed on odd steps and is multiplied by 1+1/y_t
on even steps. Consequently

    alpha_L=N product_(even s<t_L)(1+1/y_s).

If the orbit values before t_L are distinct, the y_s in this product are
distinct integers at least 2. There are at most t_L such factors. Ordering
them and comparing with 2,3,...,t_L+1 gives

    alpha_L <= N product_(j=2)^(t_L+1)(1+1/j)
             =N(t_L+2)/2 <= N(t_L+1).                  (7)

This proves the stated bound. In particular, no summability of 1/y_s over
the infinite orbit was assumed.

## Conditional exclusion and primitive content

For a divergent positive orbit, all values are distinct: a repeated value
would make its deterministic future periodic. Also Y_L>=2. The finite
identity 2^t_L Y_L=p^L alpha_L and (7) imply

    2^(t_L+1) <= p^L N(t_L+1),

and hence t_L=O_p(L+log N). For fixed p,D,N, (6)-(7) give

    log2 |C| <= L log2 p + log2 H + O_(p,D,N)(log L)

whenever C is nonzero. Therefore, for fixed D and
M=(D+1-epsilon)L+O(1), cofinally many nonzero certificates with
log2 H<=cL+o(L), c<D+1-epsilon-log2 p, are impossible. The missing input
is exactly that short nonzero family. A larger degree increases the allowed
height but also changes the kernel whose small vectors must be constructed.

All denominators were cleared by p^L, which is odd. If
G=gcd(a_1,...,a_D,b)>0, the primitive certificate C/G has the valuation lower
bound M+1+sigma_D(M-L)-v2(G), and (6) divided by G is its size bound.
Removing content cannot invalidate the comparison: odd content improves it,
and powers of two reduce the precision and the height by the same number of
bits. The proof never assumes that an observed content is uniformly present.
