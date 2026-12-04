---
name: theory/models_computation/pair_trace/L6033_incoming_height_obstruction
desc: "Bounded final donors can require high intermediate states; the exact unit-gain peak at the 1567 time-seven endpoint is 125252."
tags: []
sources: []
id: L6033
statement: |
  For the shortcut 3x+1 map, at original source 1567 and time 7 the endpoint
  is 8930 and the original clock is 729/128. Among all positive unit
  incoming heads into 8930 of clock greater than 729/128, the minimum of its maximum
  state (including source and endpoint) is exactly 125252. All incoming
  lengths and odd counts are allowed. Also for every even k>=4 the unit
  sources n=5*2^k-1 and m=15*2^(k-2)-1 realize words 1^k00 and 1^(k-2)01
  to a common endpoint with relative gain 4/3, and the latter head has
  maximum 5*3^(k-1)-1. Its maximum divided by n tends to infinity. This
  second clause concerns that displayed head, not the optimum over heads.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T09:28:00Z
updated: 2026-12-04T02:12:50Z
---

# theory/models_computation/pair_trace/L6033_incoming_height_obstruction

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L6033_incoming_height_obstruction/_proof|_proof]]: Bounded final donors can require high intermediate states; the exact unit-gain peak at the 1567 time-seven endpoint is 125252.

[[theory/models_computation/pair_trace/L6033_incoming_height_obstruction/evidence/_index|evidence/]]: Exact checks and scope for L6033.

***

The [proof](_proof.md) establishes the stated scope. All arguments and
computational reductions are author-recorded, tier 0; no independent review
or Lean proof is asserted.

**Research role.** [[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/guarded_head_repair/center_bridge_supply/_index|The source-conditioned construction]]
uses this result as a local construction or scoped obstruction. It supplies
no all-source coverage theorem.

## Roadmap

The two scoped obstructions are closed at author standing. A bound forcing some successful endpoint and search cap on a finite-completion original remains unknown.

## Verification

The [evidence](evidence/_index.md) names the shared executable and its
coverage. Universal statements use the written proof, not extrapolation
from the finite checks.
