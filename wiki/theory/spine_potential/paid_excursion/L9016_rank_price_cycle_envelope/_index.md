---
name: theory/spine_potential/paid_excursion/L9016_rank_price_cycle_envelope
desc: "The open 8/5 primitive-rank price implies a period-free polynomial cycle-height envelope."
tags: []
sources: []
id: L9016
statement: |
  Assume the L9005 inequality (8/5)^D(z)<=C(z+1) for every
  positive integer z with the same C>=1. For every positive native-three
  shortcut cycle with minimum M and maximum X,
  X+1<=(9/8)^45*C^39*(M+1)^40. This conditional implication uses
  finite primitive records and positive integer cycle structure, without
  L6000, L6001 or L8999. It asserts neither L9005 nor an unconditional
  cycle-height envelope.
status: proved
tier: 0
depends_on: [L9003, L9005]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T11:08:13Z
---

# theory/spine_potential/paid_excursion/L9016_rank_price_cycle_envelope

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L9016_rank_price_cycle_envelope/_proof|_proof]]: Proof of the conditional cycle envelope L9016.

***

A single actual cycle lap contains a live segment to its maximum.
Its selected source n and terminal budget G both obey the paid bound
n+1,G<=(M+1)/ell, where ell is the lap coefficient. Counting the distinct
odd cycle states among the integers coprime to six then removes ell.

**Dependency roles.** [[theory/spine_potential/paid_excursion/L9003_primitive_predecessor_rank/_index|L9003 supplies the finite record bound by primitive rank]].
[[theory/spine_potential/paid_excursion/L9005_primitive_rank_height_price/_index|L9005 is the explicit open hypothesis]], with its same constant C.
No infinite-survivor conclusion is imported.

## Verification

Author-recorded proof; no independent verification tier is asserted.
Read [the argument](_proof.md). From the repository root, run
`uv run --no-sync python -O wiki/research/spine_potential/paid_excursion/arithmetic/evidence/main.py`.
The [[research/spine_potential/paid_excursion/arithmetic/evidence/_index|exact evidence]]
states the finite coverage and retains every required witness. Computation
does not replace the general mathematical argument.

## Roadmap

The conditional implication is complete at author standing.
Whether the supplier is necessary for L529, or strictly stronger than it,
is not established. Its cycle consequences expose an obligation on a
candidate supplier; they do not supply that candidate.
The [[research/spine_potential/paid_excursion/arithmetic/_index|arithmetic supplier analysis]]
places this result in the whole-target sketch.
