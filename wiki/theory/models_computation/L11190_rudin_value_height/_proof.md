---
name: theory/models_computation/L11190_rudin_value_height/_proof
title: "Rudin value certificates and the complete source price"
desc: "A six-monomial certificate proves the quadratic value bound; the linear calibration retains original charts, endpoints and primitive content."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T09:24:48Z
---

# Rudin value certificates and the complete source price

***

The argument uses the exact polynomial certificates in the
[retained evidence](../../../research/models_computation/source_arithmetic_tools/mahler/evidence/_index.md).
It imports no lifting or regular-singularity premise.

Let r_n=(-1)^popcount(n & (n>>1)), s_n=(-1)^n r_n, and let R,S be their
generating series. The digit identities give

    R(z)=R(z^2)+z S(z^2),   S(z)=R(z^2)-z S(z^2).

For beta=q/p in (0,1), with q=2^a and p odd, these series converge in Q_2.
All values in this note mean that completion. Real estimates below are on
rational matrices and polynomial coefficients, not on a supposed equality
between real and dyadic series values.

## 1. Linear calibration for the source ledger

The linear independence and structured-source exclusion are recorded as
L1568. The following calculation is retained to make the complete source
ledger self-contained; this card's theorem is the quadratic estimate in
section 2.

For F=(1,R,S)^T take the following integer polynomial rows:

    Q0=(-2-2z^2,              1-z^3,                     1+z^3),
    Q1=(-2-2z^2+8z^3,        2-z-z^2-2z^3,              -z+z^2),
    Q2=(2+2z^2-4z^3+8z^5,    -2+z+z^2-2z^4,            z-z^2-2z^3+2z^4).

The exact orders of Q_i F are 12,11,12. These are finite coefficient
checks of the displayed digit recurrence. The row degrees are 3,3,5,
their coefficient l1 norms are 8,20,28, and

    det Q(z)=16 z^11.

The last equality can also be checked without expanding the determinant:
replace its first column by QF. This preserves the determinant since F_0=1,
and proves divisibility by z^11. Its degree is at most 3+3+5=11, and its
value at 1 is 16. These facts prove the polynomial identity.

The transfer A(z)=diag(1,B(z)), where B has rows (1,z),(1,-z),
has determinant -2z. Write
t=2^k, W=beta^t and A_k=A(beta)...A(beta^(2^(k-1))). For every nonzero
b=(b0,b1,b2) in Z^3, h=b A_k is nonzero. Since Q(W) is invertible, some
two of its rows together with h have a nonzero determinant D_b. Every
entry lies in Z[1/p], hence in Z_2.

Multiplying this matrix by F(W) gives first entry
L=b0+b1 R(beta)+b2 S(beta), and the other entries have valuation at least
11at. Replacing column zero by this product, or expanding the determinant
along that column, therefore proves

    v2(D_b) >= min(v2(L),11at).                         (1)

The cofactor entries are all 2-integral. There is no leading-coefficient
noncancellation assumption in (1), and the chosen pair may depend on b,k.
Using the worst pair makes the bound uniform over that choice.

The denominator of h divides p^(t-1). If the selected row degrees are
e_i,e_j, then

    N_b=p^[(t-1)+(e_i+e_j)t] D_b

is a nonzero integer, and its exponent is at most 9t-1. At the real
rational beta, the maximum absolute row sum of A(beta^(2^l)) is
1+beta^(2^l). Thus

    ||h||_1 <= ||b||_1 product_(l<k)(1+beta^(2^l))
             = ||b||_1 (1-beta^t)/(1-beta)
             <= ||b||_1 p/(p-q).

The determinant is bounded by the product of its row l1 norms. Hence,
putting H=||b||_1,

    0<|N_b| <= [560 H/(p-q)] p^(9t).                  (2)

Combining (1),(2) gives the effective theorem

    if (q^11/p^9)^t > 560 H/(p-q), then
    v2(b0+b1 R(beta)+b2 S(beta)) < 11at.              (3)

In particular q^11>p^9 implies Q-linear independence of 1,R(beta),S(beta).
The exact power comparison holds at (q,p)=(128,243),(8,9),(2048,2187).
It fails at (2,3). No conclusion about 3/2 follows from this certificate.

