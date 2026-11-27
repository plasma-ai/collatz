---
name: theory/g1_tower/L3382_fixed_auxiliary_shift_obstruction/_proof
desc: |
  Two local series, exact reset conductors, and an invertible change of
  binary-form variables control all content of a fixed auxiliary.
tags: []
sources: []
created: 2026-10-26T11:50:00Z
updated: 2026-10-26T11:50:00Z
---

# theory/g1_tower/L3382_fixed_auxiliary_shift_obstruction/_proof

***

Write alpha=log2(3). All constants implicit in O_P may depend on the
one fixed polynomial P. No bound uniform in a growing polynomial
family is asserted.

## The exact reset and certificate interfaces

For d>=2 let f_d(Y)=3^d(Y+1)/2^(d+1). Composing three copies at
each depth 2,...,k+1 gives

~~~text
Y_k=(3^D Y+E)/2^K,
D=3k(k+3)/2, K=3k(k+5)/2, E=E_k>0.
~~~

The empty composition has D=K=E=0. One reset updates
E to 3^d(E+2^K), D to D+d, and K to K+d+1. In particular E is odd
for k>=1. The offset 3^d/(3^d-2^(d+1)) lies in (1,9], so

~~~text
0<E<9*3^D,   2^K<3^D,   Y_k+9<=(Y+9)3^D/2^K.        (1)
~~~

The first two inequalities also follow by induction on resets.
Every prefix of one actual realization retains the same positive integer Y.

For delta as on the claim card, direct coefficient comparison gives

~~~text
H(y)=1+p^2 y+p^4 y^2+p^6 y^3 H(py),  p=2/3.           (2)
~~~

If all resets of the infinite staircase are integral, the finite
composition congruences give H(2)=-Y in Q_2: the partial-sum error
has binary valuation at least K, and K tends to infinity. Equation (2)
then gives H(y_k)=-Y_k at every plateau exit, where y_k=2p^k.

Put a=deg_y P and b=deg_w P>=1. Expand

~~~text
P(y,w)=sum_(j=0..b) P_j(y)w^j,
q_(j,k)=3^(ak)P_j(y_k) in Z,
A_k(Y)=sum_(j=0..b) q_(j,k)(-3^D Y-E)^j 2^(K(b-j)).   (3)
~~~

This is an integer polynomial. Where it is nonzero, let G_k be its
positive coefficient gcd and Q_k=A_k/G_k. If P(y_k,H(y_k)) is nonzero,
an actual infinite realizer satisfies

~~~text
v2(Q_k(Y))=bK+v2(P(y_k,H(y_k)))-v2(G_k)=V_k.
~~~

Since Y>=1, its nonzero integer value gives
2^V_k<=|Q_k(Y)|<=||Q_k||_1 Y^b. A separate sufficient
nonvanishing condition is that all coefficients of Q_k have one sign.
It may be checked after eliminating Y_k; no root is discarded.

The ternary information is available before full division too. If
A_k(0) has ternary valuation c<D, then A_k(Y) has that same valuation
for every integer Y. If 3^D divides A_k(0), then it divides A_k(Y).
Indeed all nonconstant coefficients in (3) are divisible by 3^D.
This is the actual endpoint's ternary conductor, not a generic
S-unit estimate.

## The two residual series have finite orders

For every integer j, writing s for its residue in {0,1,2},

~~~text
delta(j)=j^2/6+3j/2+s(3-s)/6.
~~~

Consequently both complex power series

~~~text
H(y)=sum_(j>=0) p^delta(j)y^j,
J(u)=-sum_(j>=1) p^delta(-j)u^j
~~~

are entire and nonpolynomial. An entire function algebraic over C(y)
is a polynomial: in a polynomial relation, the usual polynomial-root
bound bounds the function by a power of |y| outside a large disk;
Cauchy's coefficient estimate then kills all sufficiently high Taylor
coefficients. To see the root bound directly, divide the relation by
its leading coefficient in the function. If a root has modulus greater
than 1 plus the largest modulus of the other coefficients, its leading
term is larger than the sum of the remaining terms, a contradiction.
The coefficient ratios are polynomially bounded outside a large disk.

Thus neither entire function is algebraic. In particular the following
two formal residuals are nonzero and have finite orders T and L:

