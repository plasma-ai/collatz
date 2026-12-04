---
name: theory/models_computation/unit_return_trace/L8132_critical_incoming_correction
title: "Positive critical incoming correction"
desc: "For G_c(y)=sum_{k>=0}lambda^k h_k(y), lambda=3^(log_2(3))/6, put g_c(y)=G_c(y)/(y+1/3)^(log_2(3)). For every positive odd y>=1025 with 3 not dividing y, g_c(y) is strictly greater than the sum of g_c(n) over genuine predecessors n>=1025 with 3 not dividing n."
id: "L8132"
statement: "For G_c(y)=sum_{k>=0}lambda^k h_k(y), lambda=3^(log_2(3))/6, put g_c(y)=G_c(y)/(y+1/3)^(log_2(3)). For every positive odd y>=1025 with 3 not dividing y, g_c(y) is strictly greater than the sum of g_c(n) over genuine predecessors n>=1025 with 3 not dividing n."
status: "refuted"
depends_on: ["L8131"]
tier: 0
created: "2026-10-27T21:42:00Z"
updated: 2026-10-27T21:59:39Z
---

# Positive critical incoming correction

[[theory/models_computation/unit_return_trace/_index|..]]

[[theory/models_computation/unit_return_trace/L8132_critical_incoming_correction/_refutation|_refutation]]: Argument, exact scope and controls for the stated proposition.

***

For G_c(y)=sum_{k>=0}lambda^k h_k(y), lambda=3^(log_2(3))/6, put g_c(y)=G_c(y)/(y+1/3)^(log_2(3)). For every positive odd y>=1025 with 3 not dividing y, g_c(y) is strictly greater than the sum of g_c(n) over genuine predecessors n>=1025 with 3 not dividing n.

This assertion is false at y=3077. [[theory/models_computation/unit_return_trace/L8131_critical_green_convergence/_index|Critical convergence makes every sum in the refutation well defined]]. The exact word lower bound is reconstructed from starts at most 255; 255 is not a cutoff on the target graph.

**Standing.** Author-recorded tier 0. No independent verification or Lean proof is claimed.

## How to verify

Read the accompanying argument and [[research/models_computation/unit_return_trace/arithmetic_boundary/evidence/_index|Shared evidence gives the exact finite scope and replay command]].

## Roadmap

The stated result is complete at author level. [[theory/models_computation/unit_return_trace/L8133_integer_word_exponential_moment/_index|The remaining exponential-moment assertion stays open]].
