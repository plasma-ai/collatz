---
name: theory/models_computation/weak_proper_interpretations/L5308_algebraic_normalized_state_counterexample
desc: "Bounded normalized tropical rows need not form a finite control over algebraic weights."
tags: []
sources: []
id: L5308
statement: |
  Let F be the full-support max-plus matrix with rows (0,-4), (-4,1), and T the matrix with rows (0,-4), (-4,-sqrt(2)). Starting at (0,0), there is a binary input with rows (0,g_n), 0<=g_n<1+sqrt(2), whose normalized rows (-g_n,0) are all distinct. Infinitely many distinct such rows occur immediately after the full Boolean idempotent marker F. Consequently bounded coordinate spread does not imply a finite set of normalized rows over Q(sqrt(2)).
status: proved
tier: 0
depends_on: []
created: 2026-10-26T16:30:00Z
updated: 2026-10-26T16:48:23Z
---

# theory/models_computation/weak_proper_interpretations/L5308_algebraic_normalized_state_counterexample

[[theory/models_computation/weak_proper_interpretations/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L5308_algebraic_normalized_state_counterexample/_proof|_proof]]: A bounded irrational rotation produces infinitely many normalized full-support tropical states.

[[theory/models_computation/weak_proper_interpretations/L5308_algebraic_normalized_state_counterexample/evidence/_index|evidence/]]: Exact algebraic row updates, bounds, and distinctness on a finite rotation prefix.

***

## Scope

The [proof](_proof.md) gives an irrational rotation of the row difference.
Both matrices have full Boolean support, so lack of a support marker does
not explain the infinite normalized state set.

## Standing

Author-recorded, tier 0. The example itself has a bounded infinite path and
is not proper. It refutes only the extension of finite integer control by
bounded real coordinate spread.

## How to verify

Read the two row-update calculations. From the repository root run
`uv run --no-sync python wiki/theory/models_computation/weak_proper_interpretations/L5308_algebraic_normalized_state_counterexample/evidence/main.py`.
It checks a deterministic finite prefix using exact integer pairs for
Q(sqrt(2)); the irrational-rotation proof gives infinitude.

## Roadmap

No gap remains in this counterexample. A real-weight tropical theorem would
need compact-state recurrence or another mechanism that does not assume exact
finite recurrence. That theorem is open in the
[[research/models_computation/weak_proper_interpretations/_index|whole-target sketch]].
