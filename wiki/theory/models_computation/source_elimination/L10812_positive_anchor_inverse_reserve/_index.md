---
name: theory/models_computation/source_elimination/L10812_positive_anchor_inverse_reserve
title: "All-word positive-anchor reserve at the compressed source entrance"
desc: "Every paying incoming word at the fixed compressed entrance needs at least 25 plus the original ternary valuation odd letters."
tags: []
sources: []
id: L10812
statement: >-
  For N=181549864782+188286357654*j with integer j>=0, put
  n=(2^36*2^N-452462283127)/3^23, R=n+1 and H0=4*2^N-4.
  Under the native shifted inverse rules E(H)=2H-1 and O(H)=2H/3
  when 3 divides H, every finite word from H0 ending at a positive
  even Q<R contains at least 25+v3(n) O letters. No bound on its
  E count is imposed. Consequently no finite catalogue of such
  words pays every source in this progression. The result concerns
  this fixed cut, not input-dependent growing words or later cuts.
status: proved
tier: 0
depends_on: [L5511]
created: 2026-10-28T19:00:00Z
updated: 2026-10-28T19:13:28Z
---

# All-word positive-anchor reserve at the compressed source entrance

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L10812_positive_anchor_inverse_reserve/_proof|_proof]]: Every paying incoming word at the fixed compressed entrance needs at least 25 plus the original ternary valuation odd letters.

[[theory/models_computation/source_elimination/L10812_positive_anchor_inverse_reserve/evidence/_index|evidence/]]: Every paying incoming word at the fixed compressed entrance needs at least 25 plus the original ternary valuation odd letters.

***

The [complete proof](_proof.md) records precisely the stated scope.
Standing is author-recorded, tier 0. No independent examination,
strictly weaker keystone, pillar or Collatz conclusion is claimed.

**Dependency roles.** [[theory/models_computation/source_elimination/L5511_terminal_companion_switch/_index|L5511 supplies the integral source progression and native entrance]].

## How to verify

```sh
uv run --no-sync python wiki/theory/models_computation/source_elimination/L10812_positive_anchor_inverse_reserve/evidence/main.py
```

This entry regenerates the complete required shared core evidence,
including separate arithmetic frontier and forward-word replays.
The finite checks support the written reductions, not universal
ordinary-source selection. They also remain active under Python -O.

## Roadmap

The scoped proposition has no open step in its author argument.
The [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/source_selected_words|joint forward-cut and incoming-word construction]]
still needs a native paying selector for each prescribed original.
