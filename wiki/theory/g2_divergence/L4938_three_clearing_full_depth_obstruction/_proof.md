---
name: theory/g2_divergence/L4938_three_clearing_full_depth_obstruction/_proof
title: "Three paid clearings do not bound complete source depth \u2014 proof"
desc: "A fixed input head and the unchanged stripped source preserve three carry guards and the original forward floor, while complete source depths at those cuts are unbounded."
tags: []
sources: []
created: 2026-10-29T01:00:00Z
updated: 2026-10-29T01:00:00Z
---

# Three paid clearings do not bound complete source depth — proof

***

Let T(x)=(3x+1)/2 for odd positive integers and T(x)=x/2 for even
ones. In shifted coordinates z=x+1, the two literal maps are
F_1(z)=3z/2 and F_0(z)=(z+1)/2. A word is read from left to right;
1 denotes an odd native step. Put I=110, J=101, d(x)=v2(x+1),
J9(x)=(x+1)^9/2^(8d(x)), and D(x)=sup_(t>=0)(3d(T^t x)-2t).
H2 means that D is bounded at cofinal times. Every original below is
one ordinary positive integer. Rational comparison values prescribe words
but never replace an original source.

Fix the input head I^18 J I J^5 I^7 J^11, of length 129. Its literal
same-original source head w has length s=111 and o=71 odd letters, with
shifted deposit c=7788447539858722932666612446134272. The word itself is
retained in the executable fixture and recoverable from L4937's run recurrence. Its three
paid clearings are at source clocks 44,66,97, with (K,A) respectively
(2,1),(9,1),(19,3).

For any L>=32 choose a positive odd v satisfying

    v = (c+3^71) 2^(-111-L)  modulo 3^72,
    M = (2^(111+L)v-c)/3^71,
    Z = 2^19 M-4.                                   (1)

The inverse is modulo 3^72. Adding that odd modulus if necessary makes
the least positive representative odd. These are ordinary integral
originals, Z=1 mod3; the same source is m=M-1. The binary residue of M
forces the entire retained source head, and the relation Z=2^19 M-4
forces the entire input head. At its endpoint

    Y_s=2^L v,

so the complete source depth at any of the three earlier clearings is at
least 3L-2(s-s_c), and is therefore unbounded over this family. All three
rho values can meanwhile be made arbitrarily small as L grows.

The original strict price, finite forward floor and the three 1/32 carry
guards hold throughout this family, not only at sampled L. In fact the
endpoint input is X=2*3^15 Y_s-6(3^15+1), with depth exactly three.
Thus all depths on the input head are fixed by the word followed by 1110.
At every such cut its gain P obeys P^9*2^(8(2-d))>=1; the finite exact
inequalities are checked in the fixture, so positive affine deposits give
the original floor for every realization. The endpoint is even, supplying
the last run's even u in L4937's cancellation formula; L4937's price bound therefore gives all three carry guards.

The six exact tests L=32,64,128,256,512,1024 preserve the original strict
price and forward floor, and all three rho values are below 1/32. They give
the following COMPLETE source depths:

    L       s=44       s=66       s=97
    32          3         11         73
    64         63        107        169
    128       255        299        361
    256       639        683        745
    512      1407       1451       1513
    1024     2943       2987       3049

The complete initial INPUT D is 6 for all SIX tested inputs. No uniform
initial-input-D claim for every L is made. The family refutes an inference
from these three paid clearings and their fixed input head to a uniform
source full-D bound. It does not refute the complete-minimum premise or a
bound using an entire infinite I/J continuation.
Different L give different original pairs, each retained throughout its own
calculation. This is not one orbit with unbounded depths at cofinal cuts,
and does not refute H2 at some other cuts on any of these sources.

## Verification standing

This is the author-recorded argument for the exact statement above. The
shared evidence recomputes the finite inequalities and witnesses; passing it
is not independent mathematical review and does not establish an unrestricted
original-source supplier. Native signed and quinary cycle controls are
replayed and remain admitted.
