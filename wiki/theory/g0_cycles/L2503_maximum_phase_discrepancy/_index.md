---
name: theory/g0_cycles/L2503_maximum_phase_discrepancy
desc: >-
  L2503: a phase of maximum shared value need not have nonnegative balanced discrepancy.
tags: []
sources: []
id: L2503
statement: >-
  For every primitive positive closed unit word with minimum
  at least three and gcd(K,E)=1, rotation to a maximum source value
  ensures S_i-ceil(Ei/K)>=0 for every i.
status: refuted
tier: 0
depends_on: []
created: 2026-10-27T15:00:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g0_cycles/L2503_maximum_phase_discrepancy

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2503_maximum_phase_discrepancy/_refutation|_refutation]]: Argument and scope for L2503.

***

Here K is the length, E the sum of the positive labels, S_i the
sum of the first i labels, and the closed unit values satisfy
2^e_i*y_(i+1)=3*y_i+1 cyclically.

The [refutation](_refutation.md) gives the argument.

Rotation at a minimum of KS_i-Ei always supplies nonnegative
balanced coordinates. Identifying that phase with the maximum real
shared value is the false additional assertion.

**Standing.** Author-recorded, tier 0; no independent review is claimed.

The [[research/g0_cycles/shared_integer_values/balanced_returns/evidence/_index|exact evidence contract]] describes the
retained witnesses and finite checks. Computation does not prove
an unstated uniform supplier.

## Roadmap

The stated refutation identifying the maximum real shared-value phase with nonnegative balanced discrepancy is closed at author standing (tier 0; no independent review or Lean formalization). Downstream balanced-return constructions in [[research/g0_cycles/shared_integer_values/balanced_returns/_index|the balanced-returns sketch]] remain open.
