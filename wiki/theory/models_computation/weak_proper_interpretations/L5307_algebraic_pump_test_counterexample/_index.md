---
name: theory/models_computation/weak_proper_interpretations/L5307_algebraic_pump_test_counterexample
desc: "Positive growth on every fixed pump does not imply uniform properness over algebraic tropical weights."
tags: []
sources: []
id: L5307
statement: |
  There is a two-state max-plus automaton with finite weights in Q(sqrt(2)), possible minus-infinity entries, and finite value J on every binary word, such that J(y^k) tends to positive infinity for every nonempty binary word y, but there are words w_j of lengths tending to infinity with J(w_j) tending to zero. Thus even all fixed-pump tests do not imply uniform properness in this class.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T16:30:00Z
updated: 2026-10-26T16:48:23Z
---

# theory/models_computation/weak_proper_interpretations/L5307_algebraic_pump_test_counterexample

[[theory/models_computation/weak_proper_interpretations/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L5307_algebraic_pump_test_counterexample/_proof|_proof]]: Two diagonal tracks and a Pell family separate pump growth from uniform properness.

***

## Scope

The [proof](_proof.md) gives J(w)=|#f(w)-sqrt(2)#t(w)|, a diagonal two-state
max-plus representation, and an explicit Pell sequence of long small-value
words. The irrationality of sqrt(2) gives positive growth on every fixed pump.

## Standing

Author-recorded, tier 0. This algebraic-weight counterexample does not address
integer-weight recurrence and is not a weak Collatz interpretation.

## How to verify

Check the two diagonal tracks and take the algebraic conjugate of the
specified powers of 1+sqrt(2). All identities are exact.

## Roadmap

The counterexample is complete. The
[[research/models_computation/weak_proper_interpretations/_index|properness obligation]]
must be uniform over words, even when all fixed pumps have positive slope.
