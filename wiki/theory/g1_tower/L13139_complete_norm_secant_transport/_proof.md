---
name: theory/g1_tower/L13139_complete_norm_secant_transport/_proof
title: "Complete norm-secant transport and the fixed-contact source floor \u2014 proof"
desc: "Complete author argument with original source, full content and explicit scope limits."
tags: []
sources: []
created: 2026-10-30T12:01:04Z
updated: 2026-10-30T12:01:04Z
---

# Complete norm-secant transport and the fixed-contact source floor — proof

***

Let eta=(-1+sqrt(-11))/2, O=Z[eta], the full integer ring.
The polynomial eta^2+eta+3 is irreducible modulo2, so2 is inert.
Fix an integer C>=2, B>=0, and a finite family alpha_i in O[1/3]
with v2(C+alpha_i)>=B. No orbit realization is needed for the
transport theorem. In its source application, all alpha_i come from
one complete reachable image at the unchanged C.

## 4. Exact affine differences of an entire reachable image

Use the entire finite family, with its full integer span of differences. Let D=3^H
clear every alpha_i and define integral points

    p_i=D(C+alpha_i)/2^B in O.

Indeed D(C+alpha_i) has integral coordinates in 1,eta, and inertness
of 2 makes the binary order at least B equivalent to divisibility
of both those coordinates by 2^B.

Let H_i(X)=Norm(DX+D alpha_i). These have a common leading coefficient
D^2. Relative to a fixed cloud point p_0 put

    T_i=D Tr(p_i-p_0),
    N_i=Norm(p_i)-Norm(p_0).

Direct expansion, with no division or primitive reduction yet, gives

    H_i(X)-H_0(X)
      =2^B [ T_i(X-C)+2^B N_i ].                        (8)

Thus all raw differences have the stated contact at least 2B at C,
but also common binary coefficient content at least 2^B. For ANY
integer combination write its transported coordinates as (T,N).
The entire content of the resulting nonzero raw affine polynomial is

    2^B d,    d=gcd(|T|,|2^B N|).                       (9)

This includes every odd prime and the complete binary loss. If N=0
and T!=0, primitive reduction is exactly X-C: a nonzero polynomial
which vanishes at the source. If T=N=0 the difference is zero. If T=0
and N!=0 it is constant after reduction and has gain zero. Only the
remaining cases provide genuine nonroot affine forms.

For N!=0 let d_odd be the odd part of d. For T!=0 the EXACT primitive
affine price, using its actual value rather than only common contact, is

    2^g = 2^(B+v2(N))*d_odd
                / ( |T|+|2^B N-C T| ).                 (10)

This identity is valid for every pair and every integral combination.
It isolates the full odd content, excess order of N, and original
coefficient norm. It does not itself bound them on an H1 source.

## 5. The complete common-contact image and its exact source floor

Let K be the FULL integer span of all (T_i,N_i), not just chosen rows
or pairwise candidates. Suppose K has rank two and odd determinant.
Its saturation by odd scalars is Z^2. The transport in (8) then gives
the exact odd saturation of the raw affine image:

    2^B M_B(C),
    M_B(C)={(b,a) in Z^2: a C+b=0 mod 2^B}.              (11)

Indeed (T,N) maps to (2^B N-C T,T); its image of Z^2 is exactly
M_B(C). Multiplication by the odd determinant lifts every proposed
point back into the ORIGINAL integer combination of the cloud
differences. The check reconstructs the entire rank-two basis with
Bezout integer lifts, then checks that every original column lies in
it. No rational relaxation is substituted for its integral source.

For a positive affine form, consider ONLY the bound from the common
certified contact 2B, after the entire content is divided out. Define

    h_B(C)=min {a+b: a,b>=0, a+b>0, a C+b=0 mod 2^B}.

A minimum is available with a>0: the choice a=1 and
b=(-C) mod2^B has height at most2^B, the height of the least
nonzero constant vector. Thus allowing the constant direction here
does not create a better optimum than genuine affine forms.

Its best possible certified gain in this complete image is

    B-log2 h_B(C).                                      (12)

To see the content issue explicitly, write a raw output as
2^B(b,a), with (b,a) in M_B(C). If gcd(a,b)=2^e q with q odd,
its certified precision after primitive reduction is B-e, while
its primitive norm is (a+b)/(2^e q). Its gain is
B-log2((a+b)/q). The vector (b/q,a/q) still belongs to M_B(C).
This proves the upper bound (12). Conversely a minimum vector
has no common odd divisor greater than one, and an odd multiple
of it has an original integer lift by (11). This gives equality.

Let N0=2^B. For C>=2 and N0>=C^2 an elementary exact minimum is

    h_B(C)=floor(N0/C)+(N0 mod C).                       (13)

At a C+b=N0, the sum decreases with a, so the minimum is the stated
quotient plus remainder. At a C+b=m N0 with m>=2, a+b>=2N0/C,
whereas the candidate for m=1 is at most N0/C+C-1<=2N0/C.
The zero layer contains only the excluded zero vector. This proves
(13). If C is a power of two dividing N0, h_B(C)=N0/C without the
large-level hypothesis. Thus (12) tends to log2 C; in the power-of-two
case the primitive optimum is X and its gain is exactly log2 C.

This completes a useful finite extraction but supplies no new H1
rate. It is the ordinary congruence floor at the ORIGINAL fixed C.
It is NOT an upper bound on actual gains computed with extra source
precision, which must use (10), or on a different full-fiber supplier.
In particular a vector whose value has more than 2B raw binary digits
cannot have its additional order charged as if it were absent. Rank
one and even-index clouds likewise are not covered by equality (11).

Keeping bounded combinations or individual pairs preserves extra
source information. Equation (10), applied to the ENTIRE cloud,
is the precise remaining price. There is no additional invented
coefficient tax: all original affine coefficients and their entire
content are already in it.

## Exact source-root control

At C=28 the two members

    alpha=(-104440148/129140163,-303104000/387420489),
    beta=(-57385300/129140163,-43909120/387420489)

in the basis1,eta have positive equal norm values for C+alpha and
C+beta. Clearing the common denominator and taking their primitive
norm difference gives X-28. Both belong to the complete four-block
source cloud with b=2,s=1,t0=8 and weight5. A positive parent norm
does not protect an affine difference from the original source root.
The direct witness and complete cloud checks retain this control.
