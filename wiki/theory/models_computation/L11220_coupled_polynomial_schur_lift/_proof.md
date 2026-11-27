---
name: theory/models_computation/L11220_coupled_polynomial_schur_lift/_proof
title: "Proof: A priced coupled Schur lift at the actual source"
desc: "One actual-source Schur block has automatic polynomial divisibility and an explicit uniform lift norm, denominator and degree price."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:00:00Z
---

# Proof: A priced coupled Schur lift at the actual source

***

Write C(k)=k(k-1)/2 and retain

    q=2^10/3^8, r=2/3, z=2^38/3^27, rho=32/27,
    c0=-51/5, c1=(56/5)rho^5, c=2^11/3^7,
    epsilon_k=popcount(k) mod 2, E_k=sum_(i<=k) epsilon_i,
    h_k=r^E_k z^k(c0+c1 rho^k), f_k=q^C(k)h_k,
    H_j=sum_(k<j)f_k, S=sum f_k in Q_2, xi=-(35+cS)/27.

Q is a formal polynomial variable, distinct from q. The numerical dyadic-half base is q^4. With L_j=C(j)+Jj,

    R_t(lambda)=sum_j q^(tj) h_(J+t+j) lambda_j,
    mu_j=q^(-L_j)lambda_j, U=sum mu_j, V=sum mu_j H_(J+j),
    Lambda=SU-V=sum_(t>=n)q^C(J+t)R_t(lambda),
    27U xi+35U+cV=-c Lambda,

when the first n rows vanish. Every head and both original coordinates remain.

A source-exclusion contradiction is conditional on xi=M for one fixed positive ordinary
integer M (or xi=p/s for a fixed rational in the stronger conclusion).
It is not an unconditional construction of an impossible integer at every M.
A nonzero primitive pair with growing K-log2 height contradicts that same
fixed source price. Changing finite congruence lifts supplies no such argument.


## Primitive block


Take an odd shift k=J>=1, n>=3 and d>=2 in the actual polynomial kernel
K_(t,j)=Q^(tj)w_(k+t+j), w_l=r^E_l(c0+c1*rho^l). Define

    A=7*2^28, B=51*3^15, a=32, b=27,
    M_l=(A*a^l-B*b^l)/5,
    v=2/3^7, W=r^E_k/3^(3k+15).

Here M_l is a positive odd integer prime to 3, and
w_l=r^E_l M_l/3^(3l+15). Since k is odd,
w_(k+2i)=W*v^i*M_(k+2i). Select rows 0,2 and columns 0,2, and use
x0=P0, x2=v*P2 as pivot unknowns. After row normalization their matrix is

    B0(Q) = [ M_k       M_(k+2)       ]
            [ M_(k+2)   Q^4 M_(k+4)  ].

Its determinant is

    F_k(Q)=A_k Q^4-B_k,
    A_k=M_k M_(k+4), B_k=M_(k+2)^2.                        (P4)

This is already a primitive integer polynomial: gcd(A_k,B_k)=1.
Indeed,

    M_(l+2)-32^2 M_l=59*B*27^l.

Each M_l is prime to B*27. Hence gcd(M_l,M_(l+2)) divides 59. Modulo 59,
32=-27, A=26 and B=29; neither 26-29 nor 26+29 is zero. Thus 59 divides
no M_l, and consecutive distance-two values are coprime. This proves the
claimed full primitive content, not merely absence of 2 or 3 factors.

Moreover

    B_k-A_k=A*B*864^k*59^2>0.                              (P5)

Consequently F_k has all roots outside the complex unit disk. Its entire
coefficient bit height is exactly

    bitlen(max(A_k,B_k))=10k+77.                           (P6)

To prove the exact bit count, M_(k+2)/32^k increases from M_2 to
A*32^2/5. The exact inequalities M_2^2>=2^76 and
(A*32^2)^2<25*2^77 give (P6). Thus a primitive Schur factor with real
stable division still has a growing arithmetic price; its coefficient
height cannot be discarded as an overall scalar.


## Divisibility


The large primitive factor in (P4) does **not** force that entire cost in
every lifted representative. Keep the coupled row t=1, which was not used
as a pivot. Let Y=(P_j) over free columns j not in {0,2}. Define

    R0=-sum_free [w_(k+j)/W] P_j,
    R2=-sum_free [w_(k+2+j)/(W*v)] Q^(2j) P_j,
    N0=Q^4 M_(k+4) R0-M_(k+2) R2,
    N2=-M_(k+2) R0+M_k R2.                                (P7)

