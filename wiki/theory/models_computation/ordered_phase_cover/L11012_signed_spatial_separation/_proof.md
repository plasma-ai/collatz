---
name: theory/models_computation/ordered_phase_cover/L11012_signed_spatial_separation/_proof
desc: "Proof retaining the exact word, hypotheses and remaining consumers."
tags: []
sources: []
created: 2026-10-29T04:22:44Z
updated: 2026-10-29T04:22:44Z
---

# theory/models_computation/ordered_phase_cover/L11012_signed_spatial_separation/_proof

***

## Exact balanced equation

For p<=q, E_(q,p) equals four when q-p is outside J and two when it
is in J. For p>q the twisted factor gives two when q-p+r is outside
J and one when it is in J. Subtract twice sum Q=0 from the row.
This gives the stated signed equation with coefficients 2, 0 and -1.
The coordinate q is a polynomial coordinate; no unsupported identification
with actual sorted phase rank is made.

Every positive coefficient has p<=q. A negative coefficient at column z
has q-z+r in J, hence z>=q+r-d. Therefore z-p>=r-d. Each edge strictly
increases an index in {0,...,r-1}, proving the path bound. Since
d<t<3r/4, r-d>r/4 and a path has at most three edges.

In a literal summation cascade, the new negative variable has all
previous variables positive in the chosen row. Such a chain would be
a directed path here. A long chain cannot be embedded merely by selecting
rows and columns. This conclusion does not survive arbitrary row operations
without another argument. Rows having no negative coefficient can also
impose difficult subset-sum constraints. No integer cost bound follows here.

## Wider heights and exact first tests

The 17-phase J={2,4,7} matrix has minimum sign jump ten and longest
tested window path one. The dense 306-phase matrix has max J=178,
minimum sign jump 128 and longest tested path two. Every signed entry
and edge is reconstructed from the retained complete words.

An extension to arbitrary heights is false. On the retained complete
306-phase wide word, its original unit polynomial needs scale 8388608.
At time one, q=179,p=1, subtracting half that scale gives -4063232,
although p<=q. The corresponding value for the prime word is -131064
with scale 262144. Their respective levels at q-p=178 are six and
fifteen. These are exact dyadic coefficients, not rounded phases.
A multi-height construction must retain the correlated levels; the
single-layer sign separation cannot be assumed there.