The first power of two t satisfying (3) is an effective O(1+log H)
valuation bound; its constants depend only on the displayed ratio and
the fixed certificate, not on b or the propagation depth.

## 2. A nonlinear value theorem

Set G=(1,R,S,R^2,RS,S^2)^T. Its transfer is the direct sum of 1, the
two-by-two matrix above, and

    [[1, 2z, z^2], [1, 0, -z^2], [1, -2z, z^2]].

It is an integer polynomial matrix of degree 2 and determinant 16z^4.
Its maximum real row l1 norm at z in [0,1] is at most (1+z)^2.

The six rows in `rudin_value_certificates.json`, under its `quadratic` key, have degree 8, residual
orders at least 48, norms

    1268,1332,1544,1568,3032,15302,

and determinant -1063157760 z^48. The same column replacement proves
the determinant identity from the finite residual checks, degree sum 48
and exact determinant at z=1. No all-order degree pattern is needed.
The certificate was constructed from the saturated integer kernel of the
48-by-54 coefficient matrix and integer lattice reduction. Its proof uses
only the retained rows and their exact checks; no reduction heuristic is
a premise.

Let C=149614943796412416, the product of the largest five row norms.
For any nonzero P in Z[X,Y] of total degree at most 2 and coefficient
norm H, the same argument chooses five rows completing its nonzero
propagated coefficient vector. The complete odd denominator exponent is

    2(t-1)+5*8t=42t-2.

The real transfer bound is (p/(p-q))^2. Clearing that denominator yields
a nonzero integer of absolute value at most

    C H p^(42t)/(p-q)^2.

Consequently

    if (q^48/p^42)^t > C H/(p-q)^2, then
    v2(P(R(beta),S(beta))) < 48at.                    (4)

This proves both nonvanishing and an explicit height bound. At 128/243,
q^48/p^42=2^336/3^210=(256/243)^42>1. The other two requested ratios
also pass by exact integer comparison. The margins per t are about
3.1579,10.8631,62.0210. The 3/2 comparison is negative.

This is a bounded-degree nonlinear theorem; no claim of algebraic
independence in unbounded degree is made. An arbitrary number of summands
from this six-monomial space is allowed after collecting coefficients and
charging the resulting H. A zero polynomial after collection is excluded
from its hypothesis. This does not cover an increasing number of independent
functions or monomials.

## 3. Original chart, endpoint, and primitive content

Fix one ordinary original x>0. Use the three chart triples

    (p,q,Delta,A,B)=(243,128,36,115,251),
                    (9,8,2,1,5),
                    (2187,2048,128,139,2363),
    y0=(A*x+B)/Delta.

Assume its complete path satisfies

    q*y_(i+1)=p*y_i+(p-q)e_i,   e_i=(1-r_i)/2,

and Delta*y_i is integral at every endpoint. The actual native parity
guards are additional assumptions on applications. They are not inferred
from this affine recurrence. For an infinite path the complete telescoping
identity gives

    R(beta)=p(2*y0+1)/(p-q).

Thus the unchanged source supplies the nonzero integer coefficient vector

    b(x)=(-p(2*A*x+2*B+Delta), Delta(p-q), 0),         (5)

which contradicts (3). No S(beta) premise is needed.

For a finite Rudin prefix of length N, the complete identity, including
the actual nonunit endpoint y_N, gives

    b(x).F(beta)
      =-2p beta^N [Delta*y_N + Delta*(p-q)/p
                            *sum_(i>=0)e_(N+i) beta^i].

It has valuation at least aN+1. All terms in the bracket are 2-integral.
If g=gcd(b0,b1), its primitive coefficient vector has valuation at least
aN+1-v2(g); its exact H is ||b||_1/g. Both changes are charged.

There is also a literal primitive affine-in-x consumer. For a chosen pair
of certificate rows, the integer N_b above is a linear polynomial
A_k*x+B_k with integer coefficients, because b(x) is linear and its whole
chart denominator was cleared in (5). At least one of the three row pairs
has N_b(x)!=0. If N>=11t and t satisfies (3) with the raw H=||b(x)||_1,
then

    v2(N_b(x))>=11at,       0<|N_b(x)|<2^(11at).