~~~text
P(y,H(y))=c_T y^T+O(y^(T+1)),
u^a P(1/u,J(u))=c_L u^L+O(u^(L+1)).                  (4)
~~~

Here T,L>=0 and c_T,c_L are nonzero rational numbers. This assertion
concerns formal series; it is not an irrationality statement about a
particular evaluated H(y_k).

All coefficients of the first residual are 2-adically integral.
For sufficiently large k its first term is uniquely least in binary
valuation, giving

~~~text
v2(P(y_k,H(y_k)))=T(k+1)+v2(c_T)=O_P(k).              (5)
~~~

For example k+1>v2(c_T) suffices. It proves eventual nonvanishing.

## The ternary content is only linear

Let h_k=-E_k/2^K_k, the negative exit of the rational start zero.
Its ternary valuation is exactly k+1 for k>=1. At each last reset,
the previous rational exit has positive ternary valuation, so adding
one gives a ternary unit and multiplying by 3^(k+1) gives this value.
All denominators are powers of two.

Run (2) backward m times. For fixed m and k>m,

~~~text
h_k=-sum_(j=1..3m) p^delta(-j)y_k^(-j)
       +p^delta(-3m)y_k^(-3m)h_(k-m).                (6)
~~~

Its last term has ternary valuation
(3m+1)k-delta(-3m)-m+1. This identity is finite. No convergence
of J in the ternary metric is presumed.

Choose 3m>L. Put u_k=1/y_k, so v3(u_k)=k. The first term of
the second residual in (4), computed using this fixed truncation of
J, has uniquely least valuation Lk+v3(c_L) for all sufficiently large k.
Replacing the truncated J by h_k changes
u_k^a P(1/u_k,J) by a term of strictly larger valuation, by (6).
Here u^a P(1/u,w) has integer coefficients and nonnegative u powers;
both values substituted for w are ternary integers for large k.
It follows that

~~~text
v3(A_k(0))=Lk+v3(c_L)=O_P(k).                        (7)
~~~

Indeed A_k(0)=2^(bK+a(k+1))u_k^a P(1/u_k,h_k), and the
factor of two is a ternary unit. This valuation is eventually less
than D. All other coefficients of A_k are divisible by 3^D, so
v3(G_k) equals (7).

## Binary and outside-prime content

The coefficient of Y^b in A_k is (-1)^b q_(b,k)3^(bD).
If i_0 is the lowest nonzero power of y in P_b(y), its uniquely
least binary term gives

~~~text
v2(q_(b,k))=i_0(k+1)+v2([y^i_0]P_b)=O_P(k).
~~~

Thus 0<=v2(G_k)<=v2(q_(b,k))=O_P(k).

For a prime ell other than 2 and 3, homogenize (3) to degree b.
It is the binary form sum_j q_(j,k)U^j V^(b-j) after the change

~~~text
U=-3^D X-E Z,   V=2^K Z.
~~~

This change and its inverse are integral over Z_ell: its determinant
is -3^D 2^K, an ell-adic unit. They therefore preserve the minimum
valuation of the coefficient tuple. The outside-{2,3} part of G_k
equals that of gcd_j q_(j,k). For k>=2, 0<y_k<1, and

~~~text
|q_(j,k)|<=3^(ak)||P||_1.
~~~

Since q_(b,k) is eventually nonzero, the outside part of G_k is at
most 3^(ak)||P||_1. Together with (7) and the binary bound, this proves

~~~text
log2 G_k=O_P(k).                                    (8)
~~~

## Ordinary height and the margin

The leading coefficient in (3) has modulus at least 3^(bD) for
all sufficiently large k, because q_(b,k) is a nonzero integer.
The other direction follows from (1) and the bound on q_(j,k):

~~~text
3^(bD)<=||A_k||_1<=3^(ak)||P||_1 (b+1)10^b 3^(bD).
~~~

Hence log2 ||A_k||_1=b alpha D+O_P(k). Divide by the complete G_k
using (8), and combine with (5):

~~~text
log2 ||Q_k||_1=b alpha D+O_P(k),
V_k=bK+O_P(k),
(V_k-log2 ||Q_k||_1)/b
   =K-alpha D+O_P(k)
   =-(3/2)(alpha-1)k^2+O_P(k).
~~~

The negative quadratic coefficient proves the claim. The implied
constants need not remain bounded when P changes, which is exactly
why this proof says nothing adverse about a growing auxiliary family.
