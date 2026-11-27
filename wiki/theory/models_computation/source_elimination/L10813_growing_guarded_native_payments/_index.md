---
name: theory/models_computation/source_elimination/L10813_growing_guarded_native_payments
title: "Growing native payment families with the original source price"
desc: "A positive-cycle pump, signed suffix and three contrary-unit word families give exact guarded payments, without universal coverage."
tags: []
sources: []
id: L10813
statement: >-
  On the source progression of L5511, write R=n+1, k=v3(n)>=1,
  m=n/3^k, y=4^k*m and t=v3(y+1). The literal bridge
  T^4(n)=T^5(2n+1) lets incoming words start at shifted rank 2R.
  The word (EO)^k O^t pays if 2^(t+1+2k)<3^(t+k).
  The suffix OOEEOOEOOOOO after (EO)^k gives the canonical payer
  Q=32*(256*y-41)/3^9 when v3(256*y-41)=9 and k is 1,2 or 3.
  For each k>=1, the three words (EO)^(k-1) EEEOE O^s,
  (EO)^k EEOE O^s and (EO)^k OE O^s have endpoint
  Q=2^s*(a*y+b)/3^(s+q), with (a,b,q) respectively
  (16,11,0),(32,17,1),(8,5,1). If v3(a*y+b)=s+q exactly,
  2^s*a*4^k<3^(s+q+k) and b*2^s<3^(s+q), they are native
  canonical payers with Q<R, source head clock 4 and donor head
  clock equal to word length plus 5. Each k admits infinitely
  many actual sources satisfying each of these three guards and
  infinitely many satisfying the positive-cycle guard. These
  families do not assert coverage of every prescribed source.
status: proved
tier: 0
depends_on: [L5511]
created: 2026-10-28T19:00:00Z
updated: 2026-10-28T19:13:28Z
---

# Growing native payment families with the original source price

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L10813_growing_guarded_native_payments/_proof|_proof]]: A positive-cycle pump, signed suffix and three contrary-unit word families give exact guarded payments, without universal coverage.

[[theory/models_computation/source_elimination/L10813_growing_guarded_native_payments/evidence/_index|evidence/]]: A positive-cycle pump, signed suffix and three contrary-unit word families give exact guarded payments, without universal coverage.

***

The [complete proof](_proof.md) records precisely the stated scope.
Standing is author-recorded, tier 0. No independent examination,
strictly weaker keystone, pillar or Collatz conclusion is claimed.

**Dependency roles.** [[theory/models_computation/source_elimination/L5511_terminal_companion_switch/_index|L5511 supplies the integral source progression and native entrance]].

## How to verify

```sh
uv run --no-sync python wiki/theory/models_computation/source_elimination/L10813_growing_guarded_native_payments/evidence/main.py
```

This entry regenerates the complete required shared core evidence,
including separate arithmetic frontier and forward-word replays.
The finite checks support the written reductions, not universal
ordinary-source selection. They also remain active under Python -O.

## Roadmap

The scoped proposition has no open step in its author argument.
The [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/source_selected_words|joint forward-cut and incoming-word construction]]
still needs a native paying selector for each prescribed original.
