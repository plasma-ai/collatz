---
name: theory/models_computation/source_elimination/L12436_nonpower_packet_payer
title: "A nonpower packet payer with its full canonical clock"
desc: "A ternary parameter class admits a literal 1 versus 39+v merger whose physical defect cancels two nonzero parts."
tags: []
sources: []
id: L12436
statement: >-
  For j>=0 define N=181549864782+188286357654*j and
  R=(2^(N+36)-452462283127)/3^23+1. If j=63656811858 modulo 3^23,
  then Q0=(2^(N+74)-153306934545490679157952)/3^47 is a positive even
  integer with Q0<R and v2(Q0)=6. With v=v3(Q0) and Q=(2/3)^v*Q0,
  Q is canonical, Q<R, and T(R-1)=T^(39+v)(Q-1). Before normalization
  the donor's literal 39-letter word is
  OOOOOOEOOOEEEOOOOOEEOOEOEOEOEOOEOOOEOEE.
status: proved
tier: 0
depends_on: [L12433]
created: 2026-10-29T20:21:45Z
updated: 2026-10-29T20:24:54Z
---

# A nonpower packet payer with its full canonical clock

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L12436_nonpower_packet_payer/_proof|_proof]]: A ternary parameter class admits a literal 1 versus 39+v merger whose physical defect cancels two nonzero parts.

[[theory/models_computation/source_elimination/L12436_nonpower_packet_payer/evidence/_index|evidence/]]: Exact arithmetic and reproducible witnesses for the stated mathematical scope.

***

## Statement and scope

For j>=0 define N=181549864782+188286357654*j and
R=(2^(N+36)-452462283127)/3^23+1. If j=63656811858 modulo 3^23,
then Q0=(2^(N+74)-153306934545490679157952)/3^47 is a positive even
integer with Q0<R and v2(Q0)=6. With v=v3(Q0) and Q=(2/3)^v*Q0,
Q is canonical, Q<R, and T(R-1)=T^(39+v)(Q-1). Before normalization
the donor's literal 39-letter word is
OOOOOOEOOOEEEOOOOOEEOOEOEOEOEOOEOOOEOEE.

The raw rank need not be 3-free. The clock 39 is therefore not a
uniform canonical donor clock. This is a guarded family of actual ordinary
mergers, not a covering supplier for every parameter or every canonical rank.

## Roadmap

The [complete argument](_proof.md) is author-recorded, tier 0. No independent
verification is claimed. There is no open obligation inside this statement.
The role of this result in the still-open common-future supplier is stated in
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/numerical_completion|the numerical-completion sketch]].

## How to verify

Read the proof and run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/models_computation/source_elimination/L12436_nonpower_packet_payer/evidence/main.py
```

The [[theory/models_computation/source_elimination/L12436_nonpower_packet_payer/evidence/_index|evidence scope]] distinguishes the mathematical
reduction from its exact finite checks.
