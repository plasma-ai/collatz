---
name: theory/models_computation/pair_trace/L1410_near_return_chains/_proof
desc: "Concatenated near-return words give consecutive positive first descents with fixed valuations, nested low bits and small total drop."
tags: []
sources: []
created: 2026-10-25T00:00:00Z
updated: 2026-12-09T08:21:53Z
---

# theory/models_computation/pair_trace/L1410_near_return_chains/_proof

***

This is the author-recorded proof of
[[theory/models_computation/pair_trace/L1410_near_return_chains/_index|L1410's
near-return chains]]. All logarithms are natural and rho=log(2)/log(3).

## The block word

Fix L>=8 and A with 0<L*rho-A<1/L. As in
[[theory/models_computation/pair_trace/L1409_first_descent_obstruction/_proof|L1409's
construction]], put A_i=ceil(rho*i) for 0<=i<L and A_L=A. The increments
form a word w in {0,1}^L beginning 1,1,0 and ending 1,0, and

~~~text
3^A_i > 2^i (1<=i<L),      3^A < 2^L,      B_L <= (L/3)*3^A,      (1)
~~~

where every x following w for L steps satisfies
T^j(x)=(3^A_j*x+B_j)/2^j with intercepts B_j>=0 and B_0=0. These are
L1409's displays (2), (3) and (6).

## The chain

Let K>k>=1 with K>=2 and k<=L. Any finite parity word is followed by
exactly one residue class modulo two to its length, by the lifting
argument of L1409: adding 2^j to a residue changes the j-th image by an
odd number and so flips its parity. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.) Let r be the residue modulo 2^(KL)
for the word w^K, the K-fold concatenation. Since 2^(KL) is invertible
modulo 3, the numbers r+1+2^(KL) and r+1+2^(KL+1) are not both divisible
by 3. Let m=r+2^(KL)*j, with j in {1,2} chosen so that 3 does not divide
m+1. Then 2^(KL)<=m<3*2^(KL).

Put y_i=T^(iL)(m). For i<K the next L parity bits of y_i are w, so

~~~text
T^j(y_i)=(3^A_j*y_i+B_j)/2^j (0<=j<=L),   y_(i+1)=T^L(y_i).  (2)
~~~

Write delta=L*log(2)-A*log(3)=log(3)*(L*rho-A), so 0<delta<log(3)/L.
Since B_L>0, (2) gives y_(i+1)>3^A*y_i/2^L=exp(-delta)*y_i, hence

~~~text
y_i > exp(-i*delta)*m > 3^(-i/L)*m  (i>=1), y_0=m.         (3)
~~~

The threshold for contraction of the last step is B_L/(2^L-3^A). The
denominator is a positive integer, so by (1) the threshold is less than
(L/3)*2^L. For i<k<=L, (3) gives y_i>m/3>=2^(KL)/3>=2^(2L)/3>(L/3)*2^L,
using 2^L>L. Thus y_(i+1)<y_i. By (1) and B_j>=0, every proper prefix
satisfies T^j(y_i)>=3^A_j*y_i/2^j>y_i. So the first descent of y_i is
exactly L, for every 0<=i<k. Its centered count is

~~~text
c_L(y_i)=A-L/2 > L*rho-1/L-L/2 >= (rho-1/2)L-1.             (4)
~~~

Also y_k<y_(k-1)<...<m, and (3) gives 3^(-k/L)*m<y_k.

## Valuations and low bits

Any x whose first three parity bits are 1,1,0 satisfies x=3 modulo 4
from the first two bits, and T^2(x)=(9x+5)/4 even gives x=3 modulo 8.
Hence v_2(x+1)=2. This applies to m and, because k<K, to y_k, which
begins another copy of w.

For k>=1, y_k is the landing of a block ending in 1,0. With
z=T^(L-2)(y_(k-1)) odd and w'=(3z+1)/2, the relation 2w'=1 modulo 3 gives
w'=2 modulo 3, and 2y_k=w' gives y_k=1 modulo 3. So v_3(y_k+1)=0, while
v_3(m+1)=0 by the choice of j.

Finally m follows w^K and y_k follows w^(K-k). Both therefore follow
w^(K-k), whose residue modulo 2^((K-k)L) is unique. So m is congruent to
y_k modulo 2^((K-k)L).

## Payment consequence

If c_L(x)<=f(x)-f(T^L(x))+C at every finite first descent, apply it at
y_0,...,y_(k-1). Summation telescopes and (4) gives

