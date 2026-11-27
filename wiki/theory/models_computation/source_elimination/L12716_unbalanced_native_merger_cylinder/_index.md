---
name: theory/models_computation/source_elimination/L12716_unbalanced_native_merger_cylinder
title: "An unbalanced native merger cylinder"
desc: "A complete 59-to-1 literal merger gives a cheaper canonical donor on one binary cylinder while retaining the full original price."
tags: []
sources: []
id: L12716
statement: >-
  For every integer k>=0 with k!=1 modulo3, the ranks
  R=28+2^59*k and Q=16+2*3^36*k are positive, even and 3-free,
  Q<R, and T^59(R-1)=T(Q-1)=23+3^37*k. The source word displayed
  in the proof has37 odd letters; the donor word is one O.
  The rank gap is12+(2^59-2*3^36)*k>0.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T16:23:09Z
updated: 2026-10-29T16:28:44Z
---

# An unbalanced native merger cylinder

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L12716_unbalanced_native_merger_cylinder/_proof|_proof]]: A complete 59-to-1 literal merger gives a cheaper canonical donor on one binary cylinder while retaining the full original price.

***

The [proof](_proof.md) is author-recorded, tier 0. No independent
verification or whole-conjecture conclusion is claimed.

This is an infinite conditional family with literal clocks and
     original price. Its guard misses the specified large-exponent source
     family; it is a first test of unbalanced deletion, not coverage.

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/priced_word_selection|The native word-selection sketch states the missing acquisition theorem]]
and explains the role of this result in the full original-priced supplier.

## How to verify

From the repository root run:

```sh
uv run --no-sync python -O wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/priced_words/main.py
```

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/priced_words/_index|The shared evidence states its exact finite coverage and retains the required witnesses]].
The proof supplies the unbounded deductions; finite examples alone do not.

## Roadmap

The stated result is complete at author standing. Universal original-priced
merger acquisition remains open in the linked sketch.
