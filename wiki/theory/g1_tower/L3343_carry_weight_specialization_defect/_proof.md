---
name: theory/g1_tower/L3343_carry_weight_specialization_defect/_proof
desc: |
  A transverse simple defect, its exact repetition in residue blocks, and explicit specialized Pade pairs prove the multiplicity and image statements.
tags: []
sources: []
created: 2026-10-26T21:30:00Z
updated: 2026-10-26T21:30:00Z
---

# theory/g1_tower/L3343_carry_weight_specialization_defect/_proof

***

All polynomial kernels in this proof are over Q or Q(x), as indicated.
A pair (P,B) of order N satisfies Pf-B=0 modulo q^N; its degree is
max(deg P,deg B). For a degree bound n<N, B is the truncation of Pf
through degree n. Thus the only constraints on P are the coefficients
of q^k for n<k<N. Evaluating a pair at a nonzero rational q0 gives a
vector in Q^2, not its value at an assumed integer bank.

## A simple root specific defect

For H_x=q^3+x q^4+x^2 q^6+x^3 q^9, degree four and order ten give

    T(x) = [0    x   1   0   0]
           [x^2  0   x   1   0]
           [0   x^2  0   x   1]
           [0    0  x^2  0   x]
           [x^3  0   0  x^2  0].

Expansion gives det T=-x^6(x-2). At x=2 a right kernel vector and
a left kernel vector are

    v=(2,1,-2,-4,4)^t,       w=(4,-4,-2,1,2)^t.

The rank is four. In particular,

    T(x)v=(x-2)(1,2(x+1),x-2,-2x,2x^2)^t,
    w^t T'(2)v=-8.

If a first-jet lift v+(x-2)u existed modulo (x-2)^2, its coefficient
of x-2 would give T(2)u+T'(2)v=0. Multiplication by w^t contradicts
the last identity. Every nonzero vector in the specialized kernel is
a scalar multiple of v, so none has such a lift. Since T is invertible
over Q(x), it has no nonzero universal polynomial kernel vector at all.

This is an actual carry pattern. For the positive seed 71, the deposits
at odd ordinals 3,4,6,9 have coefficients 1,2,4,8. Its reset depths
start 3,1,2,3 and the intervening even gaps are one. The bank is
M=(71+1)/8=9. The pair supplied by v is

    P_0(z)=2+z-2z^2-4z^3+4z^4,
    B_0(z)=2z^3+5z^4.                                   (1)

At q0=2/3 its fully primitive original-bank form is 7M+1, whose
value at 9 is 64. Neither positivity nor integrality of this actual
finite orbit prevents the specialization defect.

## Fixed initial chart and all orders

For L>=2 set f_(x,L)=q+xq H_x(q^L), n=5L+1 and N=10L+1.
At x=2 its nonzero deposits through degree N-1 are

    (ordinal, coefficient) =
    (1,1), (1+3L,2), (1+4L,4), (1+6L,8), (1+9L,16).

They form a legal unit-gap prefix with initial depth one and subsequent
depths 3L,L,2L,3L. Choosing the next depth at least L puts the next
deposit at or beyond N. Thus the initial chart is always s=2M-1;
neither an increasing initial depth nor a restarted bank is used.

Every source exponent is 1 modulo L. Group the constraint rows k and
coefficient columns i by their residues, pairing k with i=k-1 modulo L.
The resulting rectangular matrix is a direct sum of:

* L-2 square blocks xT(x);
* the four-by-six block R with entries x[H_x]_(k-i), 6<=k<=9,
  0<=i<=5;
* the five-by-six block U with entries [1+xH_x]_(k-i), 5<=k<=9,
  0<=i<=5.

The row and column counts are 5L-1 and 5L+2. In R, the minor on
columns 0,1,2,3 is x^11(x-1), a unit at x=2. In U the first five
columns give xT. At x=2 its last column is (1,0,0,2,4)^t; its pairing
with w is 14. Hence U has rank five at x=2 and a maximal minor that
is a unit there.

