---
name: theory/models_computation/source_elimination/L12442_almost_sure_affine_coalescence
title: "Almost-sure affine coalescence of two Collatz tracks"
desc: "A uniform exponent-return tail and stopped-noise moment yield affine absorption for a Haar base and fixed integer relation; ordinary exceptions remain."
tags: []
sources: []
id: L12442
statement: >-
  For every fixed integer d>=0 and c, let X be Haar distributed on Z_2
  and Y=3^d X+c. For the shortcut 3x+1 map, almost surely there exists
  a finite common clock t with T^t(X)=T^t(Y) and a_X(t)=d+a_Y(t),
  where a_X,a_Y count the odd letters from the two respective starts.
  Equivalently the normalized relation chain reaches (0,0).
  In the packet family N=181549864782+188286357654*j,
  A=2N/3+2 and R=(2^(N+36)-452462283127)/3^23+1, the ordinary j>=0
  admitting a finite matched suffix from 3^A-10 and 3^(A+1)-1,
  hence a native merger with canonical Q=2^(A+1)<R at clocks
  N+36+t and A+1+t, have natural density 1.
  No assertion for every prescribed ordinary j is made.
status: proved
tier: 0
depends_on: [L12433]
created: 2026-10-29T22:55:00Z
updated: 2026-12-04T03:27:45Z
---

# Almost-sure affine coalescence of two Collatz tracks

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L12442_almost_sure_affine_coalescence/_proof|_proof]]: A uniform exponent-return tail and stopped-noise moment yield affine absorption for a Haar base and fixed integer relation; ordinary exceptions remain.

[[theory/models_computation/source_elimination/L12442_almost_sure_affine_coalescence/evidence/_index|evidence/]]: Checks native transitions, explicit carry-decrease words, holding-time identities and complete control cycles.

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

Two reports use displays (1) and (2) of the proof with a clock.
[[research/g1_tower/shifted_pairs_meeting/_index|The page on shifted pairs reports formal mergers within the clock h for every shift up to `2^(o(h))`]],
and
[[research/g1_tower/starts_above_floor_l13528/_index|the page on starts above a floor reports runs of consecutive starts that reach one root, through the return-time tail of display (1)]].
Neither is derived there.

## How to verify

Read the proof and run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/models_computation/source_elimination/L12442_almost_sure_affine_coalescence/evidence/main.py
```

The evidence page states exactly which finite interfaces or certificates
this checks. Successful execution is not an independent proof review.
