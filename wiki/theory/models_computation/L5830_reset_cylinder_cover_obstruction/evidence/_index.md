---
name: theory/models_computation/L5830_reset_cylinder_cover_obstruction/evidence
desc: "Exact rational itineraries and complete reset-head exclusions before the two negative-cycle stems."
tags: []
sources: []
created: 2026-10-27T12:45:00Z
updated: 2026-10-27T13:12:19Z
---

# theory/models_computation/L5830_reset_cylinder_cover_obstruction/evidence

[[theory/models_computation/L5830_reset_cylinder_cover_obstruction/_index|..]]

[[theory/models_computation/L5830_reset_cylinder_cover_obstruction/evidence/main.py|main.py]]: ...

***

The entry point checks the two rational points, their closure residues,
every stem guard and image, every earlier -1 head exclusion by the finite
denominator recurrence, and the displayed final shadows. It replays further
ou pairs to check the invariant region. Runtime is less than a second with
Fraction arithmetic. The invariant-region and density arguments prove the
infinite statement; no finite sampled list is used as a cover.
