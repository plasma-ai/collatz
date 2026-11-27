---
name: theory/g0_cycles/L2609_rank_few_absorption
desc: The original two residual vectors become dependent whenever at most one integer rank excess reaches twice the scale.
tags: []
sources: []
id: L2609
statement: |
  Let a in Z^K be nonnegative and B any real matrix with K columns.
  For d>=1 put v=B*floor(a/(2d)) and w=B*floor(a/(3d)). If at most
  one coordinate a_j is at least 2d, then v and w are linearly dependent.
  For K>=2, if a_second is the second largest coordinate, dependence
  therefore occurs no later than the least dyadic d with 2d>a_second.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T23:35:00Z
updated: 2026-10-27T23:37:07Z
---

# theory/g0_cycles/L2609_rank_few_absorption

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2609_rank_few_absorption/_proof|_proof]]: The original two residual vectors become dependent whenever at most one integer rank excess reaches twice the scale.

***

The [proof](_proof.md) gives the exact argument and its scope.

**Standing.** Complete author-recorded proof, tier 0. No independent
review, formal verification or weaker-keystone ruling is claimed.

[[research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/mixed_residual_area/cyclic_intervals/evidence/_index|Exact executable evidence]] checks the retained
identities and witnesses; its finite tests do not replace the symbolic argument.

## Roadmap

This automatic loss explains why positivity cannot be propagated by
an argument that ignores support concentration. It motivates the joint
prefix and cyclic-interval construction. It neither refutes the target
nor gives an exclusion for the strengthened functional.
