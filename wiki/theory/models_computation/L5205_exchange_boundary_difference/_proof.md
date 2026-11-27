---
name: theory/models_computation/L5205_exchange_boundary_difference/_proof
desc: "Exact block subtraction preserves sign; forced small magnitude cycles are terminal, nonpositive, or have denominator thirteen."
tags: []
sources: []
created: 2026-10-27T08:30:00Z
updated: 2026-10-27T08:45:19Z
---

# theory/models_computation/L5205_exchange_boundary_difference/_proof

Use the aligned words in
[[theory/models_computation/L5205_exchange_boundary_difference/_index|L5205]].
A zero difference at any phase would identify the two literal forward
orbits at that phase. Their ensuing parities, and hence their complete
aligned periodic words, would agree. A nonempty exchange layer makes
that impossible.

Subtract the affine maps of each block:

    untouched 0:          delta -> delta/2,
    untouched 1:          delta -> 3delta/2,
    source 10, target 01: delta -> (3delta-1)/4,
    source 01, target 10: delta -> (3delta+1)/4.

At an untouched letter the input labels have equal parity, so delta
is even. At an exchanged block they have opposite parity, so delta
is odd. Whenever these updates are integral, all preserve the sign
of a nonzero integer delta. Thus the sign is fixed at boundaries.

For eta=abs(delta), integrality at an odd state forces (3eta+1)/4
if eta=1 modulo 4, and (3eta-1)/4 if eta=3 modulo 4. This is
floor((3eta+1)/4). At an even state the two possible updates are
eta/2 and 3eta/2.

Consider the minimum of a finite closed magnitude orbit.

If it contains 1, that state maps to itself and closure forces the
whole orbit to be 1. For positive delta every block must then have
source 01 and target 10; for negative delta these are interchanged.
The unique fixed cycles of these alternating words are terminal.

If its minimum is 2 or 3 and it avoids 1, the forward orbit is
forced to repeat 2 -> 3 -> 2. The even expansion at 2 is an
untouched odd letter, and the other block is an exchanged pair.
Each repetition therefore has length 3 and two odd letters.
Its full affine slope is 9/8>1 and its constant term is positive,
so it cannot have a positive fixed point.

If the minimum lies between 4 and 7, it avoids the preceding cases.
The forced closed orbit is

    4 -> 6 -> 9 -> 7 -> 5 -> 4.

Indeed at 4 and 6 the halving choices enter the excluded smaller
states; the odd updates at 9,7,5 are forced. Starting at 5,6 or 7
also enters this orbit. For positive delta its source and target
words are 11011001 and 11100110. For negative delta they interchange.
Their fixed cycles, in those cuts, are

    (383,581,878,439,665,1004,502,251)/13,
    (331,503,761,1148,574,287,437,662)/13.

The boundary indices are 0,1,2,4,6, and their differences are
4,6,9,7,5. Every phase has reduced denominator 13. Repeating or
rotating a word cannot change that integrality failure. The assumed
integer cycles therefore have no boundary magnitude below 8 unless
they are terminal.

For the control 3x-1, the constant in the exchanged update changes
sign. The words 110 and 101 of the cycle through 5 realize the
2 -> 3 -> 2 magnitude orbit; their denominator 8-9 is negative
and their injection numerator is also negative. The positive-unit
exclusion does not apply. For 5x+1 the exchanged coefficient is 5,
so the odd magnitude rule is different and need not decrease.
The denominator-13 exclusion specifically uses actual integer labels,
not just integral differences between rational labels.
