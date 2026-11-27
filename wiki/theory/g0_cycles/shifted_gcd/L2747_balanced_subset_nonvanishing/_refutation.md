---
name: theory/g0_cycles/shifted_gcd/L2747_balanced_subset_nonvanishing/_refutation
title: "Balanced signed subset nonvanishing for cyclic numerators"
desc: "Author-recorded argument for L2747."
tags: []
sources: []
created: "2026-10-27T14:30:00Z"
updated: 2026-10-27T14:38:35Z
---

# Balanced signed subset nonvanishing for cyclic numerators

***

The exponent word

    (4,1,1,4,1,1,4,1,1,1,1,1,1,4,1,1,1,1,1,1)

has K=20, E=32, H=3, M=7, D=808182895, tau=5 and
d=q=161636579. Its exact T vector is

    (13505246235,2582745100,3874117650,5811176475,1140107020,
     1710160530,2565240795,531494080,797241120,1195861680,
     1793792520,2690688780,4036033170,6054049755,1185645760,
     1778468640,2667702960,4001554440,6002331660,9003497490).

The ten indices {1,3,5,7,9,10,13,15,18,19} and their complement have
equal sums. All twenty states are distinct and 7 min T>D, so the cycle
is primitive and its minimum exceeds one. Balance makes the equality
hold for the original cycle values as well as the shifted numerators.
The full witness is retained as `balanced_zero_h3.json` in the shared
evidence assets; replay reconstructs T from the word and checks all rows.
There are also a balanced H=2 witness and an unbalanced H=3 shifted zero.
The displayed example has the all-phase residue modulo seven but q>7.
It therefore leaves a theorem using the extra small-q hypothesis open.
Quotienting the entire zero space remains possible; blanket dissociation
of these closed sequences is false.
