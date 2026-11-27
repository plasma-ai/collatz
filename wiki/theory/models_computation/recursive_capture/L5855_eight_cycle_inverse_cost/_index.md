---
name: theory/models_computation/recursive_capture/L5855_eight_cycle_inverse_cost
desc: "A rational potential proves the sharp all-depth inverse-count inequality at the negative eight-cycle."
tags: []
sources: []
id: L5855
statement: |
  In y=-(x+1), let inverse letters be P(y)=4y+1,
  U(y)=(4y+1)/3 on y=2 mod3, V(y)=2y/3 on y=0 mod3.
  For every literal inverse word starting at y=8, let e count binary
  factors (P and U count 2, V counts 1), and f count U and V letters.
  Then 7e-11f>=0. Equality holds exactly for powers, including the empty
  word, of UPVVUVVV. This is a count/slope inequality; it does not assert
  that this cycle minimizes the actual positive endpoint, whose offset
  must also be compared.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T04:44:00Z
updated: 2026-10-28T05:02:06Z
---

# theory/models_computation/recursive_capture/L5855_eight_cycle_inverse_cost

[[theory/models_computation/recursive_capture/_index|..]]

[[theory/models_computation/recursive_capture/L5855_eight_cycle_inverse_cost/_proof|_proof]]: Exact argument and scope for L5855.

[[theory/models_computation/recursive_capture/L5855_eight_cycle_inverse_cost/evidence/_index|evidence/]]: Executable author checks for L5855.

***

The [proof](_proof.md) supplies the exact argument. Standing is
author-recorded, tier 0; no independent review or formal verification is claimed.

The finite exceptional potential proves an all-depth arithmetic inequality. An endpoint-minimum theorem would need additional offset information.

The [[research/basin_section_rigidity/stateful_descent/recursive_capture/variable_runs/_index|recursive construction]] distinguishes this
result from universal capture and outer termination. The
[[theory/models_computation/recursive_capture/L5855_eight_cycle_inverse_cost/evidence/_index|executable evidence]] states its exact finite domains.

## Roadmap

The stated result has no remaining author proof gap. The outer capture
construction remains open; this result supplies only the interface stated above.
