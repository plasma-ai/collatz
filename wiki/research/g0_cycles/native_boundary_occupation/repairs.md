---
name: research/g0_cycles/native_boundary_occupation/repairs
title: "Exact repair tests and their scopes"
desc: "Complete clock graphs, offset controls, coupled word trades, and the precise surviving supplier."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Exact repair tests and their scopes

***

## Primitive-determinant denominator repair

Replacing positive integer content by a reduced content `p/d` with both `p,d`
dividing the primitive determinant, or merely `d` dividing it, changes the
finite terminal input-core set. It now depends on the source determinant.
Neither terminal exclusion nor source coverage transfers automatically.

The helper `repair_graph.py` enumerates all states for a supplied source and
target, grouped by content. For two states the slope equations are

    n-m=Delta v2(rho),  h-k=Delta v3(rho).

Write `n=n0+rN`, `k=k0+rK`, `m=m0+sL`, `h=h0+sH`. The determinant
`N*H-L*K` is nonzero on the tested source/target pairs, so the two equations
have a unique rational solution for the winding counts. Keep exactly the
nonnegative integral solutions and check both affine coefficients. Add
zero-clock point switches. An SCC has a closed walk with both clocks positive
exactly when it contains an edge positive in each clock (possibly different
edges). Thus there is no arbitrary winding horizon in these verdicts.

| Source | Content rule | Boundary rows | Runs | Level-matched end pairs | Terminal walk |
| --- | --- | --- | --- | --- | --- |
| q=71, 3985 | primitive numerator | 2 | 1 | 0 | no |
| q=71, 3985 | numerator and denominator divide D | 10 | 3 | 6 | no |
| q=71, 3985 | denominator divides D | 10 | 3 | 6 | no |
| q=1753, 6431 | primitive numerator | 0 | 0 | 0 | no |
| q=1753, 6431 | either denominator rule | 4 | 2 | 5 | no |
| q=5, 19 | any of these rules | 5 | 10 | 641 | yes |
| 3x-1, 17 | any of these rules | 3 | 1 | 0 | no |
| 3x-1, 5 | any of these rules | 3 | 1 | 0 | yes |
| 5x+1, 13 | primitive numerator | 1 | 1 | 8 | no |
| 5x+1, 13 | either denominator rule | 3 | 2 | 33 | yes |
| 5x+1, 17 | either denominator rule | 3 | 1 | 8 | no |

For the sign/multiplier controls use their actual terminal cycles and negative
palette magnitudes `{1,2}`. They are separate maps, not substituted hypotheses
of the unit theorem. The q=71 primitive catalogue has excess 7 and boundary
budget 12; its two rows are 3985 and 6013, ending in one run at
`6013+10*71=83*3^4`. Counting both rows as independent charges is unnecessary.
The q=5 controls require terminal schedules to be retained as successes.

The complete finite graph below source maximum 52174 at q=71 has precisely
three output cycles: terminal, through 29, and through 31. The through-29
mixed-anchor return is L11494. The through-31 cycle has no boundary states
in the tested bidivisor class. Below source maximum 25868 at q=1753, only
`(1753,3506)` is a cycle, and there is no terminal walk in the tested classes.
This refutes an offset-uniform supplier, not an original-unit supplier.
The affine mean `(3X_0+2X_11-15q)/8=q` for the q=1753 source is a different
completion and does not belong to the native chart theorem.

## Word repairs with the determinant paid

The direct word consumer on the owner page separates exact lattice payment
from whole-height payment. Exchanging adjacent homogeneous blocks `1^s` and
`0^r` changes the carry, up to sign and an outer 2,3-unit, by

    (2^r-1)*(3^s-2^s).

This product is outside the two separate single-letter obstructions in
L11496: different determinant factors may be paid by its two factors.
For multiplier `a`, replace the second factor by `(a^s-2^s)/(a-2)`.
`homogeneous_trades.py` tests every such actual cut, including cyclic cuts,
and independently reconstructs the whole native output on every paid word.

| Map and source | Actual block cuts | Integral outputs by cut | Distinct output maxima |
| --- | --- | --- | --- |
| 3x+71, 3985 | 48 | 0 | none |
| 3x+1753, 6431 | 34 | 0 | none |
| 3x+5, 19 | 12 | 12 | 58, 76 |
| 3x+5, 187 | 66 | 0 | none |
| 3x-1, 5 | 4 | 4 | 10 |
| 3x-1, 17 | 28 | 0 | none |
| 5x+1, 13 | 24 | 16 | 108, 208 |
| 5x+1, 17 | 12 | 6 | 108, 208 |

Two disjoint adjacent exchanges provide a separate first test of cancellation.
For q=71/source3985, all 14 one-exchange and 83 two-exchange candidate words
fail the residual lattice. For q=1753/source6431, all 12 single candidates
fail, while 4 of 61 double candidates are integral:

| Entrance | Whole maximum |
| --- | --- |
| 6323 | 26210 |
| 6559 | 26354 |
| 6575 | 26354 |
| 20534 | 26210 |

The original entrance is 6431 and whole maximum 25868. Thus the smaller
entrance 6323 does not give whole-height descent. All output parities and
closures are checked. At q=5, the single exchange `11100 -> 11010` gives
the strict descent from maximum 76 to 58. The script retains this success.

These finite failures leave a coupled-move supplier unknown. Increasing a
census does not supply the needed theorem. A successful repair must construct
both determinant cancellation and strict control of every cyclic carry on the
one actual source, not just minimize a chosen entrance.

## Enlargements and local forcing

L11497's CRT prefixes refute bounded-prefix coverage, but are not countercycles.
L11498's positive means give arbitrarily high actual unit prefixes landing
at 1, so fixed input-height recovery for those means is false. Its full
conditional mean attachment uses two actual phases and the negative phase
`-1`; the resulting maps are outside the palette at large inputs.
Arbitrary rational contents, or numerator and denominator divisibility by a
freely chosen winding determinant, also admit terminal attachment. Recovery
in either enlarged class is as strong as the positive-cycle target.

The original-unit supplier remains unknown. No result here makes a source
coincidence, a periodic seed, full cyclic closure, or strict height payment
automatic in the original class.

## Precisely scoped mechanisms for further investigation

An all-exponent version of the fixed-jump divisor compiler could classify
whether large one-boundary operations exist. Its first test is the exact
congruence and divisibility system of L11495, including the tested near-unit
jump `(1054,665)`, which has no guards despite passing the coarse height bound.
This is a possible barrier tool, not an asserted source supplier.

A coupled-block factor allocation or compensated packet would need to prove
`D | Delta C` and lower every rotated carry simultaneously. Its first tests
are the complete actual-cut tables above and the q=1753 double-exchange
counterexample to entrance-only descent. No mechanism proving that simultaneous
selection for every original unit source is known here.
