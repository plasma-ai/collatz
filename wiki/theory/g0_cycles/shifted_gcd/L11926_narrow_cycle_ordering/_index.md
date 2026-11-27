---
name: theory/g0_cycles/shifted_gcd/L11926_narrow_cycle_ordering
title: "L11926: Narrow cycle ordering"
desc: "Narrow cycle ordering."
tags: []
sources: []
id: "L11926"
statement: "For the actual slopes a/b and 3a/(2b), every primitive positive ordinary cycle at odd offset 0<d<b-a has (z_max-d)/(z_min-d)>3/2. A hypothetical cycle with the reverse weak inequality has a rank rotation, coprime letter counts and balanced discrepancy profile with full gcd one, contradicting its offset range. In original actual-K coordinates this excludes the class with (Z_max-K)/(Z_min-K)<=3/2."
status: "proved"
tier: 0
depends_on: ["L11914", "L11923"]
created: "2026-10-29T18:15:00Z"
updated: 2026-10-29T18:20:58Z
---

# L11926: Narrow cycle ordering

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L11926_narrow_cycle_ordering/_proof|_proof]]: Narrow cycle ordering.

***

For the actual slopes a/b and 3a/(2b), every primitive positive ordinary cycle at odd offset 0<d<b-a has (z_max-d)/(z_min-d)>3/2. A hypothetical cycle with the reverse weak inequality has a rank rotation, coprime letter counts and balanced discrepancy profile with full gcd one, contradicting its offset range. In original actual-K coordinates this excludes the class with (Z_max-K)/(Z_min-K)<=3/2.

**Dependency roles.** [[theory/g0_cycles/shifted_gcd/L11914_feasible_discrepancy_profiles/_index|L11914 gives the balanced full-gcd unit]];
[[theory/g0_cycles/shifted_gcd/L11923_cycle_height_denominator_bounds/_index|L11923 bounds D above the allowed offset]].

The [complete proof](_proof.md) is author-recorded, tier 0. No independent
review or formal verification is claimed.

## Roadmap

This stated claim is closed at author standing. The
[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/same_radius_switching/escape_suppliers|escape-supplier argument]] explains its role
and the remaining arbitrary-switch gap; it does not promote this result to
ordinary-cycle exclusion.

From the repository root, run:

```sh
uv run --no-sync python wiki/research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/same_radius_switching/evidence/main.py
```

The [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/same_radius_switching/evidence/_index|evidence page]] specifies the finite checks
and their limitations.
