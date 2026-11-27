---
name: theory/models_computation/source_elimination/L12713_counted_suffix_normal_form
title: "Counted suffix normal form and native retiming"
desc: "A sparse exact normal form retains odd counts, gives a finite decoder, and isolates the larger-offset demand in last-odd retiming."
tags: []
sources: []
id: L12713
statement: >-
  For the shifted forward constant grammar S_(0,0)={0} and
  S_(l+1,b)=3*S_(l,b-1) union (S_(l,b)+2^l), every nonzero constant
  has m=2^h(2^d+k), l=h+d, with h its first-E index. Either k=-1,
  or k=sum_(s=0)^(q-1)3^(q-1-s)*2^(j_s)-3^q for strictly increasing
  2<=j_s<d. The odd count is b=h+q+epsilon, with the stated optional
  index-1 letter. For fixed k,q the representation is unique and is
  decoded by successive lowest binary valuations. A new positive-k
  membership at a source O at i has an earlier final donor O at j<i,
  j=i modulo2, and prefix k0=k+(2^i-2^j)/3 before j. The native
  A=14 modulo2^34 construction in the proof gives Q=2^(A+1)<R
  at complete clocks N+72 and A+37 in the specified ordinary family.
status: proved
tier: 0
depends_on: ["L12433"]
created: 2026-10-29T16:23:09Z
updated: 2026-10-29T16:28:44Z
---

# Counted suffix normal form and native retiming

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L12713_counted_suffix_normal_form/_proof|_proof]]: A sparse exact normal form retains odd counts, gives a finite decoder, and isolates the larger-offset demand in last-odd retiming.

***

The [proof](_proof.md) is author-recorded, tier 0. No independent
verification or whole-conjecture conclusion is claimed.

The finite decoder retains the odd count and full native divisor.
     The retiming construction raises its required prefix offset while
     shortening its deadline, so it supplies no well-founded acquisition
     theorem. Nonzero numerical carry remains allowed in the complete
     priced dictionary.

**Dependency role.** [[theory/models_computation/source_elimination/L12433_exit_coalescence_payer/_index|L12433 supplies the ordinary exponential source entrance and its original-price bounds]]
for the arithmetic-family applications. The finite-word algebra is derived
directly here.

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
