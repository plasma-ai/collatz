---
name: research/models_computation/finite_binary_carry_surgery/lattice_height_regions
title: "Full-height lattice regions at integer seams"
desc: "Exact parity progressions, all internal height bounds and primitive offset conductors are calibrated together on rational and native controls."
tags: []
sources: []
created: 2026-10-27T11:10:00Z
updated: 2026-10-27T11:10:00Z
---

# Full-height lattice regions at integer seams

***

[[theory/models_computation/L5210_seam_lattice_height_region/_index|L5210 proves the formulas used here]].
For a temporal word e_0,...,e_(L-1), write each affine prefix as
x_j=(A_j x+B_j)/Q_j, Q_j=2^j. Integer inputs realizing the entire
word form one progression x=rho modulo Q_L, with
rho=-B_L A_L^(-1) modulo Q_L. It has index 2^L.

For exclusive integer phase caps C_j, the full real region is

    max_j(-B_j/A_j) < x < min_j((Q_j C_j-B_j)/A_j).

On the progression the exact integer interval is

    l=max_j ceil((Q_j-B_j)/A_j),
    u=min_j floor((Q_j(C_j-1)-B_j)/A_j).

Every intermediate phase is included. With f=l+((rho-l) mod Q_L),
the number of admissible inputs is max(0,1+floor((u-f)/Q_L)).
This is an exact lattice intersection, with no independence or volume
heuristic. The stronger rounding uses integer phases and is not an
interval asserted to contain every rational admissible input.

For a closed word with D=2^L-m^k!=0 and unit-offset numerator B_1,
the cyclic point is sB_1/D. Its primitive offset index is

    d=abs(D)/gcd(abs(D),B_1).

At odd offset s it is integral exactly when d divides s. Positivity
and height remain necessary. A closed walk in the integer graph enforces
this odd-part condition by literal return to the same integer vertex;
local dyadic parity congruences alone do not replace it.

## Full-word calibrations

All caps below are exclusive and apply at every phase including the end.
The intervals are for candidate integer inputs; an inverted interval is empty.

| Map / word | Cap | Integer interval | Parity progression | d | Cyclic point | Integer hit |
| --- | --- | --- | --- | --- | --- | --- |
| 3x+1 / 10 | 3 | [1,1] | 1 mod 4 | 1 | 1 | yes |
| 3x+1 / 11100 | 16 | [1,3] | 23 mod 32 | 5 | 19/5 | no |
| 3x+5 / 11100 | 77 | [1,19] | 19 mod 32 | 5 | 19 | yes |
| 3x+1 / 1100 | 3 | [2,0] | 3 mod 16 | 7 | 5/7 | no |
| 3x+7 / 1100 | 21 | [1,5] | 5 mod 16 | 7 | 5 | yes |
| 3x-1 / 110 | 11 | [2,5] | 5 mod 8 | 1 | 5 | yes |
| 3x-1 / 11110111000 | 137 | [3,17] | 17 mod 2048 | 1 | 17 | yes |
| 5x+1 / 1110000 | 209 | [1,13] | 13 mod 128 | 1 | 13 | yes |
| 5x+1 / 1100100 | 109 | [1,17] | 17 mod 128 | 1 | 17 | yes |

The real intervals for 19/5 and 5/7 are respectively (0,109/27)
and (0,7/9); both rational cyclic points pass those real bounds.
Their integer lattice intersections are empty. Offset clearings 5 and 7
change the literal injection and cannot be used as unit outputs.
All four native integer controls pass both tests. Their raw D values
are -1,-139,3,3 respectively; ignoring the numerator gcd would wrongly
reject the 5x+1 controls, which have d=1.

Height adds information even when integer closure holds. For the 5x+1
cycle through 13 under strict cap 108, the interval is [1,6] with
residue 13 mod 128, so it is empty although d=1. For the cycle through
17 under cap 208 it is [1,32] with residue 17 mod 128, giving a hit.

## Two regions in one integral source

The [[research/models_computation/finite_binary_carry_surgery/integer_seams|offset-13 long-block construction]]
has source D=2428309 and target D=13, both with primitive offset index
13. The target word 11111000 under cap 2786 has interval [1,355]
and progression 211 mod 256, hence exactly one input, its cyclic point.
Neither word becomes integral when normalized to unit injection.

For an inserted word at source label n_i, use both endpoint caps n_i
and internal caps M=2786. The resulting regions are:

| n_i | Inserted word | Integer interval | Parity progression | Inputs |
| --- | --- | --- | --- | --- |
| 716 | 111000 | [1,715] | 43 mod 64 | 11, including 491 |
| 2174 | 100011111000 | [1,1852] | 1121 mod 4096 | 1, namely 1121 |
| 1087 | 100011111000 | [1,1086] | 1121 mod 4096 | 0 |

Both 2174 and 1087 are labels of the same complete integer source.
Thus source closure does not fill every local seam region. This refutes
an every-seam hit rule, not the possibility of jointly choosing the
nonempty regions: the displayed long schedule does precisely that.

Source integrality does give a size bound on a retained common arc.
If n and x<n realize L equal letters, 2^L divides n-x and hence
2^L<n<=M. A retained arc with starting label below M therefore has
2^L<M; in fact the same strict inequality holds when n=M. When
2^L>=M there is at most one positive input below M for that word.
An inserted word is different: the twelve-step example has index
4096>2786 and its own unique lower input. Treating the retained-word
bound as an insertion exclusion would be false.

The open step is a compatible cyclic selection of integer hits under
the original unit injection. No additional universal lower bound on
compatible hits follows from these formulas or calibrations.

## Evidence

From the repository root run

    uv run --no-sync python wiki/research/models_computation/finite_binary_carry_surgery/evidence/main.py

The entry reconstructs the affine coefficients, exact intervals, indices,
all listed candidate inputs and literal cycles. Its guards remain active
under Python optimization. General formulas have author proofs; passing
the finite calibrations does not verify the global supplier.
