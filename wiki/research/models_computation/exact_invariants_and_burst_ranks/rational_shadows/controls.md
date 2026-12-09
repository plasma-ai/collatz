---
name: research/models_computation/exact_invariants_and_burst_ranks/rational_shadows/controls
title: "Literal controls and the original integer"
desc: "Full negative and multiplier-five cycles test the exact scope of shadow credit and least-source monotonicity."
tags: []
sources: []
created: 2026-10-26T13:13:18Z
updated: 2026-12-09T06:46:49Z
---

# Literal controls and the original integer

***

For a literal an+b map a carried negative shadow has c'=(ac-b)/2 on
an odd step. With psi=d-log2(1+c), the odd loss is

    log2((2+ac-b)/(1+c)).                        (12)

For 3n-1 this equals log2 3 while c is positive. But the pullback
language from -1 no longer stays in c>=1. The complete positive cycles
are

    5,7,10;
    17,25,37,55,82,41,61,91,136,68,34.

Pulling -1 backward through the first cycle once gives -1/3 and twice
gives +7/27. Through the second cycle once gives +35/243. Thus this
particular negative-shadow closure is absent, as the signs in the
literal inverse formulas predict; it is not a successful general budget.

For 5n+1 the two complete positive cycles tested are

    13,33,83,208,104,52,26;
    17,43,108,54,27,68,34.

Here a genuine negative inverse language exists, based at the odd fixed
shadow -1/3. Its magnitudes stay >=1/3, and (12) is at least one in
base-2 logarithm. Direct carry tests from endpoint seed -1 around all
four finite repeated horizons also have this positive odd credit.
For example the first cycle's backward shadow after r turns has magnitude

    c_r=-13+14*(128/125)^r,

and its initial score is

    U_r=2^(7r+1)/(14*(128/125)^r-12),

which tends to infinity. Primitive denominators are powers of five;
the same denominator/cofactor accounting does not supply a finite
budget around these cycles. Consequently local shadow availability,
the positive odd credit, and normalization are not a plus-three-specific
termination argument. Any future proof of GAP 1 must identify its
additional plus-three input and fail the complete 5n+1 cycle test.

The integer height inequality and primitive divisibility in the
[accounting argument](accounting.md), and the exact least sources in
the [literal-word argument](literal_words.md), use ordinary positive integers. Negative rational
centers and CRT families are used only at their stated scopes. No finite
path family, density estimate, or compactness limit is promoted to one
infinite positive integer orbit.

The hardest global link remains GAP 1 and is C-equivalent. The restricted
test family consisting of infinite w_h concatenations is only a hard
instance: excluding that family would not by itself prove C. There is
no independently confirmed strictly weaker K statement here. In the unrestricted
problem the proposed tool remains a literal-word switching estimate that
controls ternary escape and all positive debits at the fixed original
integer. The scalar, normalization-only, cofactor, interval, mixed-place
relaxation, and short-packet versions fail at their stated scopes. No global arithmetic supplier was found.

Least-source monotonicity has the same limitation on the full parity
cylinder tree of either control map: along an actual positive cycle,
the least representative stabilizes on the fixed source once the
modulus exceeds it. This does not assert that a control cycle has the
restricted w_h language. The missing plus-three-specific arithmetic
must enter the global budget, not these local identities.
