---
name: theory/spine_potential/paid_excursion/L12969_unbounded_offset_expanding_word/_proof
title: "L12969: Unbounded offsets with original exponential growth"
desc: "Unbounded offsets with original exponential growth."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:00:00Z
---

# L12969: Unbounded offsets with original exponential growth

***

At block j the multiplier is (3/2)^(2j) 2^-j=(9/8)^j,
which proves the endpoint formula. Within that block the difference
log lambda_u-u log(9/8)/3 first increases during the 2j ones, then
decreases to its endpoint value zero during the j zeros. Hence the
claimed prefix inequality holds at every time.

Put mu=(9/8)^(1/3)>1. Since lambda_u>=mu^u, the reciprocal series
converges, and each canonical even tail is finite. At the start of
the j zeros, their immediate contribution to t is

    1+2+...+2^(j-1)=2^j-1.

Thus the offsets are unbounded, despite exponential growth from the
original time. This is consistent with the bounded-offset equivalence:
the long even runs prevent uniform expansion of all suffix products.

For the four-step carries, use
16X_(n+1)=3^r_n X_n+b_n and g_n=b_n/3^O_(n+1), with the word's
literal affine carries. A block of four zeros has b_n=0, and every
block containing a one has b_n>0. The increasing zero runs therefore
give arbitrarily long consecutive zero runs of g, followed by nonzero
terms. If its generating series were rational, its coefficients would
satisfy a fixed homogeneous linear recurrence after a finite prefix.
A sufficiently late zero run of the recurrence order would force
every later coefficient to vanish, a contradiction.

This is a formal-word control. Starting from the ordinary positive
integer 27, the requested word first fails admission at time 7: the
actual state is 161 while the word requests an even letter. The
retained finite lift of its first four blocks does not admit the
infinite word. No conclusion about some other original's infinite
admission follows from these finite checks.
