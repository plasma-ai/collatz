---
name: theory/g0_cycles/L1075_forcing_59_short_cycle_control
desc: "The 3x+59 map has six nontrivial primitive odd cycles of length six and no shorter nontrivial cycle, obstructing forcing-equivariant descent."
tags: []
sources: []
id: L1075
statement: |
  For the accelerated map x -> (3x+59)/2^nu_2(3x+59) on positive
  odd integers, the complete primitive cycles of odd period at most six,
  up to cyclic rotation, have exponent words (2),
  (1,1,1,1,1,5), (1,1,1,2,1,4), (1,1,1,3,1,3),
  (1,1,1,4,1,2), (1,1,2,2,2,2), (1,2,1,2,1,3).
  Thus no rule valid for every positive forcing 3x+d can send every
  primitive cycle other than the fixed point d to a shorter positive
  integer cycle other than that fixed point.
status: proved
tier: 0
depends_on: []
created: 2026-10-25T01:09:27Z
updated: 2026-10-25T01:09:27Z
---

# theory/g0_cycles/L1075_forcing_59_short_cycle_control

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L1075_forcing_59_short_cycle_control/_proof|_proof]]: The 3x+59 map has six nontrivial primitive odd cycles of length six and no shorter nontrivial cycle, obstructing forcing-equivariant descent. Argument and scope.

[[theory/g0_cycles/L1075_forcing_59_short_cycle_control/evidence/_index|evidence/]]: Exact evidence for L1075, with its declared finite domain and limits.

***

The [proof](_proof.md) gives the exact scope.
The [[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/_index|changing-height reconstruction argument]]
uses this result at its stated link; it does not obtain uniform cycle exclusion.

**Standing.** Author-recorded, tier 0. No independent verification is claimed.

**Evidence.** From the repository root run
`uv run --no-sync python wiki/theory/g0_cycles/L1075_forcing_59_short_cycle_control/evidence/main.py`.
The [evidence specification](evidence/_index.md) distinguishes exact finite
checks from the universal argument.

## Roadmap

There is no open proof obligation in this scoped claim.
The application to arbitrary fully integral primitive cycle words remains
at the explicit gaps in the linked reconstruction argument.
