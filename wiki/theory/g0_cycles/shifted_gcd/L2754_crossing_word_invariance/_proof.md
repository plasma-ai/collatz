---
name: theory/g0_cycles/shifted_gcd/L2754_crossing_word_invariance/_proof
title: "Crossings depend on the rational word rather than its scale"
desc: "Author-recorded argument for L2754."
tags: []
sources: []
created: 2026-10-27T17:10:00Z
updated: 2026-10-27T17:10:00Z
---

# Crossings depend on the rational word rather than its scale

***

The two centered values are

    U_i-r/2=r x_i/2,
    U_i-r/3=r(3x_i+1)/6.

Substituting into the two crossing inequalities cancels r and gives the stated strict ratio interval.

The first normalization puts every V_i in [B^h* D,B^(h*+1)D). For any two phases, absence of a strict crossing says that their ratios before and after replacing W by 3W+D lie between the same consecutive powers of B. Comparing the phases in the increasing V order expresses these inequalities as Z_s<Z_t for an ordinary interval of the circle, and Z_t<B Z_s for its complementary interval. It suffices to impose them on consecutive positions and the wrap: chaining those strict inequalities gives every pair, while a failed consecutive or wrap inequality gives a pair crossing.

There are no endpoint coincidences for distinct phases. A relation W_i=B^j W_t contradicts oddness unless j=0, in which case the phases agree. A relation 3W_i+D=B^j(3W_t+D), together with e_i=1 modulo delta, makes their odd successors differ by an integral power of B. Oddness makes the power zero, and injectivity of phase advance on a primitive cycle makes the phases equal. Thus weak inequalities do not leave untested boundary cases.

The retained exact checks compare both centers on 360 crossing-free words. The global arithmetic is elsewhere: U_i=r(x_i+1)/2 must be one shared ordinary integer sequence. The geometric criterion is valid on the denominator-13 and denominator-47 controls even though their r exceeds one.
