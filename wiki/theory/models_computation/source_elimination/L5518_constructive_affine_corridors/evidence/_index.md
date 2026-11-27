---
name: theory/models_computation/source_elimination/L5518_constructive_affine_corridors/evidence
desc: "Exact checks of compact steering, positive CRT realizations, finite corridors and unchanged original-rank admission."
tags: []
sources: []
created: 2026-10-28T04:50:00Z
updated: 2026-10-28T04:57:54Z
---

# theory/models_computation/source_elimination/L5518_constructive_affine_corridors/evidence

[[theory/models_computation/source_elimination/L5518_constructive_affine_corridors/_index|..]]

[[theory/models_computation/source_elimination/L5518_constructive_affine_corridors/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/theory/models_computation/source_elimination/L5518_constructive_affine_corridors/evidence/main.py
```

Exact integer and Fraction arithmetic checks every e in[-12,12] and
a in[-80,80], all152 distinct states of the retained finite profile,
26 positive native CRT pairs, and corridors with gaps2,4,6,8,10.
The original-rank consumer is checked at reserves2,3,4,5,6,9,11,14,
including full native source and donor orbits for i=2,k=95, meeting at
original clocks106/101 without earlier source rank reduction. The written
proof supplies the universal state, corridor and reserve quantifiers.

The implementation is in the
[[research/models_computation/recursive_source_guards/evidence/_index|research evidence owner]],
as `util/steering_core.py`, `util/steering_guard_steering.py`,
`util/steering_reserve_corridors.py` and the exact reconstructed witness
tables `assets/steering_guard_steering.json` and
`assets/steering_reserve_corridors.json`. Dependencies are the repository
environment; runtime is normally under a minute. Failed obligations remain
nonzero under optimized Python. These checks do not establish fixed-original
native occurrence or extinction.

The [qualification](../_qualification.md) is located one directory above this
evidence page. Its finite-profile and fixed-input counterexamples run through
the research owner's `main.py --steering-only`, which additionally checks
the full control cycles and actual original modular pullbacks.
