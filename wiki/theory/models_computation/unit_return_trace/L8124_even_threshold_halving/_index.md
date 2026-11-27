---
name: theory/models_computation/unit_return_trace/L8124_even_threshold_halving
title: "The even-threshold immediate halving assertion is false"
desc: "A 26-site positive integral return gives a stable state different from half its even thresholds."
id: "L8124"
statement: "For every even integer threshold profile Q with D=prod Q_i-3^r>0 and x=L^(-1)1 a positive integer vector, stabilization of 2*1 equals Q/2."
status: "refuted"
depends_on: ["L8120"]
tier: 0
created: 2026-10-27T16:48:27Z
updated: 2026-10-27T16:48:27Z
---

# The even-threshold immediate halving assertion is false

[[theory/models_computation/unit_return_trace/_index|..]]

[[theory/models_computation/unit_return_trace/L8124_even_threshold_halving/_refutation|_refutation]]: A 26-site positive integral return gives a stable state different from half its even thresholds.

[[theory/models_computation/unit_return_trace/L8124_even_threshold_halving/evidence/_index|evidence/]]: Exact construction checks and retained inputs for the stated clauses.

***

The exact counterexample uses one threshold 74 and otherwise dyadic thresholds. No dyadic-only exclusion or counterexample is inferred.

**Standing.** Author-recorded refutation, tier 0. No independent review or formal verification is claimed.

**Dependency roles.** [[theory/models_computation/unit_return_trace/L8120_native_height_complex/_index|L8120]] supplies uniqueness of the legal stabilization used to verify the counterexample.

## How to verify

Read _refutation.md. The [executable evidence](evidence/_index.md) gives the exact finite scope and runs from an ordinary clone.

## Roadmap

The stated construction or obstruction is complete at author-recorded standing. It does not exclude nonterminal Collatz cycles. The [[research/models_computation/unit_return_trace/_index|research argument]] gives the consumer, controls and remaining gap.
