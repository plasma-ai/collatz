---
name: theory/g0_cycles/L2953_local_minor_obstructions
desc: >-
  Exact counterexamples limit multi-switch residual estimates, rotation signatures and local minimum height extensions.
tags: []
sources: []
id: L2953
statement: >-
  The universal lower bound N(R)>=1 for the shared-block triangle residual R is false even for positive primitive rational unit-offset cycles with all labels above one: the literal 21-exponent word in the proof has N(R)=14811177239/23899385165. Rotation positions of the unique exponent two, the shared preceding length, and the coefficient vector do not force one 3-adic digit beyond the elementary anchored pair bound: the specified 306-state control has the two displayed witnesses. Each of the two finite windows in L2952 has arbitrarily large positive ordinary open-orbit realizations preserving the designated local minimum, so these local hypotheses imply no global minimum cap. Finally, if integer coefficients cancel the seed coefficient in multiplier-three affine paths with coefficients in Z[1/6], their nonzero linear combination lies in Z[1/6] and has N>=1.
status: proved
tier: 0
depends_on: [L2952]
created: 2026-10-27T13:24:38Z
updated: 2026-10-27T13:24:38Z
---

# theory/g0_cycles/L2953_local_minor_obstructions

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2953_local_minor_obstructions/_proof|_proof]]: Literal counterexamples and a ring obstruction identify the exact limits of the tested repairs.

***

**Standing.** Author-recorded, tier 0. The argument has no independent
verification or formalization. It does not prove or refute L526.

The [[theory/g0_cycles/L2953_local_minor_obstructions/_proof|proof]] states the definitions,
identities, hypotheses and limitations. The
[[research/g0_cycles/cyclic_lag_minors/_index|cyclic-lag-minor argument]]
explains which part of the whole-target sketch this result supplies.

## How to verify

Read the proof and run the shared
[[research/g0_cycles/cyclic_lag_minors/evidence/_index|exact evidence]], which
reconstructs the literal inputs and tests the named controls:

```sh
uv run --no-sync python wiki/research/g0_cycles/cyclic_lag_minors/evidence/main.py
```

The finite checks support the explicit witnesses and test the identities.
The stated general conclusions use the written arguments, not an extrapolation
from a finite census.

## Roadmap

A uniform rule selecting a nonzero certificate with a sufficiently small height
on every hypothetical nontrivial ordinary positive closed source remains open.

The local-height counterexamples use the context windows and coefficients of
[[theory/g0_cycles/L2952_two_sided_context_certificates/_index|L2952]]; that is
the dependency recorded above. They are open trajectories, not cycles.
