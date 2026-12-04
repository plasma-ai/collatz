---
name: theory/g0_cycles/L7910_normalized_source_flow_obstruction/_proof
desc: "A primitive two-traversal source supports a fractional vertex after one-unit-per-phase normalization, blocking source-face rounding."
tags: []
sources: []
created: 2026-10-27T14:39:01Z
updated: 2026-10-27T14:39:01Z
---

# theory/g0_cycles/L7910_normalized_source_flow_obstruction/_proof

***

Restrict all edges outside the simple cycle to zero. This is a face
of the nonnegative flow polytope. Conservation at each cycle vertex
forces the two incident cycle edge weights to agree; hence every
cycle edge has one common weight w. There are exactly two cycle
edges through each phase, so phase normalization gives $2w=1$.
The face is the single point with all cycle edge weights $1/2$.
It is a vertex of the whole polytope, and it is not integral.

Number the cycle edges $0,\ldots,2t-1$. Take the $2t-1$ rows
$w_j-w_{j+1}=0$ and the row $w_0+w_t=1$. Eliminating the successive
differences leaves $2w_0=1$. Equivalently use the unimodular variable
change consisting of $w_0$ and the consecutive differences. The
square coefficient matrix therefore has determinant of absolute
value 2. Ordinary incidence-matrix integrality does not survive this
normalization.

For the coupled-source application, set
$$G(R)=3R+\operatorname{low}(R),\qquad
(i,R)\longmapsto(i+1\bmod t,G(R)/2^{\alpha_i})$$
whenever both rows are positive integers in their phase boxes
$0<R<S_i$. This is a finite deterministic graph. The actual P and Q
rows lie strictly inside their boxes and exchange after t phases.
They give a 2t-cycle. The two source vertices in a phase are distinct:
when $H_i>0$ their valuations differ, and when $H_i=0$ equality would
identify two odd source values half a period apart. Primitivity
excludes the latter. Vertices of different phases are distinct by
construction, so the cycle is simple.

The abstract result applies. Selecting only source rows while
retaining complete ordinary edge adjacency follows the same 2t-cycle
and cannot produce a t-cycle. A possible t-cycle target lies on a
different directed cycle in the deterministic graph. Introducing other
rows, changing agreement bits or changing correlations is outside the
excluded source face. This generic argument works for other multipliers
and signs; it provides no unit-specific source-exclusion argument.
