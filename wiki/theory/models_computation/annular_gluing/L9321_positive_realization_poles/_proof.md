---
name: theory/models_computation/annular_gluing/L9321_positive_realization_poles/_proof
title: "A binary prefix restricts positive integer realizations: argument"
desc: "Exact author-recorded argument with its hypotheses and limitations."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# A binary prefix restricts positive integer realizations: argument

***

An integer matrix represents a directed multigraph, with an entry k
giving k distinguishable parallel edges. Integers in v and w give
nonnegative source and output multiplicities. Remove states not reachable
from a supported source or not able to reach a supported output.

If a remaining strongly connected component has two distinct internal
edges out of a vertex, each edge can be followed by a shortest internal
path back to that vertex. This gives closed walks A,B of lengths at
most s, with different first edges. AB and BA are distinct and have
the same length at most 2s. Prepend a simple path from a source and
append a simple path to an output, each of length at most s-1. At
some index at most 4s-2 there are at least two counted walks, contrary
to the assumed binary coefficient. Edge multiplicities are included by
distinguishing parallel copies.

Thus no productive strongly connected component branches internally.
A finite strongly connected component with edges and no branching is a
simple directed cycle with unit edges. An acyclic singleton has no loop.
In a block triangular ordering, the eigenvalues of the productive matrix
are therefore roots of unity or zero. The formula
v^T(I-XM)^(-1)w shows that every surviving pole lies on the unit circle.
Jordan normal form gives at most polynomial coefficient growth. Since
all coefficients count walks, the convergent sum at 0<u<1 is nonnegative,
and positive if any coefficient is positive.

## A recurrence specialization

For z_n=sum_(j=1)^r c_j z_(n-j) with c_j nonnegative integers,
r binary initial values and the first 4r values binary, all values are
binary. If z_r,...,z_(2r-1) are zero, the next entire state is zero.
Otherwise choose z_i=1 in that range. A coefficient c_j>=2 gives
z_(i+j)>=2 with i+j<=3r-1. Two distinct positive coefficients c_j,c_k
give z_(i+j+k)>=2 via the two intermediate positions, and i+j+k<=4r-1.
Hence at most one coefficient is nonzero and it equals 1; subsequent
values copy earlier binary values. This does not extend to signed or
nonintegral coefficients.

## Scope of the supplier

Disjoint cycles of lengths p,p+1 realize
1/(1-X^p)+X/(1-X^(p+1)) with 2p+1 states. The coefficients remain
binary until index p^2, where they become 2. Thus the conclusion is
about poles and positivity, not perpetual binary behavior. Joining the
cycles at their base vertex instead creates a duplicate at index 2p+1.
These graphs are exact finite tests of the proof's branching mechanism.

The theorem supplies root location only when the required positive integer
realization is already available with 4s-1 observed coefficients. There is
no construction here of a sufficiently small such realization for every
collapsed comparison generator. That uniform existence input remains open.
The formal-series statement itself does not use a Collatz original; the
consumer must still impose one actual positive integer and its dividend.
