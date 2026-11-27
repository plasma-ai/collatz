---
name: research/models_computation/exact_invariants_and_burst_ranks/source_elimination/numerical_carry/calibration
title: "A nonpower donor with a nonzero numerical defect"
desc: "The affordable t0 donor retains both complete clocks and a nonzero exact carry defect; the distinct t* fails its whole ternary guard."
tags: []
sources: []
created: "2026-10-29T22:45:00Z"
updated: 2026-10-29T22:47:47Z
---

# A nonpower donor with a nonzero numerical defect

***

Use the ordinary original family of
[[theory/models_computation/source_elimination/L12887_original_bank_separation/_index|L12887, which supplies the original ternary guard and distinguishes the two inputs]]:

    N=527+243*2^3940*t,
    n=(512*2^N-1129)/729,
    t0=7429, t*=7429+2^2048.

For t0, n=4 modulo9. The known OOE predecessor has

    q=(4096*2^N-12677)/6561,
    b=2,
    c=(1024*2^N-1529)/6561=(2n+1)/9.

It is a smaller positive odd original with c=13 modulo 81, hence
c is neither1 nor a power of 3. Native O^2 takes q to2n. With
U=OOOOEOOOEE, the tail G=E U O^(N-1) reaches S_N=3^N-1.
The original source clock is N+9 and the donor clock is N+12;
the long paid prefix is part of the literal donor history.

The donor tail has length s=N+10, v=N+6 odd letters, and carry

    B=2258*3^N-2^(N+10).

More generally, write a source tail after S_N as
F(x)=(3^u x+A)/2^r and put b=N-k. Exact equality with a donor
tail of length s and v odd letters reads

    3^(N-k)*(2^s*3^(k+u)-2^r*c*3^v)
      =2^r*(B-3^v)-2^s*(A-3^u).

At the displayed payer, take the empty source tail. Both sides
equal1529*3^N, not zero. Therefore an exact original-bank compiler
must admit nonzero numerical defects and coefficients c depending
on the fixed ordinary N. Formal coefficient matching is too narrow.
The `bank` evidence group replays the finite prefix with symbolic
affine states and proves the long native O run algebraically.

For t*, the same q and c are not integers: the whole ternary divisor
fails. This input has n=0 modulo9 and no smaller clock-zero ancestor.
It must not be replaced by t0 because a finite paired binary trace
coincides. The unchanged t* source is the input of the exact minimum
and two-block exclusion claims, whose remaining universal selection
gap is retained in the numerical-carry sketch.
