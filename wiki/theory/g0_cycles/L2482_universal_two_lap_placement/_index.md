---
name: theory/g0_cycles/L2482_universal_two_lap_placement
desc: >-
  L2482: not every supplied positive ternary comparison can be put into
  an affine cone using two laps, even with rotation and cancelling
  occurrences; a three-lap repair is explicit.
tags: []
sources: []
id: L2482
statement: >-
  For every primitive positive rational unit cycle
  3y_i+1=2^e_i*y_(i+1) with K distinct values all greater than one,
  and every c in {-1,0,1}^K with x=sum_i c_i*y_i>0, there is a
  rotation and coefficients in {-1,0,1} on its two actual laps whose
  folded coefficients equal c and whose affine comparison has positive
  slope and nonnegative forcing at that rotation's initial value.
status: refuted
tier: 0
depends_on: [L2480]
created: 2026-10-27T09:00:21Z
updated: 2026-10-27T09:00:21Z
---

# theory/g0_cycles/L2482_universal_two_lap_placement

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2482_universal_two_lap_placement/_refutation|_refutation]]: Exhausting 24 placements at each of four rotations refutes universal two-lap placement, while a literal three-lap comparison repairs it.

***

The [refutation](_refutation.md) uses the word (1,1,1,4), values
(65,121,205,331)/47 and c=(0,-1,-1,1), giving x=5/47.
It checks all 96 two-lap placements, including cancelling occurrences.
An explicit three-lap placement repairs this supplied comparison.

**Dependency role.** [[theory/g0_cycles/L2480_selective_lap_cone/_index|L2480]]
provides the affine transport formula used to enumerate the slopes.

**Standing.** Author-recorded exact refutation, tier 0, without independent
review or formalization. Run the shared
[[research/g0_cycles/shared_integer_values/cyclic_transport/evidence/_index|evidence]]
from the repository root as documented there. The finite obstruction is
included even in its reduced run.

## Roadmap

The universal supplied-comparison claim is refuted. The source also has the
different two-lap cone comparison 9/47, so it does not refute the
[[theory/g0_cycles/L2483_two_lap_cone_supplier/_index|existential supplier
L2483]]. The quantifier change is essential.
