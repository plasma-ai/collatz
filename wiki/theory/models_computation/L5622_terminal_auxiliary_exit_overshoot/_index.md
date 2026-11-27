---
name: theory/models_computation/L5622_terminal_auxiliary_exit_overshoot
title: "L5622: coefficient-three terminal exit overshoot"
desc: "The first terminal auxiliary detour and its other outgoing labels overshoot the original cycle maximum in explicit ranges."
tags: []
sources: []
id: L5622
statement: "Embed a positive integer 3x+1 cycle of n>=3 odd labels in F_i=3 U X_(i-1)+1, F_U=1+product X_i, with U=1. Reach a terminal chart while retaining U, then mutate U and D. The new D-slot value Z exceeds both the original odd-cycle maximum M and D+1. Every retained Y-slot mutation there also exceeds M. The next U mutation exceeds M for n>=4. This is an obstruction to this nonincreasing sweep, not to arbitrary detours."
status: proved
tier: 0
depends_on: ["L5620"]
created: 2026-10-27T09:20:01Z
updated: 2026-10-27T09:25:26Z
---

# L5622: coefficient-three terminal exit overshoot

[[theory/models_computation/_index|..]]

[[theory/models_computation/L5622_terminal_auxiliary_exit_overshoot/_proof|_proof]]: Exact first terminal detour and maximum bounds.

***

Embed a positive integer 3x+1 cycle of n>=3 odd labels in F_i=3 U X_(i-1)+1, F_U=1+product X_i, with U=1. Reach a terminal chart while retaining U, then mutate U and D. The new D-slot value Z exceeds both the original odd-cycle maximum M and D+1. Every retained Y-slot mutation there also exceeds M. The next U mutation exceeds M for n>=4. This is an obstruction to this nonincreasing sweep, not to arbitrary detours.

**Standing.** Author-recorded tier 0. No independent review or Lean
verification is asserted. The proof and its qualifications are in
[[theory/models_computation/L5622_terminal_auxiliary_exit_overshoot/_proof|the argument for this statement]].

## Verification

From the repository root:

    uv run --no-sync python wiki/research/models_computation/arithmetic_frieze/evidence/main.py

The shared evidence driver states its exact finite coverage. Its symbolic
checks support the written proofs; they do not replace a general-rank
argument or certify a solution of cycle exclusion.

## Roadmap

This scoped statement has no remaining author-proof obligation.
[[research/models_computation/arithmetic_frieze/auxiliary_returns|The related construction and failed repairs]]
explain the unresolved whole-cycle return and the limits of this result.
**Dependency roles.** [[theory/models_computation/L5620_cyclic_arithmetic_lp_embedding/_index|L5620 supplies the finite cyclic variables and terminal charts]].
