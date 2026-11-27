---
name: theory/spine_potential/paid_excursion/L12944_derivative_invariant_quadratic_source/_proof
title: "L12944: Proof"
desc: "Geometric derivative invariance retains offset cost."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# L12944: Proof

***

For shortcut T(x)=x/2 at even x and (3x+1)/2 at odd x, fix one
positive integer m. Put X_n=T^(4n)(m), O_n equal to the number of odd steps
before time 4n, p_n=3^(O_(n+1)-O_n), and

    16X_(n+1)=p_n X_n+b_n,  Y_n=X_n/3^O_n,  g_n=b_n/3^O_(n+1).

The full linear carry matrix at height h and width K has raw entries

    Araw_(i,j)=b_(i+j)3^(O_(i+K+1)+O_j-O_(i+j+1)), i<h, j<=K.

Dividing each row by its full nonzero integer gcd gives A(h,K); a zero row
remains zero. These equations are equivalent to sum_j c_j3^O_j g_(i+j)=0.
The original linear value is phi(c)=sum_j c_jX_j, with endpoint X_(h+K).

The coefficient stopping time sigma(m) is the first u>=1 with 3^o_u<2^u.
A positive coefficient survivor means sigma(m)=infinity. Every local word,
state and endpoint below belongs to this same original.

The transport rows and Q_i are those of L12940.

For a homogeneous quadratic P in the transported coordinatesz_j(i)=3^O_j Y_(i+j),
    Q_i=P(z_0(i),...,z_K(i)),
    a_j=3^O_j/16^j,

add the K+1 linear coefficient constraints D_a P=0 to the actual quadratic
transport rows. These constraints say P(z+t a)=P(z) identically. In particular,
with the literal affine offsets

    v_j=X_j-m a_j=B_(4j)/16^j >= 0,

the original source is exactly P(X)=P(v). This is not an evaluation at a new
source. The price

    |P(X)| <= sum_(j<=k) |c_jk| v_j v_k                  (DP)

retains every actual offset and removes the explicit factor m squared from
the elementary envelope. Also v_j <= (81/16)^j-1, by composing the odd affine
branch as the largest nonnegative intercept. The coefficient size can increase
when D_a P=0 is imposed; that increase is not free.

For any homogeneous degree d>0
polynomial P with D_a P=0, write the length-K block word at start i as w_i.
The affine formula has

    z(i)=3^(-O_i)(a X_i + delta_(w_i)),
    Q_i=3^(-d O_i) P(delta_(w_i)).

Here delta_w is a finite vector determined by the literal local word and the
fixed original column weights. If transport Q_i=16^(-di) Q_0 holds for
0<=i<=h and w_i=w_k for i<k, then Q_0!=0 would imply

    3^(d(O_k-O_i))=16^(d(k-i)),

which is impossible. Thus a nonzero-source derivative-invariant relation
requires all h+1 local words to be distinct; in particular h+1<=16^K. This
restriction does not exclude K of order sqrt(h), and gives no coefficient
bound. It does exclude persistence at fixed width.
For a polynomial in characteristic zero, D_a P=0 is equivalent to
P(z+t a)=P(z) for every t. In the affine formula,
delta_(w,j)=3^O_j B_(w,j)/(16^j 3^(local odd count through j)), so the
same local word gives exactly the same delta vector. The prime factors 2
and 3 are retained in the repeated-word comparison; no equality of distinct
odd cores is used.
