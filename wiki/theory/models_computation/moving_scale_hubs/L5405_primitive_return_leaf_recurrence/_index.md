---
name: theory/models_computation/moving_scale_hubs/L5405_primitive_return_leaf_recurrence
title: "Odd cohorts have an exact selected-leaf source"
desc: "Odd cohorts have an exact selected-leaf source."
id: L5405
statement: "For the shortcut 3x+1 map and dyadic A>=4, let R_A(b) count odd starts below A first exiting at b, and K_A transport old exit labels to their first exit at 2A, discarding labels trapped below 2A. New odd starts in [A,2A) give xi_A, so R_(2A)=K_A R_A+xi_A. Put Z_A={integer m: (3A+1)/4<=m<A, m=1 mod 3}, and eta_A(b)=#{m in Z_A:first exit from A is b}. There is a direct source d_A with 0<=d_A(a)<=2 such that xi_A=d_A+K_A eta_A. Each old component with R_A(b)>1 has 2 eta_A(b)+1<=R_A(b); singleton components have eta_A(b)<=1. The bound eta_A<=R_A/3 is false."
status: proved
tier: 0
lean: Collatz.L5405.claim
depends_on: []
created: 2026-10-26T17:05:24Z
updated: 2026-11-23T16:45:28Z
---

# Odd cohorts have an exact selected-leaf source

[[theory/models_computation/moving_scale_hubs/_index|..]]

[[theory/models_computation/moving_scale_hubs/L5405_primitive_return_leaf_recurrence/_proof|_proof]]: Exact argument and scope for the claim.

***

The labels of trapped components are killed, including components
that enter a cycle only after leaving the old interval. The source
\(d_A\) consists of new odd starts that exit \(2A\) without returning
below \(A\). The set \(Z_A\) is a prescribed progression of actual
leaves in the finite graph, not a random sample of its components.


**Standing.** Author-recorded, tier 0. The declaration named in the
`lean:` field, `Collatz.L5405.claim`, exists in the Lean corpus and passes
the axiom audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide). No `Fidelity.lean` pins and no independent whole-statement
fidelity audit of that declaration are retained, and the tier stays as
recorded.

## How to verify

Read [_proof.md](_proof.md). The [[research/models_computation/moving_scale_hubs/evidence/_index|shared finite evidence]] recomputes the stated witnesses and tests; it does not prove an asymptotic estimate. From the repository root:

~~~sh
uv run --no-sync python wiki/research/models_computation/moving_scale_hubs/evidence/main.py
~~~

## Roadmap

The stated result has no remaining author-proof gap. The [[research/models_computation/moving_scale_hubs/_index|whole-target sketch]] identifies the upper estimates still needed for boundedness.