The rational pivot lift is x0=N0/F_k, x2=N2/F_k. Its Schur equations are
obtained by substituting these into every remaining row and multiplying
by F_k. If integer-polynomial free coordinates Y satisfy all these exact
polynomial equations, both N0 and N2 are divisible by F_k in Q[Q].

Here is the essential coprimality argument. Write

    C0=w_(k+1)/W, C2=w_(k+3)/(W*v),
    G_k(Q)=C0*M_(k+2)-C2*M_k*Q^2.

Modulo F_k, the pivot identities give
M_k*N0+M_(k+2)*N2=0. The retained row t=1 then gives G_k*N0=0.
The two polynomials F_k and G_k are coprime. A common root would require

    (C0/C2)^2=M_k/M_(k+4).                                (P8)

Put m=(k+1)/2. Exactly,

    C0/C2=r^(epsilon_m-epsilon_(m+1))*M_(k+1)/M_(k+3).

If the epsilon difference is nonzero, the binary valuations in (P8)
differ. If it is zero, (P8) is contradicted by

    M_(k+1)^2 M_(k+4) > M_(k+3)^2 M_k.

For an elementary proof set C=A*32^k/5 and D=B*27^k/5. The difference is

    C*D*(C*32^2+D*27^2)*(32-27)^3*(32+27)>0.

This proves coprimality in all cases. Euclid's lemma now gives F_k|N0,
and the pivot identity gives F_k|N2. Thus every polynomial solution of the
reduced Schur equations has a polynomial lift. The proof does not assume
the existence of a lift or merely test ones already supplied.


## Complete lift price


Let H be the coefficient supremum of the integer-polynomial free coordinates.
Their rational lift P satisfies the explicit bound

    ||P||_coefficient,infinity <= 2^13 * rho^k * H.         (P9)

The bound includes the pivots and all free columns; its constant does not
depend on n,d,k or their degrees. It is a coefficient-norm statement before
the constant denominator clearing below, not a free source-pair refund.

Proof: for any polynomial T, F_k*T=N implies

    ||T||_infinity <= ||N||_infinity/(B_k-A_k).             (P10)

Expand -1/F_k as the convergent geometric formal series
B_k^(-1) sum_(l>=0)(A_k/B_k)^l Q^(4l), and bound each coefficient.
This does not claim the reciprocal series is an integral polynomial.

Put tau=rho*sqrt(r), so tau^2=2048/2187<(63/64)^2. Since k is odd,
E_(k+j)-E_k lies between j/2-1/2 and j/2+1/2. It follows that

    ||R0|| <=96*(A/5)*32^k*H,
    ||R2|| <=96*(A/5)*32^(k+2)*H.

Here the sum over free columns is bounded by the complete geometric series;
Q shifts do not increase a coefficient supremum. Apply (P10) and (P5) to
(P7). The two constants multiplying rho^k H are at most

    192*A*32^4/(25*B*59^2),
    192*A*32^2/(25*B*59^2*v),

both strictly below 8192. This proves (P9).

Every coefficient denominator of R0 and R2 divides 3^e, where

    e=3d+ceil(d/2).

Indeed the r exponent in each normalized coefficient is an integer between
0 and ceil(j/2), and its remaining denominator is 3^(3j). As F_k is
primitive, Gauss's lemma applied to (P7) gives 3^e*x0 and 3^e*x2 integral.
Since P2=x2/v, the entire polynomial tuple becomes integral after the
explicit multiplier

    L=2*3^e.                                               (P11)

No prime factor of the large M_l is needed in this lift denominator. This
is a genuine uniform polynomial-lifting statement at the actual source.
The factor L still has to be paid in a height consumer unless its refund
in the individual source pair is proved. A rational-coefficient tuple
scaled to become integral does not automatically have that scalar as
integer coordinate or source-pair content.

If the free degrees are at most D_free, then

    degree(P0),degree(P2) <= D_free+2d-4,
    degree(P) <= D_free+max(0,2d-4).                        (P12)

These follow from (P7) and degree F_k=4. High-degree cancellations can
improve the bound but are not presumed. In particular the bit and degree
losses of this one block are O(k+d); the primitive coefficient height
10k+77 of F_k is not a separate extra loss in (P9). Both observations
matter: primitive height growth is real, and exact divisibility can still
permit a much cheaper polynomial lift.

For d>=4, the original free-coordinate Newton condition on m>=n is
unchanged in location because columns 0,2 are pivots below n. Scaling by L
changes valuations uniformly and preserves the minimum-count predicate;
nonvanishing and the final coefficient/denominator/content price remain
separate obligations. For n=3 the same pivot-location observation holds.
No odd-field unit is silently substituted for an integer coefficient.
