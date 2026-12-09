---
name: theory/g0_cycles/L2498_rational_fixed_count_descent
desc: >-
  L2498: universal fixed-count, denominator-preserving descent fails for a rational minimum-three source.
tags: []
sources: []
id: L2498
statement: >-
  Every primitive positive closed unit source with minimum at
  least three admits a primitive positive closed unit source with the
  same length K, exponent sum E and reduced denominator, still of
  minimum at least three and with a strictly smaller maximum.
status: refuted
tier: 0
depends_on: []
created: 2026-10-27T15:00:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g0_cycles/L2498_rational_fixed_count_descent

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2498_rational_fixed_count_descent/_refutation|_refutation]]: Argument and scope for L2498.

***

The [refutation](_refutation.md) gives the argument.

The counterexample has (K,E,q)=(17,27,5) and maximum 2773/5.
Its obstruction is independent of a componentwise bound or choice of
firing algorithm. It does not refute an integer-unit-only supplier,
or a construction allowed to change the counts.

**Standing.** Author-recorded, tier 0; no independent review is claimed.

The [[research/g0_cycles/shared_integer_values/balanced_returns/evidence/_index|exact evidence contract]] describes the
retained witnesses and finite checks. Computation does not prove
an unstated uniform supplier.

## Roadmap

The stated refutation of fixed-count denominator-preserving descent on rational sources is closed at author standing (tier 0; no independent review or Lean formalization). Constructing an integer-unit-only or count-changing descent in [[research/g0_cycles/shared_integer_values/balanced_returns/_index|the balanced-returns sketch]] remains open.
