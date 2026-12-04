---
name: theory/models_computation/unit_return_trace/L8131_critical_green_convergence
title: "Unconditional convergence at the critical discount"
desc: "For any deterministic map T on positive odd integers satisfying Q(n)T(n)=mn+1 with m>0 and Q(n)>=2, and any s>1, the sum of (product m/Q)^s over all finite integer paths ending at y is finite and at most y^s sum_{n odd>=1}n^(-s)/(1-(my/(my+1))^s). In particular the plus-three series sum lambda^k h_k(y), with lambda=3^(log_2(3))/6, converges without assuming cycle exclusion."
id: "L8131"
statement: "For any deterministic map T on positive odd integers satisfying Q(n)T(n)=mn+1 with m>0 and Q(n)>=2, and any s>1, the sum of (product m/Q)^s over all finite integer paths ending at y is finite and at most y^s sum_{n odd>=1}n^(-s)/(1-(my/(my+1))^s). In particular the plus-three series sum lambda^k h_k(y), with lambda=3^(log_2(3))/6, converges without assuming cycle exclusion."
status: "proved"
depends_on: ["L8129"]
tier: 0
created: "2026-10-27T21:42:00Z"
updated: 2026-10-27T21:59:39Z
---

# Unconditional convergence at the critical discount

[[theory/models_computation/unit_return_trace/_index|..]]

[[theory/models_computation/unit_return_trace/L8131_critical_green_convergence/_proof|_proof]]: Argument, exact scope and controls for the stated proposition.

***

For any deterministic map T on positive odd integers satisfying Q(n)T(n)=mn+1 with m>0 and Q(n)>=2, and any s>1, the sum of (product m/Q)^s over all finite integer paths ending at y is finite and at most y^s sum_{n odd>=1}n^(-s)/(1-(my/(my+1))^s). In particular the plus-three series sum lambda^k h_k(y), with lambda=3^(log_2(3))/6, converges without assuming cycle exclusion.

[[theory/models_computation/unit_return_trace/L8129_arithmetic_density_boundary/_index|The density construction identifies the critical word weights]]. The proof counts first visits and sums the geometric repeats of a possible cycle. Production-five and threshold-ten cycles satisfy the same conclusion.

**Standing.** Author-recorded tier 0. No independent verification or Lean proof is claimed.

## How to verify

Read the accompanying argument and [[research/models_computation/unit_return_trace/arithmetic_boundary/evidence/_index|Shared evidence gives the exact finite scope and replay command]].

## Roadmap

The stated result is complete at author level. [[theory/models_computation/unit_return_trace/L8133_integer_word_exponential_moment/_index|The remaining exponential-moment assertion stays open]].