Every maximal minor of the whole matrix must use all five columns
of each square block; otherwise its determinant vanishes. The remaining
choices are maximal minors of R and U. Since det(xT)=-x^11(x-2),
the gcd of all maximal minors has exact x-2 multiplicity L-2.
The generic rank is 5L-1. At x=2 each square block loses one rank,
and the other two lose none. The kernel dimensions are therefore
3 and L+1. These are polynomial-specialization multiplicities over
Q[x], not valuations of a specialized integer coefficient gcd.

## The whole specialized image and the exact degree repair

In addition to (1), put

    P_R(z)=1+z-2z^3,
    B_R(z)=z^3+3z^4+2z^5+2z^6.

Both pairs have order ten for H_2, and

    P_0 B_R-P_R B_0=8z^10.                              (2)

Write z=q^L. The two pairs of order N for f_(2,L) are

    U_0=(P_0(z), q(P_0(z)+2B_0(z))),
    U_1=7(P_R(z), q(P_R(z)+2B_R(z)))-2z^2 U_0.           (3)

Their degrees are respectively 4L+1 and 6L. Explicitly the B-part
of U_0 is q(2+z-2z^2+14z^4), and that of U_1 is
q(7+7z-4z^2-2z^3+46z^4+28z^5). Its P-part has leading
term -8z^6. Equation (2) gives

    det(U_0,U_1)=112q^(10L+1).                          (4)

They generate the entire order-N module over Q[q]. Indeed, Cramer's
rule expresses any order-N pair in this basis; each numerator is
divisible by q^N because both pairs satisfy the same congruence, and
the denominator is the nonzero constant 112 times q^N.
Their leading coefficient vectors are independent, since their degree
sum is N and their determinant has degree N. Consequently a combination
A U_0+B U_1 has degree

    max(deg A+4L+1, deg B+6L).                          (5)

At n=5L+1<6L every pair is therefore H(q)U_0 with deg H<=L.
Its evaluation image is a line of rank one at every q0!=0: (4)
ensures that U_0(q0) is nonzero. Degree 6L first admits U_1 and
gives image rank two. The degree increase is exactly L-1.

For completeness, the generic image has rank two already at degree
5L+1. For the base source H_x, two polynomial pairs of degree five are

    P_1=x+(x^2+x-1)q-x^3 q^3-x^2(x-1)q^4+x^3(x-1)q^5,
    B_1=xq^3+(2x^2+x-1)q^4+(x^3+x^2-x)q^5,
    P_2=(x+2)q+xq^2-x^2q^3-2x^2q^4+x^3q^5,
    B_2=(x+2)q^4+(x^2+3x)q^5.

Direct multiplication gives order ten and
P_1B_2-P_2B_1=x^4(x-2)q^10. Replacing q by q^L and mapping
(P,B) to (P,qP+xqB) gives two admissible pairs with determinant
x^5(x-2)q^N. At every fixed q0!=0 this is nonzero over Q(x).

## What the defect does not obstruct

The specialized generic pairs still retain the surviving primitive
direction: at x=2, P_1=(1+2q)P_0 and P_2=2qP_0, with the same
identities for B. Their difference specializes to (P_0,B_0). Thus
the lost L-2 coefficient directions cannot be counted as L-2 lost
primitive certificates.

For a=3 or 5 and q0=2/a, L>=2 gives 0<z=q0^L<=4/9. Then
P_0(z)>0: the lower bound 2-2(4/9)^2-4(4/9)^3 is positive.
Also 2+z-2z^2+14z^4>0. Hence the single original-bank form
2M P_0(z)+q0(P_0(z)+2B_0(z)) has a negative root. The
positive-offset root repair is valid on this family even before the
degree is increased. The explicit pair in (3) supplies a root-independent
repair. Neither repair gives a height estimate on arbitrary H1 tapes.

Changing eta to -1 negates the source and the B-parts. It preserves
all matrix ranks, the x-2 multiplicities and the nonzero pair
determinants up to sign, but it reverses the single-form root sign.
Changing a alters q0 and the ordinary height cost; it does not alter
the source matrix. In the a=5 integer chart an actual seed also requires
2^d_0 M=eta modulo three. All these controls are retained in the
evidence and in the height interface.
