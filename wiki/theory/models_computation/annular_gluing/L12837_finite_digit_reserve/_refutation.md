---
name: theory/models_computation/annular_gluing/L12837_finite_digit_reserve/_refutation
title: "Fixed digit-window reserves for the native 9/8 map: argument"
desc: "Exact author-recorded argument, controls and limitations."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Fixed digit-window reserves for the native 9/8 map: argument

***

For each w in {1,2,3}, the retained certificate is a positive rational
combination of legal-to-legal edges y->z, with weights summing to 1.
The weighted difference in every window count is nonpositive; every
phase and leading-digit difference is zero. Therefore the weighted sum
of V(y)-V(z) is at most zero for every proposed choice of weights. The
claimed unit descent would instead make it at least one.

For w=1 use weight 1/11 on the sources

\[
7,120,319,383,447,903,1415,1863
\]

and weight 3/11 on source 56, each with its actual successor. The only
nonzero total window difference is -1/11 for digit 4. Both unrestricted
boundary totals are zero. The certificates for w=2 and w=3 have 35 and
267 atoms; their exact rational inputs are retained and checked by the
[[research/models_computation/annular_gluing/coupled_payment/original_bank/nonlinear_comparisons/evidence/_index|coefficient-by-coefficient replay]].
Every source lies between 0 and 131072, and every endpoint is a positive
legal integer. The proof uses the exact dual sums, not an optimizer's status.

## Extension and limits

The obstruction also covers signed window weights if their resulting
potential is globally bounded below on positive legal integers. Regard
length-w windows as edges of the base-eight de Bruijn graph. A negative
cycle could be repeated inside integers with fixed legal low digits and
fixed nonzero leading digit, driving the potential to minus infinity.
Thus no negative cycle is allowed. Shortest-path reweighting then makes
all edge weights nonnegative. The zero-padded digit word starts and ends
at the zero vertex, so this reweighting does not change its total score.
For w=1 the graph has one vertex and the same argument applies.

The raw digit-count attempt already collides at 391->440, whose base-eight
expansions are 607 and 670. The duals include and defeat the phase and
leading-digit repairs. Their different originals are combined only to
refute one universal assignment of coefficients, not concatenated into
one orbit. Arbitrary widths, original-dependent weights and nonlocal
interactions are outside this refutation.
