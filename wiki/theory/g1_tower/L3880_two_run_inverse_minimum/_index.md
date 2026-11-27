---
name: theory/g1_tower/L3880_two_run_inverse_minimum
desc: The source of an initial parity word 1^d0 1^e0 with d>=3 and e>=2 is the least positive source of that endpoint at the same clock.
tags: []
sources: []
id: L3880
statement: |
  Let T(x)=(3x+1)/2 for odd positive integers x and T(x)=x/2
  for even x. Suppose the actual initial parity word of a positive integer n
  is 1^d 0 1^e 0, with integers d>=3 and e>=2. Put t=d+e+2 and z=T^t(n).
  Then every positive integer u with T^t(u)=z satisfies u>=n.
  This quantifies over every competing parity word of length t;
  it makes no assertion about other clocks or later endpoints.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T14:40:00Z
updated: 2026-10-27T14:52:11Z
---

# theory/g1_tower/L3880_two_run_inverse_minimum

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3880_two_run_inverse_minimum/_proof|_proof]]: The source of an initial parity word 1^d0 1^e0 with d>=3 and e>=2 is the least positive source of that endpoint at the same clock.

***

**Standing.** Author-recorded, tier 0. The complete
[proof](_proof.md) has not been independently reviewed or formally verified.
No infinite positive integer H1 orbit is asserted or excluded by this claim.

**Scope and consequence.** This decides a proposed local source-descent
step in the [[research/spine_potential/g1_tower_kill_l527/coupled_source_descent/_index|whole-H1 descent sketch]]:
arbitrary changes to the entire prefix still cannot descend at this
endpoint while keeping its clock. The result does not imply the absence
of a smaller source reaching a later endpoint or using a different clock.
It also does not assert that the displayed finite word extends to H1.

**How to verify.** Read the complete proof and the scope of the
[[research/spine_potential/g1_tower_kill_l527/coupled_source_descent/evidence/_index|retained exact finite controls]].
From the repository root run
`uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/coupled_source_descent/evidence/main.py`.
The all-parameter conclusion rests on the written argument, not on its finite
calibrations.

## Roadmap

The same-clock inverse minimum is proved at author standing.
[[theory/g1_tower/L3881_asynchronous_source_contraction/_index|A fully
integral different-clock family]] escapes this restriction. Selecting a
smaller original source on every integer H1 orbit remains open in the
[[research/spine_potential/g1_tower_kill_l527/coupled_source_descent/_index|source-descent construction]].
