---
name: theory/models_computation/source_elimination/L12716_unbalanced_native_merger_cylinder/_proof
title: "An unbalanced native merger cylinder: proof"
desc: "A complete 59-to-1 literal merger gives a cheaper canonical donor on one binary cylinder while retaining the full original price."
tags: []
sources: []
created: 2026-10-29T16:23:09Z
updated: 2026-10-29T16:23:09Z
---

# An unbalanced native merger cylinder: proof

***

Let W be the native word of length 59

    11011111010110111011110100111011011111100111100010101000100,

with 1=O and 0=E. Direct literal replay at 27 gives 37 odd letters
and endpoint 23. Its physical affine constant is therefore

    C=23*2^59-27*3^37.

For k>=0 set R=28+2^59*k and Q=16+2*3^36*k. The source R-1
has the same 59-bit prefix because it is 27 modulo 2^59. At any
prefix of length t the difference from the base orbit is
2^(59-t)*3^(its odd count)*k, proving each prescribed parity.
Thus

    T^59(R-1)=23+3^37*k=T(Q-1).

The source rank is even and is 1+2k modulo3, so it is canonical exactly
when k!=1 modulo3. The donor is even and is1 modulo3 for every k.
Positivity and the unchanged strict price follow from

    R-Q=12+(2^59-2*3^36)*k>0.

Its length/count excesses are (-58,-36), and the affine donor slope
is 3^36/2^58<1. This deletion is a genuine escape from balanced edits;
it does not conceal extra clocks in a normalization.

For the arithmetic original with D=3^23, C0=452462283127 and
N=181549864782+188286357654*j, the residue of
(2^(N+36)-C0)/D modulo 2^59 is 567011432336457723, not 27.
The mismatch already occurs in the first six binary digits. Its even-A
distinguished exit 3^A-10 is7 modulo8, whereas27 is3 modulo8.
Consequently this guard supplies neither original-cut nor exit-cut
coverage of that family. A later application must pay the full incoming
history; the local price alone does not do so.

The proof uses actual positive integers, the full finite parity word and
its affine coefficients. The source's existence is not obtained by
changing a finite realizer with the clock. The four native control cycles
are replayed separately; the constants and corresponding guards change
when the odd rule is changed. No all-source acquisition or control-map
termination follows from this conditional 3x+1 identity.
