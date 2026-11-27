---
name: theory/g0_cycles/L2973_constant_five_pair_cover
desc: "The constant-five all-pair cover is false on primitive positive rational unit sources with gap-free totals."
tags: []
sources: []
id: L2973
statement: >-
  Every primitive positive rational unit shortcut 3x+1 cycle with gap-free totals and minimum greater than 33 has two distinct actual labels z_i,z_j with 0<N_(2,3)(z_i-z_j)<5 and N_(2,3)(z_i-z_j)!=1. Here gap-free means A=ceil(K log_2 3) and no smaller positive b log 2-l log 3 with 0<l<K, and N_(2,3)(x)=|x|_infinity |x|_2 |x|_3.
status: refuted
tier: 0
depends_on: []
created: 2026-10-28T04:00:00Z
updated: 2026-11-26T21:53:56Z
---

# theory/g0_cycles/L2973_constant_five_pair_cover

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2973_constant_five_pair_cover/_refutation|_refutation]]: The constant-five all-pair cover is false on primitive positive rational unit sources with gap-free totals.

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
