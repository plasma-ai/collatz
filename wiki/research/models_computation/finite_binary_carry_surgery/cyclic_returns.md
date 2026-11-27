---
name: research/models_computation/finite_binary_carry_surgery/cyclic_returns
title: "Source-dependent cyclic integer returns"
desc: "The exact cyclic gap lattice retains the whole output congruence and every height bound; complete local sign brackets fail, while changing phase and length repairs a fixed class."
tags: []
sources: []
created: 2026-10-27T13:30:00Z
updated: 2026-10-27T13:30:00Z
---

# Source-dependent cyclic integer returns

***

A finite integer output needs both literal parity paths and exact cyclic
closure. Neither follows merely from a real fixed point inside every cap.
[[theory/models_computation/L5214_cyclic_gap_lattice/_index|L5214 eliminates the cyclic seam inputs exactly]]:
for fixed output blocks, integer translation of the source-relative gaps
g_i=n_i-x_i leaves one odd closure congruence, with Smith factors
1,...,1,abs(D_out). In particular

    D_out*g_0=D_out*n_0-B_out.

The [[theory/models_computation/L5210_seam_lattice_height_region/_index|exact parity progression and full phase interval]]
must still contain the resulting fixed point. The elimination does not
make the chosen words or source labels arithmetically independent.

## Actual source coupling with coprime type divisors

At offset 55 take source (209,341,539,836,418), of raw divisor 5.
The strict schedule M,M,I12,D8 consumes two source windings and emits

    65,125,215,350,175,290,145,245,395,620,310,155,260,130.

The output divisor is 9823, coprime to both 5 and the repeated source
divisor 295. Its maximum 620 is below 836. At initial gap 144 the four maps are

    3g/2, 3g/2, (729g+1705308)/4096, g-330.

Their composition is (6561g+1414512)/16384 and
1414512=9823*144. In cyclic matrix form,

    K=[-3 2 0 0; 0 -3 2 0; 0 0 -729 4096; 1 0 0 -1],
    d=(0,0,1705308,-330), g=(144,216,324,474).

Its determinant is-9823 and the two coprime minors in L5214 are
-6561 and 16384. This is a literal integer construction at the unchanged
offset, not an inference from common type factors.

For an equivalent single-block view, retain the first two odd letters
of two source copies. Replace the following balanced source block of
length 8 by the balanced output block of length 12. Its source entry
and exit are 539 and 209; its output affine data at offset 55 are
(729,109505,4096). Thus the source-endpoint residual is

    r_V=729*539+109505-4096*209=-353628=-36*9823,
    x=209+4*r_V/9823=65.

The primitive unit conductors remain 5 and 11. In particular this example
does not transfer a source at every multiple of 5 to a target of conductor 11,
and it supplies no unit cycle. It demonstrates exactly where source labels
enter the changed congruence. A common-divisor bound such as
[[theory/models_computation/L5211_cycle_transfer_modulus/_index|L5211]]
does not assert that this is the only information the edited numerator can use.

## A complete coupled family

Use a source of word 11100 at odd offset s divisible by 5. Retain its first
two odd steps, insert any balanced length 12 word and delete eight source
steps. These are all 924 choices of six ones in twelve positions. The
emitted type is(14,8) and every candidate has D_out=9823.

Use the actual source labels as endpoint and matching caps and M at every
inserted phase, including both endpoint restrictions. For the displayed
source cut, the endpoint source cap is the smaller one. The exact comparison is

| Offset | Real fixed points inside all caps | Local integer paths | Integral cyclic points | Integral cycles inside all caps |
| --- | --- | --- | --- | --- |
| 5 | 506 | 0 | 0 | 0 |
| 55 | 506 | 7 | 4 | 3 |

The three accepted offset 55 starts are 65,145,125, phases of one primitive
cycle. For 65 the word is 11101011100100, the input interval is[1,115],
and the progression is 65 mod 16384. A fourth integer fixed point fails
a cap. Among nonclosed integer paths, word 11101010001101 gives 193 to 182
with fixed point 155965/893, and 11100101110001 gives 17 to 83 with fixed
point 113485/893. Each local path respects every required cap.

At offset 35 the same complete family has seven local integer paths but
no integer cyclic point. In particular word 11110110010100 maps 45 to 40,
whereas 11110000111100 maps 13 to 52. Their input intervals are[1,57]
and[1,76], and fixed points 360115/9823 and 766675/9823. Thus full source
closure, actual local integers, full height and both displacement signs
do not force a zero in this specified discrete family.

Allowing source phase and insertion length to vary over 8,10,12 repairs it.
At offset 35, phase 1 has source label 217 and selects word 1101011010,
input 161 in[1,216] intersect (161 mod 1024). The schedule M,M,I8,D8 emits
two copies of (161,259,406,203,322), with maximum 406 below 532. This search
does not take a target input. It is a finite repair of the restricted
family, not a unit-offset supplier.

## A literal unit sign-bracket counterexample

Excluding terminal labels and fixing the injection to+1 still does not
make local sign bracketing valid. Two actual unit paths of type (8,5) are

    7,11,17,26,13,20,10,5,8       word 11101001,
    39,59,89,134,67,101,152,76,38 word 11101100.

Their return displacements are+1 and-1. All phases lie in[3,152]. Each
word begins with two odd letters and has a balanced six-letter remainder.
With cap 153 at every phase, the exact integer input regions are
[1,44] intersect (7 mod 256) and[1,39] intersect (39 mod 256).

All 56 words with eight letters and five ones have divisor 13 and nonzero
numerator modulo 13; their complete residue set is 1 through 12. Every one
of their rational cycles also satisfies the full cap and stays above 2:
the global phase minimum is 211/13 and maximum 1688/13. The two displayed
fixed points are 347/13 and 251/13. Hence there is no integer return in
this whole type despite the two actual paths and their opposite signs.

This refutes a local selector under literal unit injection. It does not
provide a hypothetical closed unit source, so it does not refute a selector
using that additional global information. The rational controls through 19/5
and 5/7 have the same fundamental distinction: a real bounded cycle does not
become a zero-tailed integer diagram by changing gap coordinates.

## Standing, evidence and remaining input

All statements are author-recorded. The
[common evidence entry point](evidence/main.py) checks the exact matrix,
3048 cut-word translation systems, the 924-choice families and their repair,
and all 56 unit words with every phase bound. It reads no cached success.

The open step is to select a schedule from the entire hypothetical unit
source whose changed numerator pays its complete odd divisor and whose
fixed point lies inside every actual phase cap. The
[[research/models_computation/finite_binary_carry_surgery/global_height_seams|matched-run bounds]]
make each prescribed run count finite, but do not force any successful count.
Neither these finite failures nor the fixed-schedule Smith factors prohibit
source-dependent simultaneous selection.
