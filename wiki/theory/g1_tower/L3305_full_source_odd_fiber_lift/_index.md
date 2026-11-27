---
name: theory/g1_tower/L3305_full_source_odd_fiber_lift
desc: |
  Odd rational source lifts approach the infimum of the real quotient norm
  without losing the common dyadic precision.
tags: []
sources: []
id: L3305
statement: |
  Let an integral source have r basis rows, an injective rational coefficient
  graph G of size r by N, and an integral evaluation matrix I of column
  rank k. Put C(x)=||xG||_1 and M=(Z_2^r I) intersect Z^k. For every
  nonzero h in M, the minimum C_R(h)=min_{xI=h,x real} C(x) exists, and
  inf {C(s)/d : s in Z^r, d positive odd, sI=dh}=C_R(h).
  For a fixed dyadic linear bank functional, if all source rows have
  value order at least V0 at that bank,
  these odd lifts retain that common precision. Their actual image gcd is
  d*gcd(h), so their normalized cost has infimum C_R(h)/gcd(h) and their
  primitive precision is at least V0-v2(gcd(h)). The infimum need not be
  attained. This statement neither bounds C_R nor imposes a raw height cap.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T19:50:00Z
updated: 2026-10-27T20:02:51Z
---

# theory/g1_tower/L3305_full_source_odd_fiber_lift

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3305_full_source_odd_fiber_lift/_proof|_proof]]: Smith reduction and odd rational approximation in the full source kernel prove the quotient-cost identity.

***

**Standing.** Author-recorded, tier 0; not independently reviewed.
The [proof](_proof.md) includes the necessary nonattainment example,
finite-index scope, and the completely paid two-row specialization.

The source kernel can improve the cost of a chosen image section.
[[research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/_index|The full-source construction]]
uses the entire coefficient graph, including the original prefix.
[[research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/evidence/_index|Exact finite evidence]]
reconstructs actual integral lifts and their gcds. It is not a proof of a
cofinal height bound.

## Roadmap

Odd denominators remove an artificial obstruction to optimizing a real
source fiber. The arithmetic size bound remains open in
[[theory/g1_tower/L3306_full_source_metric_criterion/_index|the common-precision metric criterion]].
This does not prove L3002, L1467, or L527.
