---
name: theory/g0_cycles/L2315_block_response_small_ball/_proof
desc: "Closed-source bit responses are geometric on unused arcs and give a conditional real small-ball bound."
tags: []
sources: []
created: 2026-10-27T14:23:44Z
updated: 2026-10-27T14:23:44Z
---

# theory/g0_cycles/L2315_block_response_small_ball/_proof

Use the literal-source, norm, and original-coefficient conventions in [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/_index|the block-completion formulation]].

## Exact bit responses and conditional small-ball bound

For endpoint-only fixed coefficients, the exact response of y_i to bit r is

```text
d y_i/d epsilon_r = alpha^(i-1-r)/(4*(1-rho))
                   * [1 if r<i, rho if r>=i].
```

This notation denotes an affine difference, not a limiting derivative. After fixing blocks containing interior support labels, the same formula applies to their fixed affine endpoint representations. For Z=sum c_i*y_i,

```text
dZ/d epsilon_r=alpha^(-1-r)/(4*(1-rho))
               *[sum_(i>r)c_i*alpha^i+rho*sum_(i<=r)c_i*alpha^i].
```

In each unused arc the bracket is constant. Thus a nonzero arc response is an exact geometric sequence; no independent mantissa law has been substituted. The formula was checked on all 256 eight-block sources at all nine endpoints (2304 equalities) and on three fixed multi-label forms.

Condition all but m bits in one unused arc, selected ten blocks apart. Since alpha^10>3, their nonzero response magnitudes are separated by a factor greater than three. If d_min is the least selected magnitude, two different bit sums differ by more than d_min/2: the largest differing coefficient exceeds the sum of all smaller ones by more than half its own magnitude. Therefore any interval of length at most d_min/2 contains at most one bit sum, with conditional probability at most 2^(-m). Exact enumeration for m=1,...,8, on the corresponding geometric coefficient strings, confirms the separation. Applying this to a required real window still needs a lower bound on d_min and enough free bits in the particular nonzero-response arc.

For two nonzero original values, fix a candidate sign and pair of two/three valuations for each. Their norm difference is then one exact rational coefficient form with coefficients in Z[1/6], supported on at most eight labels. The response formula applies to this fixed form. Do not condition the random law on those valuations and retain independence: the legitimate use is a union of candidate valuation branches, with every branch counted or exceptional tails charged separately.

A constant branch lying in Z[1/6] is harmless by [[theory/g0_cycles/L2311_local_norm_gap_avoidance/_index|the local normalized-gap argument]]: the actual normalized difference is an even integer. A nonconstant branch needs the quantitative response estimate. On all 256 small block sources, three specified original canonical triangles give 768 exact normalized-difference response checks and 366 distinct rational coefficient forms. There are 224 nonconstant close gaps. These are explicit tests that real cancellation remains present; they are not removed by relabeling them affine aliases. No constant branch occurred in this particular three-triangle sample.

## Verification and controls

This is a complete author-recorded argument for the stated restricted claim. The [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/evidence/_index|shared replay]] specifies each finite test, retains its input words, and checks the four literal integer controls. No finite sample is used as an induction or a global exclusion.
