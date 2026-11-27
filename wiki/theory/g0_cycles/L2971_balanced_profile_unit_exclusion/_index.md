---
name: theory/g0_cycles/L2971_balanced_profile_unit_exclusion
desc: "The balanced coprime phase profile has conductor D and admits only the trivial positive ordinary unit cycle."
tags: []
sources: []
id: L2971
statement: >-
  Let A,K be positive coprime integers, D=2^A-3^K>0 and B_t=floor(At/K) for 0<=t<=K. Put e_t=B_(t+1)-B_t and S=sum_(t=0)^(K-1) 3^(K-1-t)2^B_t. Then gcd(D,S)=1. Consequently, if these ordered rows form a positive ordinary unit 3x+1 odd cycle, it has (A,K)=(2,1) and minimum 1.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T04:00:00Z
updated: 2026-11-26T21:53:56Z
---

# theory/g0_cycles/L2971_balanced_profile_unit_exclusion

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2971_balanced_profile_unit_exclusion/_proof|_proof]]: The balanced coprime phase profile has conductor D and admits only the trivial positive ordinary unit cycle.

***

**Standing.** Author-recorded, tier 0. No independent review, formal verification, claim of priority or resolution of L526 is asserted. The [proof](_proof.md) states the exact scope.

## How to verify

Read the mathematical argument and run:

```sh
uv run --no-sync python wiki/research/g0_cycles/cyclic_lag_minors/selected_contexts/evidence/main.py
```

The [[research/g0_cycles/cyclic_lag_minors/selected_contexts/evidence/_index|evidence owner]] states all finite domains and retains every input. Universal implications use the written argument.

## Roadmap

The stated claim disposition is complete at author standing. The [[research/g0_cycles/cyclic_lag_minors/selected_contexts/_index|uniform ordinary-source selection problem]] remains open.
