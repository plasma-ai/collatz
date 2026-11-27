---
name: theory/models_computation/L5830_reset_cylinder_cover_obstruction
desc: "Two rational 2-adic packet limits avoid every -1 reset cylinder and prevent a finite cover by that reset class."
tags: []
sources: []
id: L5830
statement: |
  For q=60 and q=12 let X_q be the 2-adic closure of
  {q*9^r-3:r>=1}. A -1 reset cylinder consists of points with a fixed finite
  literal forward S prefix f such that the propagated dyadic reference
  f(-3) admits a guarded inverse head to -1. Then x_60=-18919/6561
  belongs to X_60 and x_12=-661/243 belongs to X_12, and neither belongs
  to any -1 reset cylinder. Hence no finite collection of these cylinders
  covers every positive integer exponent r in either family. This excludes
  only the stated reset class, not arbitrary uniform inverse productions.
status: proved
tier: 0
depends_on: [L5823]
created: 2026-10-27T12:45:00Z
updated: 2026-10-27T13:12:19Z
---

# theory/models_computation/L5830_reset_cylinder_cover_obstruction

[[theory/models_computation/_index|..]]

[[theory/models_computation/L5830_reset_cylinder_cover_obstruction/_proof|_proof]]: Membership in the packet closures and complete exclusion of every prefix of two eventual negative-cycle itineraries.

[[theory/models_computation/L5830_reset_cylinder_cover_obstruction/evidence/_index|evidence/]]: Exact rational itineraries and complete reset-head exclusions before the two negative-cycle stems.

***

The [[theory/models_computation/L5823_dyadic_reset_spectrum/_index|complete dyadic head recurrence]]
checks every prefix before the two eventual negative cycles. The later
shadows stay below the forward image range of -1. The
[[theory/models_computation/L5825_cycle_shadow_capture/_index|cycle-head captures]]
and [[theory/models_computation/L5828_reserve_crossing_packets/_index|actual unit crossings]]
are different classes and are not excluded by this result.

## Standing and evidence

Author-recorded proof, tier 0. No independent review or formal verification
is claimed. Run the retained exact checks from the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/L5830_reset_cylinder_cover_obstruction/evidence/main.py
```

## Roadmap

The stated local result has no remaining author proof gap. The
[[research/basin_section_rigidity/stateful_descent/shadow_grammar/_index|recursive capture sketch]]
still lacks universal forward-meeting selection and an outer termination measure.
