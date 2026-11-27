---
name: theory/models_computation/annular_gluing/L5734_weighted_stopping_supplier
title: "Universal stopping of a linearly weighted orbit height"
desc: "Three literal positive integers pass P16 while their specified linearly weighted heights never decrease."
tags: []
sources: []
id: L5734
statement: "For every positive odd integer m>1 there is a t>=1 with 10 log2(S^t(m))+(19-10 log2(3))t < 10 log2(m), for the literal positive-integer shortcut S."
status: refuted
tier: 0
depends_on: []
created: 2026-10-27T16:00:00Z
updated: 2026-10-27T16:03:29Z
---

# Universal stopping of a linearly weighted orbit height

[[theory/models_computation/annular_gluing/_index|..]]

[[theory/models_computation/annular_gluing/L5734_weighted_stopping_supplier/_refutation|_refutation]]: Three literal positive integers pass P16 while their specified linearly weighted heights never decrease.

[[theory/models_computation/annular_gluing/L5734_weighted_stopping_supplier/evidence/_index|evidence/]]: Exact deterministic evidence for the stated claim; author standing only.

***

The proposed weighted height never drops on three explicit integers that do satisfy P16. Weighted stopping therefore cannot be substituted for rank descent.

**Standing.** Author-recorded refutation, tier 0. No independent review, P16 proof or Collatz solution is claimed.

## How to verify

From the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/annular_gluing/L5734_weighted_stopping_supplier/evidence/main.py
```

The [evidence specification](evidence/_index.md) states the exact scope and limitations.

## Roadmap

The stated claim is closed at author standing. The remaining uniform construction is described in
[[research/models_computation/annular_gluing/finite_horizon/unit_carry/source_height/critical|the critical-source argument]].
