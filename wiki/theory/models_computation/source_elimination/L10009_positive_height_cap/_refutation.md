---
name: theory/models_computation/source_elimination/L10009_positive_height_cap/_refutation
desc: "The original-coordinate cap H<=A^32 fails before any formal merger on j=68, although that same original later pays."
tags: []
sources: []
created: "2026-10-28T15:30:00Z"
updated: 2026-10-28T15:45:36Z
---

# theory/models_computation/source_elimination/L10009_positive_height_cap/_refutation

***

Take the single prescribed original j=68, A=8656681456838. Its first
positive carry is at tau=25. At t=1369 its odd count is 690 and its
positive carry has 1377 binary digits. The exact carry, the entire native
word, and the integer A^32 are retained in
`continuation/evidence/assets/absolute_cap_counterexample.json` relative
to the [[research/models_computation/recursive_source_guards/changing_centers/_index|changing-center research page]].
The exact comparison gives H_1369>A^32, whereas no earlier positive
state violates the cap.

The evidence recomputes the source and all 2739 donor trajectories with
-1369<=d<=1369, comparing both affine coefficients and constants at
every clock through 1369. None merges formally. This range is complete:
at a formal merger d=o_source-o_donor, so |d|<=t. Moreover every tested
donor satisfies 1<=A+d<N-1 for this same original. Modular arithmetic
uses more source bits than the full requested trajectory consumes;
it determines the actual native words of these fixed positive integers.

The same original has a checked payment at clock 2536, with offsets -59
and 46. The finite sub-bank replay retains -59. Earliestness after 1369
over all possible offsets is not claimed. This is a refutation of the
quantitative cap, not of eventual payment or of the C target.

For c>0 the rational zero-tail center -c/3^o is reduced: c is odd after
the first O and is never divisible by 3. E leaves H unchanged; O changes
c to 3c+2^t and triples its denominator. Hence H grows by at least a
factor of 3 on each O. Its logarithmic increments telescope exactly,
but that identity supplies no cap. A larger fitted exponent is not
established by this counterexample.
