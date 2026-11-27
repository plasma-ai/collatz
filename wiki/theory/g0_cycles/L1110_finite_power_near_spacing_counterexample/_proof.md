---
name: theory/g0_cycles/L1110_finite_power_near_spacing_counterexample/_proof
title: "Finite-power near counterword: exact proof"
desc: "A direct power-coefficient construction, its integer interface, and all pair comparisons for forty powers at forty-one anchors."
tags: []
sources: []
created: 2026-10-24T00:00:00Z
updated: 2026-10-24T00:00:00Z
---

# Finite-power near counterword: exact proof

***

## Primitive power coefficients and integer interface

For j=1,...,40, the indices i and i-jh are distinct modulo K=41.
The extended floors give the two coefficient exponents of (1-M^j)v:

    E_i=d_i,
    F_i=ju+C_(i-jh)-C_i+d_(i-jh),
    e=min_i(E_i,F_i),
    L_i=2^(E_i-e),       R_i=2^(F_i-e).

Both coefficient lists are integral, and some entry is one, so their gcd
is one. Thus this is precisely dyadic clearing followed by primitive
integer-matrix normalization. Set

    x_i=L_i y_i-R_i y_(i-jh),       b_i=L_i-R_i.

Because M commutes with U, the actual L1090 recurrence (U-3)v=2^d
implies 2^c_i*x_(i+1)=3*x_i+b_i. Integral original y would give
integral x. Subtracting matched complete future and past affine
compositions then gives the spacing divisor 2^s*3^t for nonzero
differences. The same subtraction for original parity compositions
gives 2^r*3^o. These are necessary real inequalities for integral
states; their converse is not claimed.

## Actual word and finite verification

Take the word

```text
10011010000110011101001100100110011111101110111111111011110111100
```

Direct composition gives

    Delta=2^65-3^41=420491770248316829,
    n_0=36843124845882485658313/Delta,
    min n_i=61772795608092877603/Delta.

The reduced denominator is D=Delta. Every literal numerator parity
agrees with the word, the last branch returns to n_0, and all 65
states are distinct and positive. The word is therefore primitive.
The least positive Bezout choice is h=12,u=19, since
65*12-41*19=1 and 1<=12<41, and it is near because 3^12>2^19.

All 2080 original pairs have ratio at least

    971770115286581163/Delta > 1.

The minimum occurs at indices (33,34), with r=5 and o=0.
For j=1 and every odd anchor, all 820 transformed pairs pass, with
overall minimum

    1005650126581194120/Delta > 1.

It occurs at shortcut anchor 0 and transformed indices (7,12), with
empty matched contexts. At every anchor at least four pairs have a
nonempty matched source context. All transformed coordinates are
positive and all pair differences are nonzero.

The checker reconstructs the coefficients and source at each anchor
for every j=1,...,40, then recomputes the complete matching blocks
for each pair. There are

    40*41*820 = 1344800

transformed pair tests. Every one passes, and the minimum over this
whole finite family is the displayed j=1 minimum. Positivity and
nonzero pair differences are checked throughout the family as well.
The word and asserted values are retained in
`wiki/research/g0_cycles/all_anchor_near_spacing/evidence/assets/witnesses.json`;
the replay uses exact integers and rational arithmetic to derive the
actual orbit and every test afresh.

These finite facts falsify the supplier demanding a violation among
these original, all-anchor and powers-1-through-K-1 tests for every
primitive positive-conductor near word.

## Limits and controls

The exponent range is part of the statement. Since M^K=2^(-g) I,
replacing j by j+K changes the ratio of the two coefficients inside
1-M^j. Primitive normalization does not make that replacement
periodic. No conclusion for all positive integer j follows here.
If K divides jh, the two coefficients act on the same column and
must be merged before matrix-entry normalization; those cases are
outside this finite family.

The signed integer 3x-1 and negative 3x+1 controls, and the 5x+1
controls with their correct multiplier, pass all nonzero tested
differences. Zero differences are omitted. The complete source labels
retain the actual signed offset. This is the precise sign-neutral
integer consumer; positivity and the near inequality supply no
converse from spacing to integrality.

The full original conductor and literal source one are retained in
the witness. Its denominator exceeds one. The near and far
integer-cycle exclusions remain separate open problems.
