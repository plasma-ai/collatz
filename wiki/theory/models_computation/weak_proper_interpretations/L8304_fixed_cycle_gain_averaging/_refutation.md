---
name: theory/models_computation/weak_proper_interpretations/L8304_fixed_cycle_gain_averaging/_refutation
desc: "Exact positive drift of every balanced period produces quadratic gain even after averaging all four cycle points."
tags: []
sources: []
created: 2026-10-28T03:02:10Z
updated: 2026-10-28T03:02:10Z
---

# theory/models_computation/weak_proper_interpretations/L8304_fixed_cycle_gain_averaging/_refutation

Let R_0,R_1 and v be as in the statement, and set G_0(x)=R_0 x-v,
G_1(x)=R_1 x+v. They are orthogonal affine maps with zero mean translation.
The rational shortcut cycle is

    -19/11 -> -23/11 -> -29/11 -> -38/11 -> -19/11.

For each numerator a, extract binary digits by

    b=a mod 2,  a_next=(a-11b)/2.

After eight digits the rational extraction state lies on a ten-step cycle.
Its ten bits have five ones. The four exact periods and squared drift
coefficients are retained in `evidence/assets/period_drifts.json` and rebuilt
by `evidence/main.py`. The finite test includes return of the rational state,
which proves repetition indefinitely rather than just matching a few blocks.

For a period word read least significant first, multiply its homogeneous
affine matrices in that same order. Write the result as x -> Rx+c.
For an orthogonal R, write c=w+(I-R)t, where w is its projection onto
Fix(R). Then the translation of the kth power is kw+(I-R^k)t. Thus its
squared norm from any fixed starting state is

    k^2 ||w||^2 + O(k).

Every one of the four period products has a one-dimensional fixed axis with
nonzero projection of c. The exact rational values ||w||^2 in the asset
are positive and equal. The fixed eight-bit bottom block has orthogonal
linear part, so applying it changes only the O(k) term. At j=8+20k there
are 2k period blocks. Each summand in the proposed average therefore has
leading coefficient 4||w||^2 k^2. Their average is quadratic, not O(j).

The rationals select finite binary suffixes only. When attached to an actual
leading one, these give positive integers, but no orbit is inferred divergent.
The result is confined to the proposed gain estimate; it makes no assertion
about 3x-1 or 5x+1 boundedness. Other period families or an arithmetic
distribution over many periods are outside this counterexample.
