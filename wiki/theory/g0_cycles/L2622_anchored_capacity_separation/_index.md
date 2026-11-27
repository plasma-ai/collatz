---
name: theory/g0_cycles/L2622_anchored_capacity_separation
desc: A positive noninteger unit cycle satisfies every pair dyadic and ternary spacing inequality but fails an exact anchored residue capacity.
tags: []
sources: []
id: L2622
statement: |
  The primitive word 11112211111113111112121122221111215152412
  defines 41 distinct positive noninteger rational unit-cycle values
  with minimum greater than 7. Every nonzero pair difference has
  (2,3)-free core at least 1. Nevertheless its five-letter future
  at phase 34 has residue 139637 modulo 262144 and no integer
  representative in [ceil(min y),floor(max y)]=[165,88767].
  Thus these pair-spacing inequalities do not imply anchored
  integer residue capacities.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T04:46:39Z
updated: 2026-10-28T04:46:39Z
---

# theory/g0_cycles/L2622_anchored_capacity_separation

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2622_anchored_capacity_separation/_proof|_proof]]: Exact anchored residue counts distinguish a retained rational unit cycle from all-pair dyadic and ternary spacing.

***

**Standing.** Author-recorded proof, tier 0. No independent review or formal verification is claimed.

The [proof](_proof.md) gives the conventions, argument and scope.

The [[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/_index|ordered-capacity sketch]]
states the full route, controls and exact remaining gap. Its
[[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/evidence/_index|evidence entry point]]
reconstructs the finite instances with exact arithmetic.

## How to verify

From the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/evidence/main.py
```

Read the proof as well: the finite checks do not replace its universal deductions.

## Roadmap

The separation is proved by exact reconstruction. It blocks identifying pairwise packing with all available integrality, while leaving adaptive anchored and ordered constructions open.
