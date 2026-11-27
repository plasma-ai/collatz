---
name: theory/models_computation/source_elimination/L12443_negative_carry_completion
title: "Deterministic completion under negative-carry confinement"
desc: "Closed walks with positive exponent difference and negative carry contract; an exact finite-region certificate gives a long-clock ordinary completion."
tags: []
sources: []
id: L12443
statement: >-
  For the native relation Y=3^d X+c under the shortcut 3x+1 map,
  every nonempty closed walk that stays at d>=1,c<0 has homogeneous
  multiplier 3^a/2^l<1. Any positive ordinary pair whose relation path
  remains in a finite subset of those states is eventually bounded.
  More specifically, let A>=6 be an integer with A=2 modulo 4, and
  start the two exit tracks at 3^A-10 and 3^(A+1)-1. After four common
  clocks order them as X=(9*3^A-1)/16, Y=(81*3^A-745)/16=9X-46.
  If their actual relation states stay in 1<=d<=4, -82<=c<=-1 for
  the next L=50A+250 letters, then X<=71,Y<=242 after those letters,
  and both tracks reach 1 within another 81 letters. For the packet
  original of L12433, the full clocks to 1 are at most N+40+L+81
  and A+5+L+81; no universal confinement assertion is made.
status: proved
tier: 0
depends_on: [L12433]
created: 2026-10-29T22:55:00Z
updated: 2026-10-29T23:25:54Z
---

# Deterministic completion under negative-carry confinement

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L12443_negative_carry_completion/_proof|_proof]]: Closed walks with positive exponent difference and negative carry contract; an exact finite-region certificate gives a long-clock ordinary completion.

[[theory/models_computation/source_elimination/L12443_negative_carry_completion/evidence/_index|evidence/]]: Checks the complete finite-region certificate, small terminal range, Cantor macros and actual escape and price failures.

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
uv run --no-sync python -O wiki/theory/models_computation/source_elimination/L12443_negative_carry_completion/evidence/main.py
```

The evidence page states exactly which finite interfaces or certificates
this checks. Successful execution is not an independent proof review.
