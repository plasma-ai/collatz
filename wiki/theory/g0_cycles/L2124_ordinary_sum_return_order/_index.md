---
name: theory/g0_cycles/L2124_ordinary_sum_return_order
desc: "Ordinary sum closure does not make the full strip return order preserving, even at a reset cut or for initially complementary paths."
tags: []
sources: []
id: L2124
statement: |
  For every primitive positive rational literal +1 word of length 2t,
  total 2a with 3^t<2^a<4^t, nonconstant absolute half-height H and
  integral normalized sum S, the partial t-step return G of the
  dyadic strip graph is nondecreasing on its domain.
status: refuted
tier: 0
depends_on: []
created: 2026-10-26T22:36:06Z
updated: 2026-10-26T22:36:06Z
---

# theory/g0_cycles/L2124_ordinary_sum_return_order

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2124_ordinary_sum_return_order/_refutation|_refutation]]: Three exact unit-forcing return reversals and the full ordinary-source hypothesis each one lacks.

***

The [refutation](_refutation.md) gives exact positive integer strip
paths in the cell (t,a)=(10,16). Further witnesses refute restricting
this order claim to a cut after alpha>H, or to paths whose initial
values sum to S_0. Their source U is nonintegral and their strip graphs
are acyclic. They do not refute a fixed-point supplier for a full
ordinary unit source.

**Standing.** Author-recorded refutation, tier 0. Exact witnesses and
their direct arithmetic checks are retained in the
[shared evidence](../../../research/g0_cycles/coupled_height_excursions/height_strip/evidence/_index.md).

## Roadmap

The repair keeps ordinary complementarity at every phase, including
the boundary valuations {0,H_i}. Its exact remaining claim is
[[theory/g0_cycles/L2126_ordinary_boundary_pair_orientation/_index|L2126]].