Dividing the entire coefficient content g_k=gcd(A_k,B_k) leaves the same
original and a primitive nonzero a_k*x+b_k. Its valuation threshold is
11at-v2(g_k), and its absolute value is strictly smaller than that power
of two, since g_k>=2^v2(g_k). This is exactly the paid integer contradiction.
No individual odd content is assumed absent or borrowed from another row.

The finite bound forbids this prescribed prefix at length 11t, with
t=O(1+log(x+1)). It is uniform in the original, within this prescribed tape.
The four signed 2-kernel states +/-R,+/-S obey the same estimate after
changing the coefficient vector. Arbitrary native words are not acquired.

There is a sharper norm estimate for this source row: its constant entry
is unchanged by the transfer, while the other entries have total norm at
most Delta*p. Thus every selected cleared determinant also satisfies

    |N_b(x)| <= 1120 (|A*x+B|+Delta) p^(9t).          (6)

For a GE history whose word starts at its true root s with this prescribed
Rudin tape, y0=115s-9 and the raw coefficient norm is 55890s-4016.
Here Delta=1 and |y0|+1=115s-8<=115s. Let T(H) be the first power of
two satisfying

    (128^11/243^9)^T > 1120*115*2^H.

The history has B<11T(bitlen(s)). Thus the deliberately loose explicit
credit g(H)=2200T(H)+12 satisfies the complete RC inequality

    (200-100log2(243/128))*B-105r
       <= g(bitlen(s))+100log2(s)-12

on this restricted root/tape class. It uses r>=0 and log2(s)>=0. This is
a real consumer of the source estimate, but it covers only the stipulated
Rudin-at-root class. It is not the universal GE_bin root-credit theorem.
Starting the prescribed suffix later requires paying its entry and shift.

## 4. Shifts are paid

For the ordinary suffix starting at j let
R_j=beta^(-j)(R-R_<j) and similarly S_j, where U_R=p^j R_<j and
U_S=p^j S_<j are integers. For P of degree <=d<=2 define

    B_j(X,Y)=q^(dj) P((p^j X-U_R)/q^j,(p^j Y-U_S)/q^j).

This is a nonzero integer polynomial of degree <=d. Its norm is bounded by

    ||B_j||_1 <= ||P||_1 [p^j(1+p/(p-q))]^d.

Apply (3) or (4) to its exact primitive coefficient vector. If g_j is its
whole coefficient gcd, then

    v2(P(R_j,S_j))=v2(g_j)-daj+v2((B_j/g_j)(R,S)).

This gives a uniform explicit estimate with the full O(j) coefficient bill.
It does not give a shift-free bound when j grows with the cancellation scale.

## 5. Counterexample tests and scope

The `rudin_values` evidence leg checks the six-row certificate, exact determinants at
four additional rational integers, 33 direct modular value bounds,
15 finite complete rational-chart endpoint/content calculations, and
54 fully cleared primitive affine determinant forms across the three
ratios. The finite sources change with the horizon in those
calibrations; the proof itself keeps one x throughout. Native parity
guards are not claimed for these 15 affine-chart test cases.

A positive finite zero filter remains possible even on a Rudin prefix:
e0=0, y0=q, y1=p gives q*y1-p*y0=0. The corresponding collected value
polynomial is identically zero, so (3) does not apply to it. A nonzero
filter coefficient vector alone is not the hypothesis of (3) or (4).

The signed 3x-1 cycles through 5,17 and quinary cycles through 13,17 have
periodic native tapes. They do not satisfy this prescribed aperiodic
Rudin transfer/certificate hypothesis. Positivity is not used in the
value theorem itself; it is not offered as the reason those controls escape.
For a rational periodic generating function, low-degree relation rows
prevent an all-directions positive certificate of this kind.

The quadratic Thue source is not R or S: its q^(k(k-1)/2) coefficients
and two-variable branching system are different. L11180 rules out its
regular fixed-q finite recovery, and the current proof needs precisely
such a fixed-dimensional transfer (or a new paid replacement). The new
certificate supplies none for that source. No R_*-credit theorem over
arbitrary GE words, other native acquisition, full L527 reset theorem,
or all-orbit occurrence result follows.
