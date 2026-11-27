---
name: theory/models_computation/relational_induction/L8276_paid_rung_seed/_proof
desc: "Exact finite word identity, original-price inequality and CRT propagation for the rung-25 merger."
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/models_computation/relational_induction/L8276_paid_rung_seed/_proof

***

The asset words F,G have common length 582 and odd counts 279,304.
The exact affine carry recurrence, C_(WO)=3*C_W+2^|W| and
C_(WE)=C_W, verifies

    A_G=3^25*A_F,
    C_G=C_F+(3^25-1)*A_F.

Hence, identically in Z,

    T_F(3^25*Z-1)=T_G(Z-1).

If one side has an ordinary positive integer start and is native,
the other ordinary integer start has an integer endpoint. Its whole
word is therefore native: a first wrong parity would produce an odd
numerator over a positive power of two, which no later letter could
remove. Positivity of the starts preserves positivity along the paths.

Write T_S(n)=lambda*n+kappa, where lambda=3^676/2^1065.
For the proposed head,

    m=(T_S(n)+6)/2^28-1
     =alpha*n+beta,
    alpha=3^676/2^1093,
    beta=(C_S+6*2^1065)/(2^1093)-1.

Exact word arithmetic gives 0<alpha<1, -1<beta<0. The least
positive native multiple of 9 on S exceeds 2^1000, while
alpha>2^(-22). Thus m>0 and m<n. Integrality follows from
x+6=2^e*w with e>=28. No later endpoint supplies the price.

The native macros are

    x --EOEE O^(e-4)--> X=3^(e-3)*w-1,
    m --O^(e-28)-----> Y=3^(e-28)*w-1.

They include the zero-length second macro at e=28. With
Z=3^(e-28)*w, the word identity gives T_F(X)=T_G(Y).
F is native by hypothesis, and the integer endpoint argument proves
G native. The displayed clocks follow by addition. The fixed prefix
of F verifies that these clauses lie on the stated two-block escape.

To see that every e>=28 has infinitely many originals, let

    R=1-C_G*A_G^(-1) modulo 2^582.

Since G begins with E, R is odd. The native guard is exactly
3^(e-28)*w=R modulo 2^582. Put A=A_S,C=C_S,D=D_S.
For n=(D*(2^e*w-6)-C)/A to be a multiple of 9, the other
condition is

    w=(6D+C)*(2^e*D)^(-1) modulo 9A.

Both inverses exist. The two moduli are coprime, so ordinary CRT
provides arbitrarily large positive odd w. Such w make n positive.
Its integral affine S endpoint forces S native, and the proved
price bounds apply. The native F/G guard is retained in full.

For the source before the last seed, every prefix of S EOEE has
multiplier at least one, and the following odd letters increase it.
Among prefixes of F, the smallest multiplier is 3^278/2^581,
at clock 581. Including the source macro, its coefficient is

    3^(e+951)/2^(e+1646).

At e=238 this is 3^1189/2^1884>1; it increases by 3/2 when
e increases. Every source prefix has positive carry. Thus, for all
e>=238, the entire source path through the merger stays above the
original n. The original-paid co-orbit certificate closes these
guards without physical descent at any of its source clocks.

On this two-block guard the older escape head is
m2=(3^(e-5)*w+1)/8-1. Its original-price slope is
3^(e+671)/2^(e+1068), already greater than one at e=28 and
increasing thereafter. Its intercept is positive: C_S+6*D_S>A_S
makes its first intercept term exceed that slope. Hence m2>n
throughout the new exponent range. The new rung is a different
original-paid call, not a revaluation of that older head.

The finite calibration uses e=64 and the least positive multiple of
9 native on S EOEE O^60 EO (OEO)^2 EEEE OOEO. It satisfies
the entire F/G guard; its older rung-1 endpoints have opposite
cycle phases, whereas these rung-25 paths meet at local clock 582.
The general result follows from the identity and CRT argument, not
from this calibration. Nothing here supplies complete guard coverage
or termination of a source-conditioned grammar.
