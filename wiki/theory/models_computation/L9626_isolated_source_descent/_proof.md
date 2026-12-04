---
name: theory/models_computation/L9626_isolated_source_descent/_proof
title: "Argument for L9626"
desc: "an isolated carrier admits a polynomial-denominator native descent."
tags: []
sources: []
created: 2026-10-29T11:15:00Z
updated: 2026-10-29T11:15:00Z
---

# Argument for L9626

***

For w=0011001101111 and g=0101011011011, direct multiplication gives

    F_w=4Y^7+8Y^6+64Y^5+128Y^4+512Y^3+1024Y^2+2048Y+4096,
    F_g=2Y^7+8Y^6+32Y^5+64Y^4+256Y^3+512Y^2+2048Y+4096,
    B=Y^7-128Y^3+256Y^2+2048,
    B*F_g-2048*F_w=(Y^8-8192)*(2Y^6+8Y^5+32Y^4+64Y^3).

Here B(3)=3083 and gcd(3083,1631)=1. L9624 transmits the full required
native divisibility, without restricting B to a global S-unit. At d=233
the complete source phases are

    10540,5270,2635,4069,6220,3110,1555,2449,3790,1895,2959,4555,6949,

and the complete target phases are

    6418,3209,4930,2465,3814,1907,2977,4582,2291,3553,5446,2723,4201.

Every phase is positive, integral and has its prescribed parity. All
13 values in either cycle are distinct, so their least periods are 13.

## What the example separates

After Laurent monomial normalization, put R=1+t+...+t^7. The source
exponent polynomial is R*(t^4-t^3+t^2-t+1)*(t^6-t^2+1); the target's is
R*(t^2-t+1). The factor h=t^6-t^2+1 is irreducible modulo 3, hence over
Q. Exact division of all 99 necklaces of signature (13,8) shows that
only w has h as a factor. This finite enumeration is part of the evidence.
It rules out another same-signature formal descendant of this source.

The common-factor cofactor of the source vanishes at tau=3 modulo 7,
so that particular shared-factor certificate does not transmit the
required native factor. The rational basis expression F_g/F_w modulo
Y^8-8192 has denominators divisible by 7, so scalar denominator
localization away from 7 also fails.

For S-unit associates, remove factors 2 and 3 from the absolute field
norm. The source's remaining norm is 7^2*31. Among the 99 necklaces
the only other words with this norm are 0010111011011 and
0011011001111. Neither has both quotient directions in Z[beta][1/6].
The norm equality is a necessary condition for association, so this
exhausts that class. These tests refute exhaustion by the formal,
shared-factor and S-unit classes; they do not classify all arithmetic.

## Actual proper arc and full ordinary costs

Keep the source arc R=0 from M=10540 to 5270. Rotate the target to its
minimum Z=1907 and write its word U0, where U=110110110101. Then

    A_U=6561, Q_U=4096, S_U=13349,
    Delta=2*Q_U-A_U=1631,
    J=Q_U*M-A_U*(M/2)-233*S_U=5485053,
    h=J/Delta=3363 in (155155/81,5270).

The interval is obtained from every U-prefix and the retained arc, as
in L9606; substituting h gives the phases above. The canonical native
power-endpoint seed for U is (2^676-3110317)/6561, ending at 2^664.
Its complete prefix maximum, attained after eight steps, is

    (729*2^676-608767488)/1679616.

The separate ordinary unit-prefix seed is (2^2515-13349)/6561,
ending at 2^2503, with maximum

    (729*2^2515-2612736)/1679616.

L9605 supplies the canonical completion rule; the evidence checks its
least exponents and every parity. The native seed shift is
(15622144-2^676)/(6561*4096), an integer of negative sign. These large
ordinary costs are not the small target maximum. Dividing a native
cycle by 233 gives rational unit data, never an ordinary unit transfer.
