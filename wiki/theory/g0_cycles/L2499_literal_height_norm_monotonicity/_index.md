---
name: theory/g0_cycles/L2499_literal_height_norm_monotonicity
desc: >-
  L2499: literal maximum descent need not decrease the neutral norm core.
tags: []
sources: []
id: L2499
statement: >-
  For every return satisfying L2496 with both source minima at
  least three and strictly decreased source maximum, the neutral
  core |Res(X^K-2^E,P_e)| with factors two and three removed does not
  increase when e is replaced by the returned literal word e'.
status: refuted
tier: 0
depends_on: [L2496]
created: 2026-10-27T15:00:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g0_cycles/L2499_literal_height_norm_monotonicity

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2499_literal_height_norm_monotonicity/_refutation|_refutation]]: Argument and scope for L2499.

***

Here P_e(X)=sum_(i<K) 2^S_i*X^(K-1-i), where S_i is the
sum of the first i labels, and core removes factors two and three
from the absolute resultant, with core(0)=0.

The [refutation](_refutation.md) gives the argument.

**Dependency role.** [[theory/g0_cycles/L2496_literal_global_return/_index|L2496]] specifies the return
and its integral consumer. The counterexample changes the actual
closed source at true closure primes; it is not an independent
rematching of incoming and outgoing edges.

**Standing.** Author-recorded, tier 0; no independent review is claimed.

The [[research/g0_cycles/shared_integer_values/balanced_returns/evidence/_index|exact evidence contract]] describes the
retained witnesses and finite checks. Computation does not prove
an unstated uniform supplier.

## Roadmap

The stated refutation of neutral-norm monotonicity under literal maximum descent is closed at author standing (tier 0; no independent review or Lean formalization). Resolving a forcing-sensitive strict norm supplier or height-descent supplier in [[research/g0_cycles/shared_integer_values/balanced_returns/_index|the balanced-returns sketch]] remains open.
