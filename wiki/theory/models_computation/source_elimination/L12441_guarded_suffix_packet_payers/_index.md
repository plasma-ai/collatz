---
name: theory/models_computation/source_elimination/L12441_guarded_suffix_packet_payers
title: "Guarded packet suffix payers with a nonpower entrance"
desc: "Two exact suffix guards pay their unchanged packet originals; one also has a canonical nonpower entrance with its full independent clock."
tags: []
sources: []
id: L12441
statement: >-
  Let T(x)=x/2 for even x and (3x+1)/2 for odd x. For integer j>=0 set
  N=181549864782+188286357654*j, A=2N/3+2,
  R=(2^(N+36)-452462283127)/3^23+1, and
  j*=1459496671757834122103436258709470307111638647474261862182822545006511862668855.
  If j=j*+2^256 modulo 2^1687, then Q=2^(A+1) and
  Q_np=(2^(A+3)-2)/3 are positive even 3-free ranks below R,
  Q_np is not a power of 2, and
  T^(N+1727)(R-1)=T^(A+1692)(Q-1)=T^(A+1694)(Q_np-1).
  If j=j*+2^1160 modulo 2^1842, then Q=2^(A+51) is canonical,
  Q<R, and T^(N+1882)(R-1)=T^(A+1897)(Q-1).
status: proved
tier: 0
depends_on: [L12433]
created: 2026-10-29T22:55:00Z
updated: 2026-10-29T23:25:54Z
---

# Guarded packet suffix payers with a nonpower entrance

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L12441_guarded_suffix_packet_payers/_proof|_proof]]: Two exact suffix guards pay their unchanged packet originals; one also has a canonical nonpower entrance with its full independent clock.

[[theory/models_computation/source_elimination/L12441_guarded_suffix_packet_payers/evidence/_index|evidence/]]: Replays both guarded suffixes, the full source divisor and prices, and the canonical nonpower entrance.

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
uv run --no-sync python -O wiki/theory/models_computation/source_elimination/L12441_guarded_suffix_packet_payers/evidence/main.py
```

The evidence page states exactly which finite interfaces or certificates
this checks. Successful execution is not an independent proof review.
