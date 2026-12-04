---
name: theory/models_computation/annular_gluing/L12834_small_height_comparison_supplier/_refutation
title: "A universal small-height comparison supplier"
desc: "Exact argument, dependency roles, controls and limits of the stated result."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# A universal small-height comparison supplier

***

## Exact finite counterexample

The word in the shared evidence asset `height_word.json` has384 digits
in complementary pairs. For d=288 its95 by289 convolution matrix has
columns of weight47 or48. The evidence recomputes this from the word.
If an integer kernel vector has l1 norm at most7, separate its positive
and negative coefficient units, with counts p,q and p+q<=7. When p>q,
p*47>q*48; the reverse case is symmetric. Thus a nonzero relation would
require p=q<=3.

Encode each binary column in base4. A sum of at most three columns has
no carries, so equal integers mean equal column sums. The checker
enumerates every unordered multiset of columns, allowing repetitions,
of each size1,2,3. All sums are distinct within a size: the exact counts
are289,41905,4064785. Therefore equal positive and negative sums have
the same multisets, giving the zero vector, a contradiction.

Every comparison of degree at most288 pads to this kernel. This refutes
the universal statement over the entire kernel, not just a selected
lattice basis. The counterexample is the retained word; the finite
reduction and exhaustive check are author-recorded, tier0.

## A repair on the same word

The asset `height_repair.json` retains a degree198 row for P=9,Q=8,
with coefficient l1 norm480955503 and a valid real sign guard. Its
weighted cost T satisfies8^384>2^496 T. One compatible positive
integer follows the entire word and the retained64-digit continuation;
the certificate uses that same original. Thus the finite obstruction
does not refute arbitrary height, adaptive degree, or an eventual
supplier restricted to one actual infinite source.
