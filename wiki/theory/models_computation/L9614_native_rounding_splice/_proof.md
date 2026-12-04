---
name: theory/models_computation/L9614_native_rounding_splice/_proof
title: "Proof of L9614"
desc: "source-generated rounding with an affordable ordinary seed and proper arc."
tags: []
sources: []
created: 2026-10-29T04:57:34Z
updated: 2026-10-29T04:57:34Z
---

# Proof of L9614

***

The complete source is

    1663,2611,4033,6166,3083,4741,7228,
    3614,1807,2827,4357,6652,3326.

It gives the stated gaps and D=1631=7*233. The cumulative midpoint floors at rotation3 are (0,1,3,4,5,8,9,10); the five variable positions are3,...,7. Their numerator base is12613 and weights are1296,864,2304,1536,1024. The bits(0,1,0,1,1) give S=16037=7*2291. Of all32 binary assignments,12 have legal positive gaps, five pass all height rows and one passes the full native divisor; the latter passes both.

The exact proper-arc and seed data are

    U=1010110, (A,S,Q)=(81,143,128),
    R=110110, (a,s,q)=(81,85,64),
    m=2611, n=3614, Delta=1631, J=8155.

The signed decoder gives h5 and the exact all-phase interval(0,2611/64). Canonical completion gives exponent18 and

    y=(2^18-233*143)/81=2825, c=2^11=2048,
    E=4893=3*1631, t=3.

The ordinary seed prefix is

    2825,4354,2177,3382,1691,2653,4096,2048.

Its maximum is4354 and the subsequent power-of-two tail reaches1 without increasing. The target endpoints are Z=3209=n-81h=y+128t and m'=2291=m-64h=c+81t. The complete output is

    3209,4930,2465,3814,1907,2977,4582,
    2291,3553,5446,2723,4201,6418.

Every parity, native edge, closure and strict height cap is verified directly. The evidence constructs this target from the source, then enumerates every odd target cut, every retained length1,...,12 and every matching source cut. It computes the canonical exponent and the complete seed-prefix maximum at all95 certificates, proving the stated optimum in precisely that finite primitive-display family. No optimum over arbitrary terminating representatives or repeated target displays is asserted.

At the maximum source cut, R=0, U=110110110101, h=1707 in(12803/9,3614). Canonical completion gives y=(2^676-3110317)/6561 with664 bits and endpoint2^664; its prefix maximum has665 bits and its seed shift is negative. This verifies that the easy output normal form need not preserve inexpensive representation.

Both original source and target keep their native offset233. The target numerator pays7 while the offset pays233. Division by233 produces rational unit labels and does not preserve ordinary integrality.
