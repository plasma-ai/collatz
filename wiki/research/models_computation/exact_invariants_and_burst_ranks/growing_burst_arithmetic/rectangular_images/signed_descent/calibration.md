---
name: research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/calibration
title: "Signed calibration: exact quantifiers and rates"
desc: "Finite signed prices, the limits of near-basis rigidity, and the distinction between a first vector and an escaping vector."
tags: []
sources: []
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T00:55:24Z
---

# Signed calibration: exact quantifiers and rates

***

The proved finite calculus is [[theory/models_computation/growing_burst_arithmetic/L8181_finite_signed_window_descent/_index|L8181]].
This page records the hard implications it does not provide.

## Failure of weaker near-root conditions

The selected-basis rigidity implication is refuted by
[[theory/models_computation/growing_burst_arithmetic/L8183_selected_near_basis_rigidity/_index|L8183]]. Full near
bases with maximum norms 40,47,58 coexist with full dominant comparison
bases at (m,J)=(8,18),(9,20),(10,22). Nearness is a thin-slab condition,
not a vector subspace: cancellation can change it. A census of one
particular reduced basis therefore cannot decide nearness of all cheap rows.

Finite all-short-near tests also require nonvacuity and the claimed source.
The binary word `001000101000000` has good leading minors -1 at m=2,3,4.
For a putative source bound y_0<=2^40, all thresholds in L8181's (6)
are below one for m+2<=J<=3m. There are no nonzero short integer rows.
Its least native positive realizer is
4419326270779195761523948409962496, above 2^40. Thus that finite word
does not satisfy the intended fixed-source bound. A length-3m word also
does not contain all windows for J<=3m; those need length 4m-1.

Exact cylinder enumeration with the original coset y_0=106 mod 115
shows that every y_0<=2^20 leaves the binary alphabet before three legal
transitions, and every y_0<=2^30 or <=2^40 before five. The least legal
five-letter source is 1511828488191. Prefix residue representatives cannot
decrease under extension, which justifies this pruning. This is a finite
height bound, not an infinite-path argument.

The open statement would constrain **all** affordable relations on the
same infinite native ordinary source at common good dimensions. Neither
counterexample above refutes it. A proof must turn that source-conditioned
thin slab into an extra relation or a nonzero evaluation with its full
height paid. No such quantitative step is held.

## Decoder first tests and the repeat correction

For c=z-1 at m=1, |c(243/128)|=115/128<256/243=||c||_1 lambda.
Thus even a repeat need not be dominant at this depth. Positivity gives
y_j>y_i for j>i, so monotonicity still certifies a repeat's nonzero value;
for m>=2 the ordinary repeat difference is also dominant.

At (m,J)=(4,10),(8,18),(12,26), native finite decoder cancellation
releases nonzero rows, with coarse paid gains approximately
-118.42,-127.84,-165.54. The originals have 203,287,397 bits, and the
outputs have coefficient l1 heights of 147,177,235 bits. The cancellation
multipliers happen to have magnitude one; the output height remains.
These first tests rule out treating small normalized multipliers as the
entire price. They do not give a universal lower bound on decoder costs.

## First-minimum estimates do not price the escaping direction

For an m by J binary matrix, integer vectors in {0,...,B}^J have at
most (JB+1)^m images. If (B+1)^J>(JB+1)^m, two images coincide, giving
a nonzero kernel vector with l1 norm at most JB. At fixed J/m>1 one can
take B polynomial in J. Thus a generic covolume estimate does not force
the **first** vector to have superlinear logarithmic height.

Product-of-minima estimates and maximal-minor content can sharpen the
first-vector bound; they do not bound the last useful vector outside the
source-zero subspace. All affordable independent rows can lie in that
codimension-one subspace. Rational independence is also not an integral
basis certificate. The elementary pigeonhole proof suffices for this
correction; no proof-unverified import is used as a premise.

The signed consumer's sufficient coefficient budget is

    log2 ||c||_1 + (J-1)log2(243/128) + log2(2(y_0+1)) < 7m,

together with a sufficient nonvanishing certificate. At fixed aspect
this is linear in m, but it must select a useful row. The burst consumer's
bounded critical residual is a different inequality, stated in the
[[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/_index|complete sketch]]. An arbitrary bounded row-gain
residual does not automatically exceed log2 y_0.

The published fixed finite-place/form theorem used in L5196 has fixed
dimension, forms, places and exponent. It supplies no uniform bound on
growing exception constants. The inherited
[[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/quantitative_scope|quantitative scope analysis]]
retains those import hypotheses. The analogous balanced half-aspect room
for multiplier five is 10.5-5log2(5)<0; this calculation does not prohibit
other aspects or identify an actual five-map divergence.

Post-mortem: the signed operation can certify one row without buying two
independent images. The attempted reduction from a selected near basis to
rank degeneracy fails. Preserve the all-relations and same-source
quantifiers; the next useful input must control relative height or escape,
not another arbitrary basis census.
