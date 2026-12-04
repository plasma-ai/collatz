---
name: theory/models_computation/L9261_narrow_relations_boundary/_proof
title: "Proof of finite propagation and the Bezout boundary"
desc: "Sylvester identities propagate the gcd; reduced Bezout coefficients give the exact first boundary."
tags: []
sources: []
created: 2026-10-28T22:15:00Z
updated: 2026-10-28T22:15:00Z
---

# Proof of finite propagation and the Bezout boundary

For f in Z[X] write F_j=sum_i f_i w_(i+j) and B_j=sum_i f_i eps_(i+j).
The assumed source equation gives

~~~text
q F_(j+1)-p F_j = q(B_(j+1)-B_j).                         (1)
~~~

Let M_(m,d)[j,i]=eps_(i+j)-eps_i for 1<=j<m, 0<=i<=d. A polynomial
f of degree at most d has m zero shifts exactly when F_0=0 and its
coefficient vector lies in ker M_(m,d). Indeed successive zero F values
force equal B values in (1); conversely equal B values propagate F_0=0.

## Gcd propagation

Let h be the primitive integer gcd, e=deg h, d=max(deg f,deg g), and
n=d-e. Nonproportionality implies n>=1. If necessary replace the
lower-degree member by its sum with the other member. This is an
invertible constant change of the pair: both members then have degree d,
while their gcd and zero shifts are unchanged.

The coprime quotients f/h and g/h have degree n. The map
(U,V) -> U(f/h)+V(g/h), for deg U,deg V<n, is an isomorphism over Q onto
polynomials of degree less than 2n. Injectivity follows from coprimality:
U(f/h)=-V(g/h) forces g/h to divide U, hence U=V=0. The dimensions agree.

Thus every X^s h, 0<=s<2n, is a rational linear combination U_s f+V_s g
with multiplier degrees less than n. Multiply these identities by X^t
for 0<=t<=m-n. All multiplier degrees remain at most m-1, so their
evaluations on w vanish. The covered shifts s+t form the entire interval

~~~text
sum_i h_i w_(i+j)=0,     0<=j<L,       L=m+d-e.            (2)
~~~

When d=m, these relations cover the source prefix of length 2m. For d<m
the length is m+d; zero padding does not create additional shifts.

If e=0, h is a unit and (2) implies w_0=0. If h(rho)=0, Gauss's lemma
gives h=(qX-p)h_1 with h_1 in Z[X]. Equation (1) then shows that
(X-1)h_1 annihilates eps at every shift in (2).

If h(rho)!=0, the integer q^e h(rho) is nonzero. Applying (2) at j=L-1
and using the assumed error bound gives

~~~text
kappa rho^(L-1) |h(rho)| <= A'||h||_1,
kappa <= A'||h||_1 q^e rho^(-(L-1)).                       (3)
~~~

For d=m this says
e log p >= (2m-1)log rho+log(kappa/(A'||h||_1)).
The factor norm is essential. No lower bound proportional to m for e
alone follows without controlling it.

## Complete denominator at the first boundary

Suppose now deg f=deg g=J+1 and the pair is coprime. The same Sylvester
argument gives unique A,B in Q[X], deg A,deg B<=J, satisfying Af+Bg=1.
Let c be the lcm of every coefficient denominator, and set a=cA, b=cB.
An integer constant c' represented with these degree bounds has
coefficients c'A,c'B, by uniqueness. Hence c is the least positive
integer constant represented with the specified bounds.

With e0,f*,g* as in the statement, the coefficient of X^(2J+1) in
af+bg=c gives a_J f*+b_J g*=0. Since f*,g* are coprime integers, there
is an integer t with a_J=t g*, b_J=-t f*.

The polynomial phi=g*f-f*g is nonzero, has degree at most J, and has
J zero shifts. In the evaluation of af+bg on w, all shifts less than J
vanish. Therefore

~~~text
c w_0 = t (phi.S^J w).                                   (4)
~~~

Apply (1) to phi at j=J-1. Its source value there is zero and its digit
columns are constant through J-1. It follows that

~~~text
phi.S^J w = sum_i phi_i(eps_(i+J)-eps_i) = Delta.          (5)
~~~

Equations (4)-(5) prove the boundary formula. If w_0!=0, neither t nor
Delta vanishes. One further use of (1), at j=J, gives q|p Delta whenever
the integer endpoint through 2J+1 is available. Thus q|Delta. The bounded
alphabet gives |Delta|<=A0||phi||_1.

For deg f=J and deg g=J+1, the reduced identity instead has deg A<=J
and deg B<=J-1. If each member has J zero shifts, the same evaluation
gives c w_0=a_J F_J. An extra zero shift for g is not needed.

These are exact identities, not universal supply estimates. In particular,
the incompatibility of A0||phi||_1<q with a nonzero boundary gives a valid
conditional exclusion strategy. The identity does not prove this further
inequality, nor show that every possible further inequality is unavailable.

## A bounded-alphabet gcd restriction

Suppose a primitive h of degree e annihilates w at L shifts, L>=e+1,
and reduces modulo a prime ell>A0 to a nonzero constant. Commuting its
annihilation with (1) gives h(S)Delta eps=0 at shifts 0,...,L-2.
Modulo ell, each Delta eps_j is zero. Since |Delta eps_j|<=A0<ell,
eps_0,...,eps_(L-1) are constant. The first e+1 digits are constant, so
w_i=rho^i w_0 for 0<=i<=e. Consequently h(rho)w_0=0.

Thus this gcd case is impossible when h(rho)w_0!=0. For binary digits,
gcd(h_1,...,h_e)>1 supplies such a prime, because h is primitive.
When d=m in (2), L=2m-e>=e+1, as e<=m-1.

For example h_e=(59X-112)^e has

~~~text
h_e(243/128)=128^(-e),       ||h_e||_1=171^e,
|243/128-112/59|=1/7552.
~~~

This family attains the elementary nonzero rational-evaluation bound at
every degree while its root stays a fixed distance away. Degree and
integrality alone do not improve (3) by forcing exponential root proximity.
On an actual long binary annihilating window the family is excluded by
the preceding lemma with ell=59. Primitive nonconstant coefficient content
equal to one remains outside this restriction.

## Finite ordinary controls and verification record

For the ordinary ternary source 3b'=4b+eps, eps in {0,1,2}, from b_0=1,
the values w=b+eps begin 3,3,3,6,6,9,12,15,21,27,36,48,66. The polynomial
X^3-X-1 annihilates shifts 0,...,8 and fails at 9: 66 differs from 36+27.
It evaluates to 1/27 at 4/3. This permits finite nontrivial gcd cases
without permanent recurrence. The retained pairwise gcds include this
polynomial and its products with powers of X.

The four retained coprime pairs yield the following boundary data. Their
inputs and fresh checks are linked from the owning research evidence.

| b_0 | J | c | t | Delta | w_0 |
| --- | --- | --- | --- | --- | --- |
| 1 | 30 | 2445 | -1 | -7335 | 3 |
| 1 | 42 | 1628347 | 1 | 4885041 | 3 |
| 106 | 30 | 863220 | -72 | -1294830 | 108 |
| 106 | 42 | 270041044403 | 36 | 810123133209 | 108 |

In the third row the leading coefficient gcd is two. There is no extra
factor e0 in c w_0=t Delta. Coprimality and q-divisibility alone therefore
give no contradiction on these infinite ordinary sources.

The proof and finite computations are author-recorded. No whole-statement
independent verification is claimed. The proof is algebraic except where
ordinary integrality or the real error bound is explicitly used; positive
ordinary capture requires additional inputs beyond these identities.
