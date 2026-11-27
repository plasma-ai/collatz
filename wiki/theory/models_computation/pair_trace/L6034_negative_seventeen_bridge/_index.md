---
name: theory/models_computation/pair_trace/L6034_negative_seventeen_bridge
desc: "An explicit negative-seventeen center collision gives smaller unit heads on whole noncontracting binary cylinders."
tags: []
sources: []
id: L6034
statement: |
  For the shortcut 3x+1 map put u=11110111000, X=000000001 and Y=010101100.
  For every integer k>=1 and every positive literal realizer n of W=u^k X,
  m=3(n+17)/2^(4k+4)-1 is a positive unit integer smaller than n. It
  literally follows V=1^(7k-4)Y to the same endpoint with relative clock
  2^(4k+4)/3. All prefixes of W have clock at least one exactly when k>=85.
  For k>=2 the source words differ at zero-based position four.
  The W binary cylinder has Haar mass 2^(-11k-9), which is a constant
  times (2^(4k+4)/3)^(-11/4); no aggregate or conditional tail law is claimed.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T09:30:02Z
updated: 2026-10-27T09:28:00Z
---

# theory/models_computation/pair_trace/L6034_negative_seventeen_bridge

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L6034_negative_seventeen_bridge/_proof|_proof]]: An explicit negative-seventeen center collision gives smaller unit heads on whole noncontracting binary cylinders.

[[theory/models_computation/pair_trace/L6034_negative_seventeen_bridge/evidence/_index|evidence/]]: Exact checks and scope for L6034.

***

The [proof](_proof.md) establishes the stated scope. All arguments and
computational reductions are author-recorded, tier 0; no independent review
or Lean proof is asserted.

**Research role.** [[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/guarded_head_repair/center_bridge_supply/_index|The source-conditioned construction]]
uses this result as a local construction or scoped obstruction. It supplies
no all-source coverage theorem.

## Roadmap

The family is closed at author standing. Its exact exponent refutes no universal tail law by itself and supplies no all-source selection theorem.

## Verification

The [evidence](evidence/_index.md) names the shared executable and its
coverage. Universal statements use the written proof, not extrapolation
from the finite checks.
