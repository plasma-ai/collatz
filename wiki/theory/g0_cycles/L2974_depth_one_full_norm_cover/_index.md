---
name: theory/g0_cycles/L2974_depth_one_full_norm_cover
desc: "Full phase-norm strictness can fail even for valid positive minimum-rooted depth-one profiles."
tags: []
sources: []
id: L2974
statement: >-
  For every coprime gap-free pair (A,K) with 1<A/K<2, every nonempty I contained in {1,...,A-K-1} whose word B_t=floor(At/K)-1_I(At mod K) produces a primitive positive unit source rooted at its minimum has N_(2,3)(Norm G)<1, where theta^K=2 and G=sum_t theta^(KB_t-At)/(theta^A-3).
status: refuted
tier: 0
depends_on: ["L2968"]
created: 2026-10-28T04:00:00Z
updated: 2026-11-26T21:53:56Z
---

# theory/g0_cycles/L2974_depth_one_full_norm_cover

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2974_depth_one_full_norm_cover/_refutation|_refutation]]: Full phase-norm strictness can fail even for valid positive minimum-rooted depth-one profiles.

***

**Standing.** Author-recorded, tier 0. No independent review, formal verification, claim of priority or resolution of L526 is asserted. The [refutation](_refutation.md) states the exact scope.

## How to verify

Read the mathematical argument and run:

```sh
uv run --no-sync python wiki/research/g0_cycles/cyclic_lag_minors/selected_contexts/evidence/main.py
```

The [[research/g0_cycles/cyclic_lag_minors/selected_contexts/evidence/_index|evidence owner]] states all finite domains and retains every input. Universal implications use the written argument.

## Roadmap

The stated claim disposition is complete at author standing. The [[research/g0_cycles/cyclic_lag_minors/selected_contexts/_index|uniform ordinary-source selection problem]] remains open.