~~~text
f(m)-f(y_k) >= sum_(i<k) c_L(y_i) - k*C > k((rho-1/2)L-1-C).   (5)
~~~

## Matching an arbitrary fixed modulus

Write the fixed modulus as M=2^J*3^b*q, where gcd(q,6)=1, and set
e=max(b,1). Denote the block coefficients by P=3^A, D=2^L and B=B_L.
Modulo q, F(z)=(P*z+B)/D is a permutation: both P and D are units.
Its order divides q! (decompose the permutation into disjoint cycles).
Take k=q!, with 1!=1, and K=k+1. For arbitrarily large approximants we
have L>=max(J,k). Then F^k is the identity modulo q.

Since D-P is a unit modulo 3^e, F has the unique fixed point
c=B*(D-P)^(-1) modulo 3^e. Choose the residue r of w^K modulo D^K,
and the unique j in {1,...,3^e} such that m=r+D^K*j is c modulo 3^e.
This gives

~~~text
D^K <= m < (3^e+1)*D^K.                                  (6)
~~~

The proof of consecutive first descents used only the lower size bound,
so it applies unchanged. The endpoint y_k is congruent to m modulo q
by F^k=id, and modulo 3^e by the fixed-point choice. It agrees modulo
2^J because both endpoints follow at least one additional word w and
L>=J. Therefore m=y_k modulo M.

The block ends in 1,0, so F(z)=1 modulo 3 for every integral realization
of the block, and the fixed point c is 1 modulo 3. Thus both endpoints
have valuation pair (2,0), including the initial endpoint without a
separate mod-3 adjustment. For finite examples one may use the actual
order k of F modulo q instead of q!, provided k<=L.

## The excluded correction class

Use (6) with fixed M and hence fixed k,K,e. Put s=ell(m), s'=ell(y_k).
Then s=O_M(L) and

~~~text
0 < s-s' <= log(m/y_k) < k*log(3)/L < 1                 (7)
~~~

for all sufficiently large L. The same bound holds for log(x+1)
because adding one reduces the positive logarithmic ratio. The two
valuation pairs and residue labels coincide. By the assumed modulus,

~~~text
f(m)-f(y_k) <= D_0+D_1*(1+s)^p*(s-s')+2 sup|Rem|
            = O_M(1+L^(p-1)) = o(L),                    (8)
~~~

where p<2. But (5) is bounded below by a positive constant times kL
for all sufficiently large L, for every fixed C. This is a contradiction.

At the fixed valuation pair (2,0), log u(x)=log(x+1)-log(4) and
log R(x)=log(x+1)+2log(3/2). A constant shift preserves the stated
modulus on large s, which is the only range (7) uses. Quadratic
polynomials have differences bounded by a constant times
(1+s)*(s-s'); powers of degree less than three have the analogous
bound with some p<2 on large s. Arbitrary coefficients depending on
the valuations and the fixed residue label are harmless, since only
finitely many labels at (2,0) occur. This proves the stated inclusions.

## Scope

The theorem constrains a sufficient block payment for a first-descent
induction. It does not assert that a bound on the surplus M must satisfy
that block payment. For a cubic logarithm the upper bound in (8) is
only O(L), so this comparison does not give a contradiction. Conversely,
the one-sided estimate delta<log(3)/L supplies no matching lower bound
and proves no universal success of a cubic correction. Uncontrolled
oscillation, residue information of growing depth, and other full-unit
functions remain outside the excluded class.

## Finite evidence

The brackets 5/8<rho<7/11, 41/65<rho<53/84, 306/485<rho<359/569 and
15601/24727<rho<16266/25781 have determinant one and larger upper
denominator, which certifies 0<L*rho-A<1/L for L=8,65,485,24727. The
evidence constructs the chains (L,K,k)=(8,2,1),(8,3,2),(8,9,8),(65,2,1),
(65,4,2),(65,8,4),(485,2,1),(485,6,3),(24727,2,1) and checks every
prefix, each first descent, each contraction y_(i+1)*2^L>3^A*y_i, both
valuation pairs and the low-bit agreement with exact integers.
The fixed-modulus extension is separately checked for
(L,M)=(8,24),(65,5),(65,7),(65,27),(65,80),(485,25),(485,35),(485,81),
and (24727,72), including every constituent first descent and the
endpoint congruence modulo M.
