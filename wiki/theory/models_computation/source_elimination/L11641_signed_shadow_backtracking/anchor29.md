---
name: theory/models_computation/source_elimination/L11641_signed_shadow_backtracking/anchor29
title: "A sharper price bound for the anchor 29"
desc: "The first nonperiodic four-letter entry requires a macroscopic additional odd count, with no even-count cap."
tags: []
sources: []
created: 2026-10-29T03:55:00Z
updated: 2026-10-29T03:55:00Z
---

# A sharper price bound for the anchor 29

***

Use shortcut T(x)=x/2 for even positive x and T(x)=(3x+1)/2
for odd positive x. A canonical rank is a positive even integer not
having a factor 3; its physical head is one less than the rank. Inverse
letters act on shifted ranks by E(H)=2H-1 and O(H)=2H/3, with O allowed
only when the whole integer H is divisible by 3. Every intermediate
physical state is positive. The inverse word is read from meeting to donor.

The fixed original used in the computational clauses is defined exactly by

    D=3^23=94143178827, C0=452462283127,
    N0=181549864782, P=188286357654,
    j*=1459496671757834122103436258709470307111638647474261862182822545006511862668855,
    N=N0+P*j*, A=2N/3+2,
    n=(2^(N+36)-C0)/D, R=n+1, y=3^A-10.

Here N is divisible by 6 and 2^(N+36)=C0 modulo 3^24, so n is
an ordinary positive odd multiple of 3 and R is canonical. The
inequalities 2^36<D<2^39 and the signed constant give
2^(N-3)<R<2^N. These comparisons, the congruence and the exact input
are checked directly by the evidence without materializing 2^N.

The forced 34-letter word W0=(OOE)^10 EOOO sends n to 4*2^N-5:
its affine multiplier is D, denominator 2^34 and constant C0-5*2^34.
Its parity guard is checked modulo 2^34. After k further OOE blocks
the value is 3^(2k)*2^(N+2-3k)-5, with each OOE native while k<N/3.
The two final O letters then reach y. Thus the original head clock
at y is N+36. This is one fixed integer, not a different finite realizer
for each search bound.

## The first nonperiodic branch

The actual first four letters at y are OOOO. At their endpoint,

    H_4=(3^(A+4)-729)/16.

Inverse OOOE is native and gives 3^(A+1)-28. Its negative ordinary
anchor is 29. The complete finite paths from 1..28 avoid29 and close
at their own cycles, so every ancestor of29 is >=29 and every even
ancestor is >=58. The stronger potential gives

    (3/2)^p*(28/57)^q<=1.

Since 3^16*28^9>2^16*57^9, q>(9/16)p for p>0. Repeating the negative-shadow price argument in the main proof
with F=A+1 gives H_out>2^(25F/16-1) up to its F-th O. At most
floor(F/10) further O's still leave its exponent above N, because
25/16-3/50=601/400>3/2 and N=(3/2)(F-3).

Thus this first nonperiodic entry cannot pay until its total odd
excess over E=A+4 exceeds floor((A+1)/10), even with arbitrarily many
E letters. Testing just one or two final normalization letters cannot
repair this branch. A successful use of it must address a genuinely
macroscopic denominator after the ordinary shadow ceases to be native.


The complete smaller-source paths and finite identity tests are replayed by
`anchor29.py` in the shared evidence. They support the stated all-length
argument; they do not supply a payer beyond its range. Standing is author-recorded.
