---
name: theory/models_computation/pair_trace/L6032_first_illegal_edge_repair
desc: "A whole actual (110)^j0001^r00 cylinder has a gain-four smaller unit donor, after changing the failed incoming suffix."
tags: []
sources: []
id: L6032
statement: |
  For the shortcut 3x+1 map, let j>=1 and r>=0 be integers. Every positive
  integer n whose literal parity word begins W=(110)^j 000 1^r 00 has
  m=(n-15)/4 a positive integer smaller than n. It literally follows
  V=(110)^(j-1) 1000 1^r 01 to the same endpoint. The relative clock is
  four, both words have 2j+r odd letters, and m is prime to 3 exactly
  when n is prime to 3. At r=1 all prefixes of W have clock at least one
  exactly for j>=26. For any such literal r=1 realizer n=a8^j-5 with
  j>=30, the formal head 1^(2j)01 and every head obtained by prepending
  an arbitrary finite word have no gaining integral suffix, whereas V does.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T09:28:00Z
updated: 2026-12-04T02:12:50Z
---

# theory/models_computation/pair_trace/L6032_first_illegal_edge_repair

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L6032_first_illegal_edge_repair/_proof|_proof]]: A whole actual (110)^j0001^r00 cylinder has a gain-four smaller unit donor, after changing the failed incoming suffix.

[[theory/models_computation/pair_trace/L6032_first_illegal_edge_repair/evidence/_index|evidence/]]: Exact checks and scope for L6032.

***

The [proof](_proof.md) establishes the stated scope. All arguments and
computational reductions are author-recorded, tier 0; no independent review
or Lean proof is asserted.

**Research role.** [[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/guarded_head_repair/center_bridge_supply/_index|The source-conditioned construction]]
uses this result as a local construction or scoped obstruction. It supplies
no all-source coverage theorem.

## Roadmap

The family is proved at author standing. Its global counts are equal and it does not cover every original source. A source-dependent rule choosing unequal-count early heads remains open.

## Verification

The [evidence](evidence/_index.md) names the shared executable and its
coverage. Universal statements use the written proof, not extrapolation
from the finite checks.
