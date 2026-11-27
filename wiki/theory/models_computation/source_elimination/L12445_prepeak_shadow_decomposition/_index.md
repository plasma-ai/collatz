---
name: theory/models_computation/source_elimination/L12445_prepeak_shadow_decomposition
title: "Pre-peak inverse words and the negative-cycle shadow"
desc: "An ordinary negative-cycle shadow describes the inverse tree through its A-th odd division; the complete first-trit exclusion retains its clock range."
tags: []
sources: []
id: L12445
statement: >-
  For N=181549864782+188286357654*j, A=2N/3+2,
  R=(2^(N+36)-452462283127)/3^23+1 with ordinary j>=0, every native
  inverse word from shifted peak 3^A-9 having b<A odd divisions ends
  above R. A prefix through its A-th odd division ends at
  H'_u=2^(N+3-F)+1-u, where u is odd in the positive 3x-1 basin of
  10, its first-arrival odd count b0 is even and <=A, and
  F=3b0/2-l0 is an integer <=1; equality F=1 occurs only at u=5.
  Conversely each such u is realized by padding its path with cycle laps.
  If N+100<2^4095, no first inverse crossing below R from the peak
  uses at most A+24 odd divisions.
status: proved
tier: 0
depends_on: [L12433, L12438, L12439]
created: 2026-10-29T22:55:00Z
updated: 2026-10-29T23:25:54Z
---

# Pre-peak inverse words and the negative-cycle shadow

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L12445_prepeak_shadow_decomposition/_proof|_proof]]: An ordinary negative-cycle shadow describes the inverse tree through its A-th odd division; the complete first-trit exclusion retains its clock range.

[[theory/models_computation/source_elimination/L12445_prepeak_shadow_decomposition/evidence/_index|evidence/]]: Classifies all bounded shadow inputs, exhausts their first 24 trits, and checks the stated finite-cut mass bound.

***

## Standing and scope

The statement has an author-recorded proof, tier 0. No independent
adversarial review or formal verification is claimed. The full Collatz
conjecture and selection of a cheaper native donor for every fixed
ordinary source remain open. The proof states which clauses of each
dependency are used and which mathematical restrictions remain.

## Roadmap

The [complete argument](_proof.md) has no open obligation inside its stated
scope. Its role, tested failures and remaining ordinary selection gap are
developed in [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/source_conditioned_completion|the source-conditioned completion argument]].

## How to verify

Read the proof and run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/models_computation/source_elimination/L12445_prepeak_shadow_decomposition/evidence/main.py
```

The evidence page states exactly which finite interfaces or certificates
this checks. Successful execution is not an independent proof review.
