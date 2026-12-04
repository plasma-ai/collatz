---
name: theory/g0_cycles/L7915_forcing_general_source_box_completeness/_proof
desc: "An ordinary changing-height forcing source with an inhabited half cell need not have any target below its source sum."
tags: []
sources: []
created: 2026-10-27T18:45:00Z
updated: 2026-10-27T18:45:00Z
---

# theory/g0_cycles/L7915_forcing_general_source_box_completeness/_proof

***

Take d=4371895 and the full exponent word

    w=(3,2,1,4,1,1,1,1,6,1,2,3,1,1,1,1,3,1).

Its ordinary source values are

    (19303019,7785119,6931813,12583667,2632681,6134969,
     11388401,19268549,31088771,1525597,4474343,4448731,
     2214761,5508089,10448081,17858069,28973051,11411381).

The evidence checks all literal edges, exact valuations and distinctness,
so the original ranks are (18,34). The coupled data are

    alpha=(3,2,1,4,1,1,1,1,3), H=(3,1,1,3,0,0,0,0,2),
    S=(31507795,16733805,15829275,30301755,8140770,
       16583050,29246470,48241600,76734295).

Here D=111389, M=150755, gcd(d,D)=29. The complete enumeration of
C(16,8)=12870 positive half words gives exactly nine ordinary targets,
the rotations of one primitive cycle. In lexicographic word order their
maximal R_i/S_i ratios are

    122/105, 376/209, 496/209, 284/209, 848/209,
    340/209, 488/209, 248/201, 244/201.

All exceed one. The best word and its canonical lift are

    v=(1,1,2,2,1,2,1,3,4), q=(4,2,1,2,0,0,1,1,3),
    R=(26532880,18693620,18392110,31960060,7085485,
       12814175,21407210,36482710,59095960).

Its target has ranks (9,17); it exceeds S at phases 1,2,3, with
R_2/S_2=122/105. Each noncanonical common q shift only increases R.
Rotating the source rotates the complete set of comparisons and cannot
restore a missing target. The witness check retains all signed correction
edges, full charge, nonzero k, and terminal zero carries. For the best word,
k=-14328104 and D*k=-1595993176456.

The source has exact minimum forcing 29*M, while the targets have common
factor M and reduce to forcing-29 targets. There is no ordinary unit source
here. Thus no conclusion about the unit-only source-box assertion follows.
The complete (7,12), (9,15), and (7,13) source tests remain finite calibrations,
not instances of a true universal implication. The required counterexample
inputs and all-word replay are retained under the common evidence owner.
