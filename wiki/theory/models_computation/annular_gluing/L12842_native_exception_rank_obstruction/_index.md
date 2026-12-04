---
name: theory/models_computation/annular_gluing/L12842_native_exception_rank_obstruction
title: "Native exception depth and size rank obstruction"
desc: "The actual native edge 7 to 8 prevents any fixed depth-plus-log-size potential from being both bounded below and strictly decreasing."
tags: []
sources: []
id: "L12842"
statement: "On positive integers define h(y)=v2(y(y+1)) and I(y)=y(y+1). There are no real constants alpha,beta,gamma for which V(y)=alpha*h(y)+beta*log2(I(y))+gamma is bounded below on all positive y congruent to 0 or 7 modulo 8 and satisfies V(y)>V((9y+e)/8) on every positive integral native transition, where e is the unique digit in {0,1} making 9y+e divisible by 8. This excludes a fixed global state-function class, not original-dependent or nonlocal banks."
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-30T00:05:46Z
---

# Native exception depth and size rank obstruction

[[theory/models_computation/annular_gluing/_index|..]]

[[theory/models_computation/annular_gluing/L12842_native_exception_rank_obstruction/_proof|_proof]]: Exact author argument with the finite evidence and application limits kept separate.

***

On positive integers define h(y)=v2(y(y+1)) and I(y)=y(y+1). There are no real constants alpha,beta,gamma for which V(y)=alpha*h(y)+beta*log2(I(y))+gamma is bounded below on all positive y congruent to 0 or 7 modulo 8 and satisfies V(y)>V((9y+e)/8) on every positive integral native transition, where e is the unique digit in {0,1} making 9y+e divisible by 8. This excludes a fixed global state-function class, not original-dependent or nonlocal banks.

## Standing and evidence

The [proof](_proof.md) is author-recorded, tier 0. No independent review or
Lean warrant is claimed. [[research/models_computation/annular_gluing/coupled_payment/original_bank/native_inputs/evidence/_index|The exact executable evidence]]
checks the finite examples and constants; the universal conclusion rests on
the written proof. No native integer exclusion or whole original bank follows
without its additional hypotheses.

## Roadmap

The stated proposition is closed at author scope.
[[research/models_computation/annular_gluing/coupled_payment/original_bank/native_inputs/_index|The native-input construction]] retains the positive-source
exclusion and arbitrary original-bank assembly as separate open obligations.
