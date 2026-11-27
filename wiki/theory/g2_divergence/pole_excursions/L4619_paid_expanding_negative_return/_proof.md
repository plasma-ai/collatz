---
name: theory/g2_divergence/pole_excursions/L4619_paid_expanding_negative_return/_proof
title: "A paid negative-pole return can expand and raise its exponent — argument"
desc: "Exact argument, original guards, controls and scope."
tags: []
sources: []
created: "2026-10-27T08:24:35Z"
updated: 2026-10-27T08:24:40Z
---

# A paid negative-pole return can expand and raise its exponent — argument

***

Use the positive slope a=3^J/206 and pole convention of L4617.
For a word Z of length g and weight b, put

    E(Z)=C(Z)+2^g-3^b
        =sum_(i:Z_i=0) 2^i*3^(b-O_Z(i)).

The equality follows by the carry recursion, or by tracking T_Z(-1)+1.
If the input W has weight a and the endpoint exponent is J'=J+b-a,
apply both sides of the paired affine identity to the initial pole-10.
The output starts at-1. Therefore

    3^J'*(-10*3^a+C(W)+10*2^g)=206*E(Z).

This is an integer identity for J'>=0. Since 206 is prime to3,
3^J' divides E(Z). A nonempty output even set makes E positive.
Neither positivity nor divisibility alone bounds the last output odd run;
L4618 describes the cancellation at consecutive even steps.

## Expanding return

Take exactly

    W=011111110101100110010110010111110111,
    Z=110111111110111111111111111111111111.

The initial011/110 leaves pole-10. The next eight output ones and one
zero give exponent13 and pole-60794329/1594323. Its own next22 bits
1001100101100101111101 land at-5; two additional ones land at-10.
The whole coefficient recursion gives J'=22, all intermediate poles<=-1,
|W|=|Z|=36, O(W)=24, O(Z)=34, and

    P_W=282429536481/68719476736>4,
    v3(E(Z))=24.

The final output odd run has length 24. Thus this example does not refute
an appropriate long-last-run claim for increasing returns; it does refute
a required input-growth expenditure or a decrease of J at every negative
clearing return.

## Same original source and complete prefix price

Use the exact source construction of L4618 with the complete input word
W0 W 0111. Keep m=A(T^36(n)) for the whole history. Finite replay checks
n=6 mod 103, 0<m<n, each input/output bit of the specified return, and

    206*(y_1032+1)=3^22*(x_1068+10).

It also checks every original input prefix multiplier through 1068 and the
exact original price K_m(1032)/K_n(953)<1/10. The source and companion are
reconstructed from the displayed word, not restarted at the return. This
price and the finite multiplier check make no assertion about the fixture's
entire later trajectory. A further chosen word generally chooses a new
ordinary lift and is not automatic continuation of this fixed pair.

## Cousin controls

Let phi_J(x)=(3^J/206)(x+10)-1. Evaluate the unchanged residual
T_Z(phi_12(x))-phi_22(T_W(x)) for each branch map.
For3x+1, both linear and constant coefficients vanish.
For3x-1, the linear coefficient vanishes but the constant is

    16765261438433511072863/1769526525952.

For5x+1, the linear coefficient is already nonzero:

    19216807395279407501220703125/884763262976.

These are exact rational computations in the evidence. Negating the whole
3x+1 construction gives a different3x-1 identity with pole+10. That pole
can itself be a positive integer, so positivity and finite binary-exhaustion
arguments cannot be carried over unchanged. Transport alone is not an
exclusion theorem for either cousin.
