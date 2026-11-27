---
name: theory/models_computation/source_elimination/L10814_ordinary_anchor_cost_and_crt
title: "Ordinary-anchor inverse cost and the exact CRT coverage complement"
desc: "An ordinary anchor forces unbounded local inverse cost at fixed coarse valuations, while late guarded payment and an explicit contrary family coexist."
tags: []
sources: []
id: L10814
statement: >-
  On the source progression N=181549864782+188286357654*j,
  n=(2^36*2^N-452462283127)/3^23 and R=n+1, suppose
  K=v3(n-27)>=4. Every native shifted inverse word from 2R
  ending at a positive canonical Q<R has at least K+2 odd
  letters and an even count e with 2^(e+K)>=3^K. For each
  K>=4 there are infinitely many actual sources with
  n=27+3^K modulo 3^(K+1); all have k=v3(n)=3 and
  t=v3(4^k*(n/3^k)+1)=0. Thus no inverse-even budget depending
  only on (k,t) suffices for that bridge subtree. Imposing also
  j=0 modulo 2^222 gives a native late payer Q=2^(A-3)<R,
  A=2N/3+2, at canonical head clocks N+262 and A+223.
  Conversely for every K>=6 the CRT family with the same ternary
  guard and j=1 modulo 2^222 misses the explicit union of the
  L10813 positive-cycle, signed-suffix and three contrary-unit
  guards and L5514's two binary guards. No exclusion of other
  incoming words or later payers is asserted.
status: proved
tier: 0
depends_on: [L5511, L5514, L10813]
created: 2026-10-28T19:00:00Z
updated: 2026-10-28T23:28:55Z
---

# Ordinary-anchor inverse cost and the exact CRT coverage complement

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L10814_ordinary_anchor_cost_and_crt/_proof|_proof]]: An ordinary anchor forces unbounded local inverse cost at fixed coarse valuations, while late guarded payment and an explicit contrary family coexist.

[[theory/models_computation/source_elimination/L10814_ordinary_anchor_cost_and_crt/evidence/_index|evidence/]]: An ordinary anchor forces unbounded local inverse cost at fixed coarse valuations, while late guarded payment and an explicit contrary family coexist.

***

The [complete proof](_proof.md) records precisely the stated scope.
Standing is author-recorded, tier 0. No independent examination,
strictly weaker keystone, pillar or Collatz conclusion is claimed.

**Dependency roles.** [[theory/models_computation/source_elimination/L5511_terminal_companion_switch/_index|L5511 supplies the integral source progression and native entrance]].
[[theory/models_computation/source_elimination/L5514_terminal_window_guards/_index|L5514 supplies only the two exact late binary guards and literal terminal identities]].
[[theory/models_computation/source_elimination/L10813_growing_guarded_native_payments/_index|L10813 specifies the early guarded suppliers whose union is tested]].

## How to verify

```sh
uv run --no-sync python wiki/theory/models_computation/source_elimination/L10814_ordinary_anchor_cost_and_crt/evidence/main.py
```

This entry regenerates the complete required shared core evidence,
including separate arithmetic frontier and forward-word replays.
The finite checks support the written reductions, not universal
ordinary-source selection. They also remain active under Python -O.

## Roadmap

The scoped proposition has no open step in its author argument.
Its contrary CRT family is paid by the
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/late_donor_payments|later 180-letter certificate]],
which is outside the specified failed guard union. The union's
coverage failure therefore remains exactly as stated.
The [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/source_selected_words|joint forward-cut and incoming-word construction]]
still needs a native paying selector for each prescribed original.
