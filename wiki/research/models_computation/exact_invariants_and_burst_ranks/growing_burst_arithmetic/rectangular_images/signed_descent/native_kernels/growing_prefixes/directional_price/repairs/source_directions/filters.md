---
name: research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/source_directions/filters
title: "Primitive source filters and their integer price"
desc: "Source-dual saturation, low-order operator classification, and exact native and binary first tests."
tags: []
sources: []
created: "2026-10-28T23:15:00Z"
updated: 2026-10-28T23:26:11Z
---

# Primitive source filters and their integer price

***

For an integer digit-window matrix T, Lambda=ker_Z T is saturated. If an
integer source functional v has image GZ on Lambda, G>0, its primitive
dual is f=pi(v)/G. An integer lift w exists and has

    w=v/G+H(S)d, deg H<L,
    (qS-p)w=C_0(S)d,
    C_0=R/G+(qX-p)H, C_0(p/q)=R/G,

whenever (qS-p)v=R d. The rational coefficients of H and C_0 retain
their full denominators. This is a forward filter at p/q; the backward
kernel row A in the source-price lemma is evaluated at q/p.

[[theory/models_computation/growing_burst_arithmetic/L8214_source_filter_content_charge/_index|L8214 proves that any further
low-order relation of this same dual class]] has B=(qX-p)D, provided the
required extended digit windows are independent. With a=content(D), a
rescaling M, h=deg C and d_D=deg D, it forces

    G/gcd(G,Rq^(h-d_D)) divides aM.

For a binary source q^L|G and gcd(q,R)=1, so
q^max(L+d_D-h,0)|aM. In particular primitive content and M=1 cannot
shorten the filter below L+d_D. Dividing out the primitive part of D
also handles repeated copies of the native operator. Low order, small
support, small coefficient height and short span are distinct demands.

## Both native updates

For the shortcut map with multiplier m and carry c, the exact chart gives

    (2S-m)Y=c d, (S-m)g=-(m-1)d,
    (m-1)(2S-m)Y+c(S-m)g=0.

After digit annihilation the independent modes m/2 and m survive. Their
initial amplitudes are not related by eliminating their common forcing.
Both named positive ordinary examples have joint rank two and the
extended rational ranks needed for the filter classification:

| Original source; N,L | G_Y | G_g | Least coefficient denominators of C_Y,C_g |
| --- | --- | --- | --- |
| 27;24,18 | 2^18*3^4 | 3^4 | 3^8,3^8 |
| 837799;80,60 | 2^60*3^15 | 3^15 | 3^36,3^35 |

The filter residues are c/G_Y at m/2 and -(m-1)/G_g at m. These
particular denominators do not remove the primes5,17,47 in the separate
original27 companion(-255,9,3,162,-201,27,94), with determinant255/94.
That companion holds at starts0..5 and fails at6. Its exact optimum
28393263606255/27191803904 and lower bound10916329581/68943872 price
a different objective. No denominator premium is inferred for that
homogeneous optimum, and no upper Gamma price follows from the table.

## Fixed-source filter and the strongest sparse repair

The auxiliary positive integer path U_(3/2), y_0=1, obeys
2y'=3y+(y mod2). It is not ordinary Collatz: its even branch is3y/2.
On the following actual prefixes, retained integral lifts equal the
primitive source dual with G=2^L:

| N,L | max absolute lift coefficient | Nonzero C_0 coefficients | C_0(3/2) |
| --- | --- | --- | --- |
| 48,36 | 3 | 25 | 2^-36 |
| 80,60 | 4 | 45 | 2^-60 |
| 120,90 | 4 | 71 | 2^-90 |

Their first-order relation is2S-3. An integral constant filter in the same
primitive dual class would require2^L|M. Multiplying by2^L and changing
the integer window representative reconstructs exactly the original vector
(y_1,...,y_(N+1)); it pays the scale divided out by the primitive dual.

In these examples C_0 is integral. Choose integers u,v with

    2^L u+3^L v=1.

Then C_sparse=u+vX^L has the same value at3/2. Its difference from C_0
is integrally divisible by2X-3, giving an actual integer lift change.
The support is two, but |u|>=(3/2)^L-2^-L. For the centered Bezout
choice the measured log-height/N values are:

| N | Filter | Transformed lift |
| --- | --- | --- |
| 48 | 0.799997 | 0.798082 |
| 80 | 0.806492 | 0.805662 |
| 120 | 0.801071 | 0.800517 |

These are explicit construction costs, not minimal-height lower bounds
apart from the displayed bound for |u|. A first-order operator and two
filter terms therefore do not supply a cheap useful source direction.

## Required ordinary block charts

At N=24,L=18 the same finite test word is realized in all three charts,
including the extra final guard. Every intermediate ordinary bank is checked.

| p/q | Ordinary source decimal digits | G | C_0(p/q) |
| --- | --- | --- | --- |
| 9/8 | 39 | 8^18 | 8^-18 |
| 243/128 | 91 | 128^18 | 115/128^18 |
| 2187/2048 | 145 | 139*2048^18 | 2048^-18 |

The charts use y=(x+5)/2, y=(115x+251)/36 in106 mod115, and
y=139(x+17)/128 in0 mod139, respectively. All three retained C_0 are
integral. Their reduced point values still have full denominator q^L.
The complete integers, coefficients and banks are in the
[[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/source_directions/evidence/_index|finite evidence]]. Different realizers across scales
cannot replace the one unchanged source needed by the consumer.

The exact remaining repair is an estimate strong enough to survive the
content/rescaling charge, or a different integral dual class with a paid
transfer to the desired source direction. Neither a real quotient nor an
unrelated short dual vector provides that transfer.
