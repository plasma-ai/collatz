---
name: theory/g1_tower/L3306_full_source_metric_criterion
desc: |
  A complete source quotient metric gives a sufficient two-direction
  size criterion for contradiction at one positive integer bank.
tags: []
sources: []
id: L3306
statement: |
  In L3305 let I have two columns, let N be the number of graph coordinates,
  Q=GG^t, S=[I^t Q^(-1)I]^(-1), and let H be an integer basis of
  M=(Z_2^r I) intersect Z^2. Gauss-reduce K=HSH^t to a symmetric
  matrix with diagonal a,b and off-diagonal c, a<=b and 2|c|<=a.
  Then sqrt(b) is the second
  successive minimum of the real quotient 2-norm on M. Suppose that,
  for every integral source combination s in Z^r, writing (u,v)=sI,
  the form uY+v has value order at least V0 at the same fixed positive
  integer Y and satisfies |uY+v|<=max(1,Y)*||sG||_1. Then
  2^V0<=max(1,Y)*sqrt(N*b).
  Consequently cofinal V0-(1/2)log2(N*b) tending to infinity contradicts
  that fixed integer bank. The criterion does not assert this estimate
  for a Collatz source.
status: proved
tier: 0
depends_on: [L3305]
created: 2026-10-27T19:50:00Z
updated: 2026-10-27T21:22:29Z
---

# theory/g1_tower/L3306_full_source_metric_criterion

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3306_full_source_metric_criterion/_proof|_proof]]: Exact quotient least squares, binary Gauss reduction and odd integral lifts give the same-bank inequality.

***

**Standing.** Author-recorded, tier 0. The proof and statement differ
from the subject of a focused review: the explicit rounding denominator
is an odd integer for rational graphs, and the norm-domination hypothesis
quantifies over every integral source combination. No independent
verification tier is claimed for this text.
The [proof](_proof.md) charges the complete original coefficient graph
and constructs legal odd source lifts before using integrality.

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/experiments|Finite metric tests]]
and their
[[research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/evidence/_index|replayable evidence]]
retain the seed-seven root and seed-27 original prefix. Positive finite
margins give no cofinal theorem.

## Roadmap

The sufficient criterion is proved. Its cofinal size hypothesis is open,
even for the literal Thue source. Establishing it at suitable actual
H1 source cuts, with shallow runs retained, is the next link of the
[[research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/_index|replacement sketch]].
The original aligned squarefree supplier remains distinct and open.
