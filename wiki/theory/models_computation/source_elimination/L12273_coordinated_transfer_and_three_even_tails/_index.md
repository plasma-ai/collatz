---
name: theory/models_computation/source_elimination/L12273_coordinated_transfer_and_three_even_tails
title: "Coordinated transfer and complete three-even tails"
desc: "A native half-endpoint identity permits coordinated cancellation, but an exact unrestricted-odd tail classification isolates its price guard."
tags: []
sources: []
id: L12273
statement: >-
  For E(H)=2H-1 and native O(H)=2H/3, if r>=2 and H>=2
  are integers with v3(4H-3)=r, then EE O^r and O E O^(r-1)
  are native positive paths to canonical ranks X and X/2, respectively.
  Separately let R>=28, R=12 modulo 16 and R=1 modulo 3,
  H=(27R+12)/16, and z=v3(4R-1). The set of canonical ranks Q<R
  obtainable from H by native words containing at most three E
  letters, with no restriction on the number of O letters, is empty
  when z<=3 and is the singleton {(4R-1)(2/3)^z} when z>=4.
  In the latter case its word is EE O^3 E O^z. The half-endpoint
  identity at this H gives 2R and R, so it does not itself pay R.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T07:10:00Z
updated: 2026-12-09T08:08:24Z
---

# Coordinated transfer and complete three-even tails

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L12273_coordinated_transfer_and_three_even_tails/_proof|_proof]]: A native half-endpoint identity permits coordinated cancellation, but an exact unrestricted-odd tail classification isolates its price guard.

***

## Conventions

Words are read in their written inverse order, with the full divisor 3
required at every O. All physical states H-1 are positive. A canonical
rank is a positive even integer not divisible by 3. For an inverse word W
of length ell and p O letters, define its bias beta by

    F_W(H)=(2^ell H-beta)/3^p.

The comparison Q<R always uses the original rank R. No intermediate
endpoint is substituted for that original.

## Statement and standing

The [complete proof](_proof.md) is author-recorded, tier 0. No independent
verification, keystone grade or solution of Collatz is claimed. The fixed prefix and three-E allowance are essential. Larger tails, earlier edits and the all-source selector remain open.

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/carry_lifting|The source-selection sketch explains the exact consumer and the remaining original-price gap]].

## How to verify

Read the proof for the quantified assertion. From the repository root run:

```sh
uv run --no-sync python -O wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/carry_lifting/main.py
```

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/carry_lifting/_index|The shared evidence describes its exact finite coverage and required inputs]].
The executable tests supplement the argument; they do not replace its
unbounded quantifiers.

## Roadmap

The stated coordinated half-endpoint transfer and three-E tail classification are closed at author standing (tier 0; no independent review or Lean formalization). Extending to larger tails, earlier edits, and an all-source selector in [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/carry_lifting|the carry-lifting sketch]] remains open.
