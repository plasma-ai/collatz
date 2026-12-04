---
name: research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_rounding/constructions
title: "Native constructions from source rounding"
desc: "Explicit source-generated targets, exact seed costs and weighted repairs beyond midpoint and binary-gap obstructions."
tags: []
sources: []
created: 2026-10-29T04:57:34Z
updated: 2026-10-29T04:57:34Z
---

# Native constructions from source rounding

***

The [[theory/models_computation/L9613_cumulative_rounding_certificate/_index|complete rounding-cell construction]] generates words
from one source and its cyclic gap rotations. It accepts only full native
divisibility, positive native parity at every step, complete strict height
decrease and nonterminality. No cycle list supplies a target.

[[theory/models_computation/L9614_native_rounding_splice/_index|The offset233 construction]] is the fully priced small
certificate. It maps source maximum7228 to target maximum6418 at unchanged
signature(13,8), so it does not require even p and k. Its selected proper arc
has length6; U1010110 has canonical seed2825, endpoint2048 and complete
prefix cost4354. The signed decoder gives h5 and carry3. The source maximum
cut represents the same target with a664-bit canonical seed, illustrating
why proper arcs and representation costs must be chosen jointly.

## Repair of the factor71 midpoint failure

The source gaps are(1^11,3,3,1,3,1,5), with d71515, D5077565 and paid
factor71. Its ordinary minimum and maximum are2054309 and275746364.
All sixteen pair midpoints fail the paid factor. Weighted cumulative
rounding at gap rotation2 and theta5/8 instead chooses prefix positions

    0,1,2,3,4,5,6,7,8,9,11,14,15,18,19,23,25,27.

These give gaps(1^9,2,3,1,3,1,4,2,2) and
S205545923=71*2895013. The complete target maximum is170993438 and its
minimum2895013. Every one of its27 native phases and closure is verified.
The deterministic constructor finds this output after seven cells and210
legal candidate occurrences; this is a first successful construction, not
an exhaustive census of all cells or all possible targets.

## Repair of exact-mean binary-gap rigidity

The source(1^7,2^10) has the same d,D and paid factor. Its minimum is3496357
and maximum91369142. Rotation1, theta1/2, and prefix positions

    0,1,2,3,4,5,6,8,9,11,13,16,17,20,22,24,25,27

give target gaps(1^6,2,1,2,2,3,1,3,2,2,1,2), numerator
316919363=71*4463653, complete maximum87182486 and minimum3927961.
The introduced gaps3 leave the exact convex hull, so the binary-gap
rigidity theorem does not apply. All target phases are ordinary at d71515.

Both weighted examples have coprime signature(27,17). In both, the offset
still pays71515. They establish that the proposed repair escapes its tested
obstructions, not that literal unit D|S forces an accepted cell. The next
link is the joint congruence and strict cap problem in the
[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_rounding/_index|full unit-source sketch]].
