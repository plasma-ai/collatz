---
name: research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/terminal_prefixes
title: "Arbitrary terminating endpoints and the positive-shift boundary"
desc: "Cheap ordinary representatives repair individual seed costs, while complete offset-71 enumeration excludes the entire positive-shift terminating family."
tags: []
sources: []
created: 2026-10-29T02:15:00Z
updated: 2026-10-29T02:15:00Z
---

# Arbitrary terminating endpoints and the positive-shift boundary

***

## A genuine cost repair with a fixed arithmetic test

The splice identities need a literal ordinary prefix U:y->c. A power-of-two
endpoint is one way to certify a continuation to 1, not a necessary
condition on c. The unit word U=11011010 has the complete terminating trace

    123,185,278,139,209,314,157,236,118,59,89,134,67,101,152,76,
    38,19,29,44,22,11,17,26,13,20,10,5,8,4,2,1.

Its U endpoint is 118 and its entire height is 314. The least seed for
the same U ending at a power of two at that cut instead has exponent 158
and 151 bits by
[[theory/models_computation/L9605_terminal_word_completion/_index|L9605]].
This distinction does not produce a unit target cycle.

Two ordinary native certificates show the repair with t>0:

| d | Source n,m | U | R | Seed y,c | Delta,J | h,t | Target/source maximum |
|---|---|---|---|---|---|---|---|
| 13 | 373,653 | 1101 | 1010 | 271,476 | 13,78 | 6,3 | 842/986 |
| 233 | 11734,5875 | 101010 | 1101101 | 3689,1691 | 1631,50561 | 31,8 | 6418/15490 |

At d=13, Z=319, E=39 and the interval is (0,653/16). The seed follows

    271,413,626,313,476,238,119,185,284,142,71,113,176,88,44,22,
    11,23,41,68,34,17,32,16,8,4,2,1.

Its power-endpoint alternative is 19407>Z. At d=233 the source at its
minimum 647 has type (26,16) and D_source=24062143=1631*14753.
The target has Z=4201, E=13048, interval=(55/9,5875/128) and phases

    4201,6418,3209,4930,2465,3814,1907,2977,4582,2291,3553,5446,2723.

The actual seed trace is

    3689,5650,2825,4354,2177,3382,1691,2653,4096,2048,1024,512,
    256,128,64,32,16,8,4,2,1.

Its power-endpoint alternative is 77353>Z. Every actual seed and target
phase is below 15490. The target divisor is 7*233, so the offset alone
does not pay the factor 7. Both primitive conductors remain 233.

By contrast, the two power-endpoint calibrations at offsets 5 and 13 have
Delta|d: 5 divides 5 and 13 divides 13. Every word of their respective
signatures (5,3) and (8,5) is natively integral. They test costs and phases
but no nontrivial target cofactor. None transfers to ordinary unit offset.

For fixed U, changing y changes t and the representation cost, not Delta|J.
These examples enlarge affordable certificates at individual cuts. They do
not establish a larger set of possible output cycles.

## A complete source-only finite construction

Given one source of maximum M, let B_M consist of the positive integers
below M whose actual path hits 1 before leaving (0,M). Generate it backwards
from 1, using 2z and the odd integral positive predecessor (2z-d)/3 when
they lie below M. Every membership has a finite ordinary terminating path.

For every odd y>1 in B_M take each nonempty prefix U up to the first hit
of 1, with endpoint c. Keep Q<=M-1-y and A<=M-1-c, which are necessary
for t>=1. For equal U keep the smallest y within this library. This is
complete for this finite family: lower y lowers every prefix phase and c,
and for a fixed integral target its positive integer displacement remains
positive. It does not claim the globally smallest terminating seed.

Use every actual nonempty proper source arc with q,a<=M-1. For each pair
compute full Delta,J, require Delta|J, and test h, t>0, every native output
phase, closure and the nonterminal acceptance predicate. No target cycle or
carry radius is supplied. The exact domains and accepted minima are:

| Map/source minimum | M | Size of B_M | Distinct U | Arcs | Pairs | Accepted minima |
|---|---:|---:|---:|---:|---:|---|
| 3x+1 / 1 | 2 | 1 | 0 | 0 | 0 | none |
| 3x+71 / 31 | 496 | 26 | 25 | 80 | 2000 | none |
| 3x+233 / 647 | 15490 | 75 | 159 | 320 | 50880 | 983,1079,1159,1223,1535,1655,1907 |
| 3x+13 / 283 | 986 | 384 | 284 | 56 | 15904 | 319 |
| 3x-1 / 5 | 10 | 6 | 2 | 6 | 12 | none |
| 3x-1 / 17 | 136 | 35 | 23 | 70 | 1610 | 5 |
| 5x+1 / 13 | 208 | 26 | 14 | 42 | 588 | 17 |
| 5x+1 / 17 | 108 | 19 | 10 | 36 | 360 | none |

For the control multiplier 5 replace the odd predecessor denominator by 5.
The implementation rejects cycles containing 1; for positive 3x+d it also
rejects the alternating word representing {d,2d}. These predicates are
explicit and are not interchanged with minimum>d. Every observed output
also has a power-endpoint certificate at another cut. Nonemptiness on an
unknown unit source is not proved by this finite decision procedure.

## An uncapped tail still does not make positive shift complete

The offset-71 source is

    31,82,41,97,181,307,496,248,124,62, word 1011110000.

Its complete graph below 496 has just the cycles through 71 (maximum 142,
alternating) and 29 (maximum 262, word 1101101000). For the latter,
positive t and y>=3 force |U|<=8; nonzero integer h forces |R|<=8.
Thus the only possible displayed multiple of its least period 10 is 10.
Every odd target cut and matching proper source arc leaves exactly:

| Z | U | R | y | c | Actual seed fate |
|---:|---|---|---:|---:|---|
| 79 | 101101 | 0001 | 15 | 151 | enters the 29-cycle |
| 151 | 1010001 | 101 | 23 | 52 | enters the 31-cycle |
| 131 | 1000110 | 110 | 3 | 50 | enters the 29-cycle, trace maximum 3988 |

None reaches 1, even allowing its entire tail outside the source cap.
This is a complete native exclusion of the positive-t terminating family,
not a unit-source counterexample. Its normalized source minimum is 31/71.

The signed repair uses R=0, n=31,m=62,U=110110100 and

    Delta=781, J=1562, h=2, Z=29, interval=(-814/9,31),
    e=47, y=579166618653, c=274877906944,
    E=-883455330362, t=-1131184802.

Every target phase is native and below 496. The representative's magnitude
is explicit and supplies no integrality. The stronger long-target example
[[theory/models_computation/L9609_native_signed_splice_cost/_index|L9609]]
forces every terminating representative above the cap and compares large
canonical seeds symbolically. It preserves signed selection as a live
construction while leaving the full unit-source supplier open.
