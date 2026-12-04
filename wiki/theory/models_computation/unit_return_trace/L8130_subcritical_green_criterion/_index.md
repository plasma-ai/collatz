---
name: theory/models_computation/unit_return_trace/L8130_subcritical_green_criterion
title: "Subcritical Green convergence would exclude positive cycles"
desc: "Let h_k be the plus-three densities, s=log_2(3), lambda=3^s/6 and G_beta(y)=sum_{k>=0} beta^(-k)h_k(y). If G_(21/20)(y) is finite at every positive odd integer y>=1025, then every positive integer Collatz cycle is terminal."
id: "L8130"
statement: "Let h_k be the plus-three densities, s=log_2(3), lambda=3^s/6 and G_beta(y)=sum_{k>=0} beta^(-k)h_k(y). If G_(21/20)(y) is finite at every positive odd integer y>=1025, then every positive integer Collatz cycle is terminal."
status: "proved"
depends_on: ["L8129"]
tier: 0
created: "2026-10-27T21:42:00Z"
updated: 2026-10-27T21:59:39Z
---

# Subcritical Green convergence would exclude positive cycles

[[theory/models_computation/unit_return_trace/_index|..]]

[[theory/models_computation/unit_return_trace/L8130_subcritical_green_criterion/_proof|_proof]]: Argument, exact scope and controls for the stated proposition.

***

Let h_k be the plus-three densities, s=log_2(3), lambda=3^s/6 and G_beta(y)=sum_{k>=0} beta^(-k)h_k(y). If G_(21/20)(y) is finite at every positive odd integer y>=1025, then every positive integer Collatz cycle is terminal.

[[theory/models_computation/unit_return_trace/L8129_arithmetic_density_boundary/_index|The arithmetic construction supplies h_k and its inverse-branch operator]]. The finite exception paths below 1025 are retained exactly. The finiteness hypothesis is open, and its strength relative to the conclusion is unknown.

**Standing.** Author-recorded tier 0. No independent verification or Lean proof is claimed.

## How to verify

Read the accompanying argument and [[research/models_computation/unit_return_trace/arithmetic_boundary/evidence/_index|Shared evidence gives the exact finite scope and replay command]].

## Roadmap

The stated result is complete at author level. [[theory/models_computation/unit_return_trace/L8133_integer_word_exponential_moment/_index|The remaining exponential-moment assertion stays open]].
