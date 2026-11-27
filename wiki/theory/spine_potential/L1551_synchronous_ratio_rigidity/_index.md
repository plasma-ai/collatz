---
name: theory/spine_potential/L1551_synchronous_ratio_rigidity
desc: A finite positive synchronous ratio limit forces two divergent integer shortcut orbits to coalesce.
tags: []
sources: []
id: L1551
statement: |
  Let x_t and y_t be positive divergent integer orbits of the
  shortcut 3x+1 map. If y_t/x_t tends to a positive finite limit,
  then x_t=y_t at every sufficiently large t and the limit is one.
  More generally, if the two orbits do not synchronously coalesce and
  0<liminf y_t/x_t<=limsup y_t/x_t<infinity, then
  (limsup y_t/x_t)/(liminf y_t/x_t)>=3.
  This does not apply to a ratio observed only at selected macro times.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T16:17:00Z
updated: 2026-10-26T16:42:33Z
---

# theory/spine_potential/L1551_synchronous_ratio_rigidity

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L1551_synchronous_ratio_rigidity/_proof|_proof]]: The discrete ratio of successive homogeneous branches forces eventual parity agreement.

***

This obstructs a fixed proportional pointwise shadow of a divergent
orbit. It does not establish that divergent orbits exist or fail to exist.
No finite computation is used to infer the infinite assertion.

**Standing.** Author-recorded, tier 0. The exact statement has a complete
author argument in [_proof.md](_proof.md); no independent review or Lean
verification is asserted. Its qualifications apply to every use.

**How to verify.** Read the stated proof and run the finite checks described
in the [[research/spine_potential/adjacent_pair_trace/arithmetic_correction/profile_descent/_index|profile-descent research page]]. From the repository root:

```sh
uv run --no-sync python -O wiki/research/spine_potential/adjacent_pair_trace/arithmetic_correction/profile_descent/evidence/main.py
```

The finite program is evidence for the specified finite classifications and
witnesses. General parameter assertions rest on the written arguments.

## Roadmap

The stated result is established at author standing. The research page names
the actual-source selection and original-prefix obligations it leaves open.
