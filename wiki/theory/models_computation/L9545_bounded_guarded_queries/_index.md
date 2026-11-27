---
name: theory/models_computation/L9545_bounded_guarded_queries
desc: "Exact bounded source and image queries for ordered guarded compositions, using monotone intersections and paired periodic rows."
tags: []
sources: []
id: L9545
statement: |
  For G_A(d)=2d/3 guarded by 3|d and G_B(d)=floor((4d+1)/3), any finite
  ordered concatenation tree admits terminating bounded queries that return
  the least surviving source in a prescribed finite nonnegative integer interval,
  paired with its actual image, or certify that interval empty; the dual
  image query has the same property. The recursive alternating-intersection
  construction uses exact forward and reverse upper bounds. Periodic
  batching may use the source/image rows of its two children without
  materializing all composite rows. No uniform polynomial complexity or
  asymptotic survivor-floor bound is asserted.
status: proved
tier: 0
depends_on:
  - L9541
created: 2026-10-28T05:32:03Z
updated: 2026-10-28T05:32:03Z
---

# theory/models_computation/L9545_bounded_guarded_queries

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9545_bounded_guarded_queries/_proof|_proof]]: Monotone alternating intersections with finite coordinate ceilings preserve all guards, signed corrections and the original source interval.

[[theory/models_computation/L9545_bounded_guarded_queries/evidence/_index|evidence/]]: Complete bounded-query tests and paired periodic batching with finite exclusions through characteristic length 665.

***

Author-recorded theorem, tier 0. The [proof](_proof.md) defines the queries,
their bounds and their termination measure. The
[local evidence](evidence/_index.md) checks complete small-word intervals,
an independently implemented modular successor and characteristic words
through length 665, keeping the initial $B$ separate.

**Dependency roles.** The sole arithmetic premise is the exact guarded source/image graph of
[[theory/models_computation/L9541_exact_guarded_composition_certificates/_index|L9541]].

## Roadmap

The bounded-query correctness theorem is complete at author standing.
The open use is an interval-cover induction proving
[[theory/models_computation/L9536_dyadic_standard_power_floor/_index|L9536]].
Finite query success supplies no such induction. The retained $2^{30}$
checks are tests of this certificate representation; stronger $2^{32}$
floors for the standard squares already follow from that claim's finite
evidence.
