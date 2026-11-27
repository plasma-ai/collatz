---
name: theory/g0_cycles/shifted_gcd/L10112_residual_coalescence/_proof
title: "Complete residual covers and coalescence"
desc: "Exact physical-row partitions reduce all three signatures to two held coalescence consumers."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# Complete residual covers and coalescence

***

For a cylinder u=r+2^b*z at S(l,a), the two physical numerators are

    14*2^b*z+14r-5,
    14*8^l*2^b*z+14*(8^l*r-a)-5.

Apply the physical row n'=(3n+5)/2^e to each affine expression. The
evidence checks divisibility of both coefficients and oddness of the
resulting constant, with even resulting linear coefficient. Thus every
recorded exponent is exact for every integer z in its input cylinder.
All permitted exponents are one modulo three.

The retained asset has respectively 16, 15 and 12 leaves for S(3,215),
S(2,40) and S(2,60). Pairwise disjointness modulo the smaller modulus
and total dyadic mass one prove completeness. Each rejected leaf gives a
forced forbidden exponent on one path. The six remaining leaves are:

| State | Input u | Rows on first path | Rows on second path | Target | New low coordinate |
| --- | --- | --- | --- | --- | --- |
| S(3,215) | 88 modulo 128 | 1,1,1,4 | 4,1,1,1 | S(3,295) | 81u/128+5/16 |
| S(3,215) | 792 modulo 1024 | 1,1,1,7 | 4,1,1,1 | S(4,1575) | 81u/1024+45/128 |
| S(2,40) | 4 modulo 64 | 1,1,4 | 1,1,1 | S(3,295) | 27u/64+5/16 |
| S(2,40) | 164 modulo 512 | 1,1,7 | 1,1,1 | S(4,1575) | 27u/512+45/128 |
| S(2,60) | 6 modulo 32 | 1,4 | 1,1 | S(3,295) | 9u/32+5/16 |
| S(2,60) | 246 modulo 256 | 1,7 | 1,1 | S(4,1575) | 9u/256+45/128 |

These are transitions after two, three or four equal-clock rows, not
identifications of a repeated pair signature with an input residue class.
For every positive ordinary input in a permitted cylinder the two paths
remain positive: their physical numerators start positive, and 3n+5 is
positive. Both target states satisfy the whole-path coalescence conclusion
of L2766. Two infinite permitted paths therefore cannot take a rejected
leaf and must reach such a target. They eventually coincide at equal clock.

L10108 says that two infinite paths at S(6,66280) either already coalesce
or reach one of these three signatures. Applying the preceding argument
proves coalescence at that root too.

Finally,

    21(64v-15)-5=64(21v-5)

gives F(64v-15)=F(v). Replacing a positive integral high coordinate
64v-15 by v preserves positivity, integrality and its future after one
row. Thus a coalescing state S(l,a) gives S(l+2,64a+15). Iteration at
the new root gives the stated family with offset
64^h*66280+15*(64^h-1)/63. This is the general lifting implication of
L2766, applied to an additional base state.

Distinct phases of a primitive cycle cannot coincide after equal-clock
advance, since the map permutes its cycle. The cycle exclusion follows.
No classification of all zero-shadow roots, zero-offset levels or other
cells is used or established.
