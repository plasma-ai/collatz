---
name: research/models_computation/finite_binary_carry_surgery/finite_tests
desc: "Exact finite classification by output-value bounds, with complete control cycles, carry collisions, and a digit-only descent witness."
tags: []
sources: []
created: 2026-10-26T12:16:17Z
updated: 2026-10-26T12:16:17Z
---

# research/models_computation/finite_binary_carry_surgery/finite_tests

Let the source digit width be L. Any output formed by selecting whole
antidiagonal digit chains has all labels below 2^L, whatever its period.
Enumerate the functional graph on integers 1,...,2^L-1, rejecting an
orbit as soon as it exits this interval. This lists all possible positive
output cycles without assuming a bound on the new period.

A candidate cycle is a digit-only reassembly exactly when each of its
complete antidiagonal digit chains occurs in the source alphabet.
Choose a matching source phase for each output phase to obtain the
selector; conversely a selector obviously gives this inclusion.

For full incoming-carry reuse, replace the digit alphabet by D.
[[theory/models_computation/L5200_finite_carry_cylinder/_index|L5200's parity formula]]
recovers every digit from D, so carry-alphabet inclusion is necessary
and sufficient. The candidate is already an actual cycle, hence its
selected history satisfies
[[theory/models_computation/L5201_compensated_carry_reassembly/_index|L5201's exact equations]].
Trailing zero carries are ignored when comparing finite chains.

## Control fixtures

| Map | Complete cycle |
| --- | --- |
| 3x+1 | 1,2 |
| 3x-1 | 5,7,10 |
| 3x-1 | 17,25,37,55,82,41,61,91,136,68,34 |
| 5x+1 | 13,33,83,208,104,52,26 |
| 5x+1 | 17,43,108,54,27,68,34 |
| 5x+1 | 1,3,8,4,2 |
| 3x+1, rational | 19/5,31/5,49/5,76/5,38/5 |
| 3x+1, rational | 5/7,11/7,20/7,10/7 |

The exact checker reconstructs these cycles, tiles, bottom injections
and, for integers, the zero high boundary. It does not truncate rational
cycles into purported finite diagrams.

## Finite coverage

Enumerating every binary parity word of length at most 12 gives
98 distinct nonfixed positive integer cycles for 3x+s with positive odd
s<60. Cyclic rotations and repetitions are deduplicated. Their D states
are distinct within each cycle, as are those of the six integer fixtures.
Consequently their separate carry-matching graph has only the original
successor edge at each vertex.

The complete digit-only output test on those 98 sources and the four
nonterminal controls has just two different outputs: the fixed point 1
from each 3x-1 control. In particular it never gives the cycle through 5
from the cycle through 17, at any output period.

The expanded test enumerates all 325 cycles wholly below 8192 for
3x+s, odd -31<=s<=127. Digit-only reuse sometimes gives another
integer cycle. At s=29 the source

    11,31,61,106,53,94,47,85,142,71,121,196,98,49,88,44,22

with selector (6,12,12,12,12) gives (1,16,8,4,2).
Its maximum falls from 196 to 16. The carries must be recomputed.
Thus the narrower finite failure did not justify universal digit rigidity.

Add all cycles wholly below 16384 for 5x+s,
s in {1,3,5,7,9,11}. The resulting 359 sources admit no different
full-chain output. These bounds cover every possible output of each
source, because its copied digit width stays below the corresponding
power of two. In this family 46 sources have an allowed pairwise edge
other than the original successor; none yields a different complete
output after the global constraints are enforced.

This is a finite classification of the given sources, not of all cycles
of any parameter and not of hypothetical nonterminal 3x+1 cycles.

## A short digit/carry distinction

On (5,7,10) for 3x-1, the constant digit selector phi=1 gives the
fixed point 1. But its selected old incoming chain is (1,0,2,0,...),
whereas the genuine fixed point has chain (1,0,0,...).
The next old chain is (1,0,0,1,0,...).
Thus accepting the recomputed digit orbit is not a test of copied carries.

## Reproduction

The [[research/models_computation/finite_binary_carry_surgery/evidence/_index|retained checker]]
rebuilds the word family and bounded functional graphs from their stated
ranges, verifies the displayed witnesses, and checks the arithmetic
repairs and rational patches. It needs no cached search output or private
input. The universal arguments remain in their proof pages.
