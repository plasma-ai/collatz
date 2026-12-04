---
name: theory/models_computation/L9681_signed_pair_germ_counterexamples/_proof
desc: "Two complete source words defeat fixed-radius integer germs and every smooth signed native pair; nonlocal odd triples give literal repairs."
tags: []
sources: []
created: 2026-10-29T10:30:00Z
updated: 2026-10-29T10:30:00Z
---

# theory/models_computation/L9681_signed_pair_germ_counterexamples/_proof

***

The two exponent arrays and anchors are the inputs at
`wiki/research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/source_window_selection/affine_bands/evidence/assets/minimum_germs.json`.
They were obtained by fixing actual forward and backward integer paths
and varying the intervening exponent composition, then reconstructing
the entire closed source. Verification uses the arrays, not a seed or
cached verdict. All indices are zero-based in these arrays.

## The exact interval and local obstruction

Write E_j=sum_(i<j)e_i and

    Sigma=sum_(j<K)2^E_j/3^j,
    m=Sigma/(3D/3^K).

Select low positions by the exact inequality 3^j<=2K 2^E_j.
Let s sum their contributions and q count the remaining positions.
Every omitted term is less than 1/(2K), so

    J=[s/(3D/3^K), (s+q/(2K))/(3D/3^K)]

contains m. Since s>=1, its multiplicative width is at most 3/2.
The complete word selects both the interval and its native coordinates.

Suppose n lies in J and all actual affine maps in a chosen window
send n to distinct positive odd integers satisfying its source rows.
An odd form, or a nonzero pair form, whose divisibility and required
nonvanishing are certified using those same integer rows has a nonzero
integer normalized image at n. Its maximum absolute affine value on
J is therefore at least one. This rules out only strict endpoint
certificates of that specified kind. Even forms vanishing at n,
nonlocal certificates of divisibility or nonvanishing, and growing
windows are outside the assertion.

The replay reconstructs all 49 anchor states at offsets -24,...,24.
For both words they are distinct positive odd integers, at least n.
The actual source minimum is at zero and n lies in J. Decimal displays
of the exact intervals are respectively
[179149.793566121,188238.89779135628] and
[230720.46441231787,239807.2200318102]. No decimal decides membership.

## Exhausting all possibly successful signed pairs

Write the full odd original numerators as n_i. Choose thresholds b_2,b_3.
If a signed pair is subunit after exact smooth division, then either

    0<|n_i+-n_j|<D 2^b_2 3^b_3,

or its binary or ternary valuation exceeds the corresponding threshold.
In the latter cases its numerators are equal-residue (difference) or
opposite-residue (sum) modulo 2^(b_2+1) or 3^(b_3+1).
The retained filter enumerates the exact value window and both residue
families, deduplicates index pairs and evaluates every candidate exactly.
Repeated indices are included for sums; equal differences are kept as
zeros. This proves completeness for a negative subunit verdict.
A minimum over just these candidates above one is not a global minimum.

The two words respectively require 27064/18580 and 27422/17834
candidate evaluations for differences/sums; none is subunit. Distinct
native coordinates have no equal-value collisions in either list.
Primitivity, positivity, closure, original D and odd native numerators
are checked directly from each full array. The filter agrees with a
literal exhaustive check on all 305 primitive positive-conductor words
over {1,2,3} of lengths two through five.

## The two nonlocal repairs

For the first word I=(x_5+x_61-q_55)/3^12. Its original numerator
is odd and has ternary level twelve. [[theory/models_computation/L9679_native_smooth_literal_compiler/_index|L9679 compiles this using actual predecessor rows]].
The even vector U-I has coefficients

    95505 q_55 +15088946634348 x_0 -10059297756232 x_1
      +735064263407 x_5 -24202 x_43 +12101 x_49
      -95505 x_61 -177644 x_15594.

Its mass, height and support are those in the statement. The exact
maximum of |I| at the endpoints of J is below 849154/10^6.
For the second word I=(x_60+x_41-x_66)/27, and U-I is

    -36 x_0+24 x_1+8 x_38-19 x_41
      +5 x_57-3 x_60-10 x_63+3 x_66.

This vector has sum -28, mass 108, height 36 and support eight.
Its image is in (768348/10^6,1231652/10^6), throughout J.
The checker verifies the original-numerator equalities, the exact
valuation levels, the endpoint bounds and all costs. In particular
these are literal vectors of magnitude strictly between zero and two.

Both repairs use rows outside the fixed minimum window and the complete
positive-height interval. If either source were ordinary, all native
coordinates would be odd integers, contradicting the even residual.
There is no assumed denominator defect in that implication. Selection
of comparable certificates for every ordinary word remains open.
