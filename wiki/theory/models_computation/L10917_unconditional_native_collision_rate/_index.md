---
name: theory/models_computation/L10917_unconditional_native_collision_rate
title: "Unconditional native collision rate"
desc: "Complete-root bounded-run de Bruijn histories defeat every additive constant in the proposed finite collision leverage."
tags: []
sources: []
id: L10917
statement: |
  There exist absolute constants C0 and B0 such that every complete-root
  positive native GE history of length B>=B0, with r digit switches and
  epsilon=9-d, contains two equal length-m factors starting at 0<=i<j,
  m>=1, j+m<=B, with
  7m-log2(243/128)j >= (2-log2(243/128))B-(21/20)r-C0.
status: refuted
tier: 0
depends_on: []
created: 2026-10-29T07:00:00Z
updated: 2026-10-29T07:23:06Z
---

# Unconditional native collision rate

[[theory/models_computation/_index|..]]

[[theory/models_computation/L10917_unconditional_native_collision_rate/_refutation|_refutation]]: Complete-root bounded-run de Bruijn histories defeat every additive constant in the proposed finite collision leverage.

***

The [refutation](_refutation.md) applies even with runs bounded by two.
It concerns a universal finite-history rate; the origins are allowed to
vary in this counterfamily, never in a claimed infinite survivor.

## Roadmap

The unconditional rate is refuted. The
[[research/models_computation/source_sensitive_nonvanishing/repetition_prices|repetition-price analysis]] leaves a
low-original-height conditional supplier open. No native sourcewise
height estimate is refuted by these changing finite roots.

## Verification

Author-recorded, tier 0; no independent examination or Lean proof.
The proof gives an unbounded family. Exact finite calibration is run
from the repository root with

```sh
uv run --no-sync python wiki/research/models_computation/source_sensitive_nonvanishing/evidence/main.py --part collision_rates
```

The calculation reconstructs three complete native roots and their entire
histories; it does not replace the unbounded-family proof.
