---
name: theory/models_computation/unit_return_trace/L8141_first_visit_cycle_boundary/_proof
title: "Finite first-visit mass and its cycle-entry boundary \u2014 proof"
desc: "Argument, exact scope, and limitations for the stated claim."
created: "2026-10-28T00:06:08Z"
updated: 2026-10-28T00:12:00Z
---

# Finite first-visit mass and its cycle-entry boundary — proof

***

Every first-visit source contributes at most (y/n)^s by the positive
affine intercept, and each source contributes once. Summation proves finiteness.
When y is acyclic, extending first visits to each predecessor by its edge to y
gives exactly all nonzero-length first visits to y. A visit to y before that
predecessor would imply a cycle through y and is impossible.

On a cycle, partition sources by their first cycle-entry phase. Sources entering
at a phase other than y reach its cycle predecessor before their first y-visit.
For sources entering at y, the first predecessor visit followed by its final
edge wraps once around the cycle. Its extra mass is exactly gamma^s J_N(y),
including the source y. This proves the identity by a disjoint partition of
finite sums. The same reasoning applies to arbitrary positive edge weights on
a functional graph; that fact does not imply a production-three separator.

For the exponent s=log_2(3), write g(y)=F_N(y)/(y+1/3)^s. At a cycle phase,

    y^s*(g(y)-sum_(p>=N,T(p)=y)g(p))
      =1-gamma^s J_N(y)-[1-(3y/(3y+1))^s]F_N(y).

There is no established uniform positive sign. If the full affine product is
compensated, each source contributes n^(-s) instead. The resulting basin mass
is nondecreasing on every edge, with equality exactly on cyclic edges: source
sets coincide on a cycle, and otherwise the source y itself gives strict gain
at least y^(-s). This retains all control cycles rather than excluding them.
