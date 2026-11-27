---
name: theory/models_computation/moving_scale_hubs/L5411_first_exit_forest_energy
title: "First-exit energy retains branch mergers and killed mass"
desc: "First-exit energy retains branch mergers and killed mass."
id: L5411
statement: "For shortcut 3x+1 at integer height A>=3, let X be the exiting starts below A, tau their exit times, and h(z) the number of starts in X whose pre-exit path contains z. Then sum_a Phi_A(a)^2=2 sum_(n in X)tau(n)-|X|+2 sum_z h(2z)h((2z-1)/3), where the final sum includes exactly z with both valid internal predecessors. Under scale transport Phi_(2A)=K_A Phi_A+psi_A, the minimum-weighted energy identity F_v(2A)-F_v(A)=C_v+J_v+X_v-D_v-R_v holds with the terms defined below for every nondecreasing positive v."
status: proved
tier: 0
depends_on: []
created: 2026-10-26T17:05:24Z
updated: 2026-10-26T17:05:24Z
---

# First-exit energy retains branch mergers and killed mass

[[theory/models_computation/moving_scale_hubs/_index|..]]

[[theory/models_computation/moving_scale_hubs/L5411_first_exit_forest_energy/_proof|_proof]]: Exact argument and scope for the claim.

***

The exiting portion is a finite forest. Vertices trapped in an
internal cycle are excluded from its subtrees. The first formula counts
distinct starts, including cross products only where two subtrees merge.
The second formula makes losses at the new height explicit.


**Standing.** Author-recorded, tier 0. No independent whole-statement review or formal verification is claimed.

## How to verify

Read [_proof.md](_proof.md). The [[research/models_computation/moving_scale_hubs/evidence/_index|shared finite evidence]] recomputes the stated witnesses and tests; it does not prove an asymptotic estimate. From the repository root:

~~~sh
uv run --no-sync python wiki/research/models_computation/moving_scale_hubs/evidence/main.py
~~~

## Roadmap

The stated result has no remaining author-proof gap. The [[research/models_computation/moving_scale_hubs/_index|whole-target sketch]] identifies the upper estimates still needed for boundedness.
