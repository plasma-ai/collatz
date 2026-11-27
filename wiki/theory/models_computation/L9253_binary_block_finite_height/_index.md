---
name: theory/models_computation/L9253_binary_block_finite_height
title: "Finite source exclusion for binary blocks"
desc: "No normalized positive source at most 10^100 has 13567 legal binary blocks."
tags: []
sources: []
id: "L9253"
statement: "There are no positive integers v_0,...,v_13567 and epsilon_0,...,epsilon_13566 in {0,1} such that v_0<=10^100 and 128 v_(j+1)=243 v_j-9+epsilon_j for every 0<=j<13567."
status: "proved"
tier: 0
depends_on: []
created: 2026-10-28T18:13:52Z
updated: 2026-10-28T18:13:52Z
---

# Finite source exclusion for binary blocks

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9253_binary_block_finite_height/_proof|_proof]]: No normalized positive source at most 10^100 has 13567 legal binary blocks.

[[theory/models_computation/L9253_binary_block_finite_height/evidence/_index|evidence/]]: Exact arithmetic checks and retained inputs for the stated claim.

***

There are no positive integers v_0,...,v_13567 and epsilon_0,...,epsilon_13566 in {0,1} such that v_0<=10^100 and 128 v_(j+1)=243 v_j-9+epsilon_j for every 0<=j<13567.

**Standing.** Author-recorded proof, tier 0.
No independent review or formal verification is claimed.

Read [_proof.md](_proof.md) and run:

```sh
uv run --no-sync python wiki/theory/models_computation/L9253_binary_block_finite_height/evidence/main.py
```

The [[research/cofactor_approximation/kernel_selection/_index|selection argument]]
explains the consequence for the open binary-block exclusion problem and its
remaining uniform gap.

## Roadmap

The stated finite or restricted claim is resolved at author scope. It does
not settle GE_bin, actual cofactor payment, or convergence of every positive
integer. Its proof and finite certificate remain independently unreviewed.
