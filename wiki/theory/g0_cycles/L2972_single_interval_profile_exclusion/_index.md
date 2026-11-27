---
name: theory/g0_cycles/L2972_single_interval_profile_exclusion
desc: "A gap-free coprime depth-one single-interval profile cannot be an ordinary positive unit cycle below the stated minimum-height bound."
tags: []
sources: []
id: L2972
statement: >-
  Let K>1 and A=ceil(K log_2 3), with no integers 0<l<K,b such that 0<b log 2-l log 3<A log 2-K log 3. Let 1<=a<=b<K and set B_t=floor(At/K)-1_[a,b](At mod K), B_0=0, B_K=A. Suppose all exponents B_(t+1)-B_t are positive and the resulting closed rational unit source is rooted at its positive minimum m. If m<(2^18433/3)K^(17/3), the source is not ordinary. For the same profile with K<65536 the conclusion needs no height premise.
status: proved
tier: 0
depends_on: ["L2968"]
created: 2026-10-28T04:00:00Z
updated: 2026-11-26T21:53:56Z
---

# theory/g0_cycles/L2972_single_interval_profile_exclusion

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2972_single_interval_profile_exclusion/_proof|_proof]]: A gap-free coprime depth-one single-interval profile cannot be an ordinary positive unit cycle below the stated minimum-height bound.

***

**Standing.** Author-recorded, tier 0. No independent review, formal verification, claim of priority or resolution of L526 is asserted. The [proof](_proof.md) states the exact scope.

## How to verify

Read the mathematical argument and run:

```sh
uv run --no-sync python wiki/research/g0_cycles/cyclic_lag_minors/selected_contexts/evidence/main.py
```

The [[research/g0_cycles/cyclic_lag_minors/selected_contexts/evidence/_index|evidence owner]] states all finite domains and retains every input. Universal implications use the written argument.

## Roadmap

The stated conditional conclusion is complete at author standing. The [[research/g0_cycles/cyclic_lag_minors/selected_contexts/_index|uniform ordinary-source selection problem]] remains open.
