---
name: theory/models_computation/L7703_guarded_window_rank_obstruction/_proof
title: "Exact rational cores exclude every finite lexicographic completion"
desc: "A positive linear dependence makes each remaining row zero for every admissible coordinate, independent of the optimizer used to discover the witness."
tags: []
sources: []
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T03:49:07Z
---

# Exact rational cores exclude every finite lexicographic completion

***

For a genuine rewrite instance let \(D_i\) be the vector of window
counts before minus those after the rewrite. Nonnegative weights \(w\)
give change \(D_iw\). For each fixed width, retain the exact rational
certificate in
`wiki/research/models_computation/automatic_order_compatibility/evidence/assets/rank_guarded_<k>_peel.json`.
Its core supplies positive numbers \(\lambda_i\) for every row with

\[
 \sum_i\lambda_iD_i\le0
 \quad\text{coordinatewise}.
\]

If \(w\ge0\) and \(D_iw\ge0\) for all core rows, then
\(0\le\sum_i\lambda_iD_iw\le0\). Every summand is nonnegative and
every multiplier is positive, so \(D_iw=0\) on every core row.

Suppose a finite lexicographic tuple is weak on all legal rewrites. Its
first coordinate must be weak on every core row and hence vanishes there.
The same argument applies to the second coordinate, then inductively to
every coordinate. Every core rewrite is therefore tied by the whole
tuple. Each of the four certified cores contains an actual instance of
each dynamic kind, so neither kind can be strictly paid on all instances.
This argument does not assume that the coordinates were chosen by the
discovery algorithm, nor does it use a floating-point optimizer verdict.

The finite generator enumerates left and right binary contexts of length
at most \(k-1\), with left context empty for a boundary rule and right
context empty for a dynamic rule. It takes their exact padded window
differences and deduplicates identical rows within each rule. For an
auxiliary rule, a short right context is retained only when the whole
one-ternary word has value two modulo three. A full \((k-1)\)-symbol
right context can be extended beyond the affected windows; the generator
supplies explicit binary bits giving residue two. Each retained row thus
has an actual reachable source by L7702. To exclude a rank, this finite
set of actual instances suffices; completeness of the local enumeration
is not needed for the negative conclusion.

| Width | Distinct initial rows | Certified core rows |
| ---: | ---: | ---: |
| 2 | 55 | 54 |
| 3 | 239 | 237 |
| 4 | 991 | 988 |
| 5 | 4031 | 4017 |

The evidence rebuilds the mathematical rows, checks all positive
multipliers and the coordinatewise nonpositive sum using exact fractions,
and requires a core instance of each dynamic kind. It also checks any
preceding nonnegative peeling weights, though those weights are not
needed for the impossibility argument. The certificates' displayed
contexts are checked as legal guarded rewrites with matching window
differences; a file's saved success label is never consumed.
