---
name: theory/models_computation/moving_scale_hubs/L5404_finite_horizon_bootstrap
title: "A complete conditional first-dip bootstrap"
desc: "A complete conditional first-dip bootstrap."
id: L5404
statement: "Fix epsilon=1/16384 and a prescribed nonnegative finite integer horizon H(A) at every A=2^k, k>=3. For shortcut 3x+1, stop starts n<A at first upper exit >=A, lower value <A^epsilon, or repetition. Let J_A(a) count upper exits a by H(A) and S_A count starts unfinished by H(A). If max_a J_A(a)+S_A<=100 A^(5/8) for every such dyadic A, then max_a Phi_A(a)<=100 A^(5/8) for all these A and every positive integer orbit is bounded."
status: proved
tier: 0
depends_on: ["L5400"]
created: 2026-10-26T17:05:24Z
updated: 2026-10-26T17:05:24Z
---

# A complete conditional first-dip bootstrap

[[theory/models_computation/moving_scale_hubs/_index|..]]

[[theory/models_computation/moving_scale_hubs/L5404_finite_horizon_bootstrap/_proof|_proof]]: Exact argument and scope for the claim.

***

The finite-horizon hypothesis, denoted (FH), is unproved.
It counts each starting integer once and includes the entire unfinished
set. A choice such as \(H(A)=8\log_2 A\) specifies one open version.
The first-dip gluing, its initial range and its induction are conditional
conclusions, not additional assumptions.

The root-uniform boxed floor is supplied by [[theory/models_computation/moving_scale_hubs/L5400_boxed_predecessor_exit_floor/_index|L5400 at the standing of L149]].

**Standing.** Author-recorded, tier 0. No independent whole-statement review or formal verification is claimed.

## How to verify

Read [_proof.md](_proof.md). The [[research/models_computation/moving_scale_hubs/evidence/_index|shared finite evidence]] recomputes the stated witnesses and tests; it does not prove an asymptotic estimate. From the repository root:

~~~sh
uv run --no-sync python wiki/research/models_computation/moving_scale_hubs/evidence/main.py
~~~

## Roadmap

The stated result has no remaining author-proof gap. The [[research/models_computation/moving_scale_hubs/_index|whole-target sketch]] identifies the upper estimates still needed for boundedness.
