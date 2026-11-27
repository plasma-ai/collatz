---
name: theory/spine_potential/L8950_three_defect_flight_contraction/_refutation
desc: "Refuted contraction across three consecutive positive-defect flights, witnessed on the exact orbit of 703. Proof scope and boundary accounting."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/spine_potential/L8950_three_defect_flight_contraction/_refutation

***

Follow the actual positive shortcut orbit from 703. The exact comparator
checker finds precisely these positive-defect edges before the 1,2 cycle:

```text
18296->9148, 43982->21991, 75248->37624, 18812->9406.
```

From 9148 to 9406 there are 38 steps with 24 odd inputs. The fifth
power of the normalized multiplier is

```text
3^120 * 9149^4 / (2^190 * 9407^4) > 1.                 (1)
```

All quantities in (1) are positive integers, and the retained evidence
checks the strict inequality directly. It recomputes F at every point
of the full declared trajectory, not just at these four edges, so that
the assertion that the defects are consecutive is part of the check.
For endpoints below 8192 the complete forward source closure and analytic
omitted-source certificate determine F. Other endpoints are solved by
the exact bounded-odd inverse search with unlimited even waits, described
in the evidence page. No cached maximizing source is treated as an
optimality certificate. A declared node cap causes failure, never success
on a truncated tree. Integer or Q(sqrt(6)) comparisons decide all defects.

The same check retains complete trajectories of 2047 and 7527, with two
and three positive defects respectively. The all-path finite window also
contains expanding successive flights 286->593 and 593->1154, refuting
one-flight and two-flight contraction. These are finite counterexamples
to their respective universal closures. No general amplification bound
on actual defect targets is proved or refuted by them.
