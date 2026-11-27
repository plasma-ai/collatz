---
name: theory/models_computation/source_elimination/L12440_cycle_prefix_wait_exclusion
title: "Complete cycle-prefix and final-wait exclusion at two packet sources"
desc: "At two fixed ordinary packet parameters, arbitrary native cycle-block prefixes followed by one unrestricted E-run and O-run never pay the original."
tags: []
sources: []
id: L12440
statement: >-
  Let j*=1459496671757834122103436258709470307111638647474261862182822545006511862668855,
  j in {j*,j*+2^256}, N=181549864782+188286357654*j,
  R=(2^(N+36)-452462283127)/3^23+1, and H0=2^(N+2)-4.
  Use inverse E(H)=2H-1 and native O(H)=2H/3. Let B consist of
  O, EO, OE, EOO, OEO, OOE and all cyclic rotations of EEEOOOEOOOO.
  For every native prefix P of a finite concatenation of blocks from B,
  its endpoint H_P is at least R. For every r>=0 and v>=1 for which
  P E^r O^v is native, that endpoint is also at least R.
status: proved
tier: 0
depends_on: [L12433]
created: 2026-10-29T20:21:45Z
updated: 2026-10-29T20:24:54Z
---

# Complete cycle-prefix and final-wait exclusion at two packet sources

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L12440_cycle_prefix_wait_exclusion/_proof|_proof]]: At two fixed ordinary packet parameters, arbitrary native cycle-block prefixes followed by one unrestricted E-run and O-run never pay the original.

[[theory/models_computation/source_elimination/L12440_cycle_prefix_wait_exclusion/evidence/_index|evidence/]]: Exact arithmetic and reproducible witnesses for the stated mathematical scope.

***

## Statement and scope

Let j*=1459496671757834122103436258709470307111638647474261862182822545006511862668855,
j in {j*,j*+2^256}, N=181549864782+188286357654*j,
R=(2^(N+36)-452462283127)/3^23+1, and H0=2^(N+2)-4.
Use inverse E(H)=2H-1 and native O(H)=2H/3. Let B consist of
O, EO, OE, EOO, OEO, OOE and all cyclic rotations of EEEOOOEOOOO.
For every native prefix P of a finite concatenation of blocks from B,
its endpoint H_P is at least R. For every r>=0 and v>=1 for which
P E^r O^v is native, that endpoint is also at least R.

Both repetition counts and the final waiting time are unrestricted.
This is an exact exclusion for the specified inverse language at the
clock-34 cut, not an exclusion of all donor words or all source cuts.
Two unrestricted waiting times are not covered.

## Roadmap

The [complete argument](_proof.md) is author-recorded, tier 0. No independent
verification is claimed. There is no open obligation inside this statement.
The role of this result in the still-open common-future supplier is stated in
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/numerical_completion|the numerical-completion sketch]].

## How to verify

Read the proof and run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/models_computation/source_elimination/L12440_cycle_prefix_wait_exclusion/evidence/main.py
```

The [[theory/models_computation/source_elimination/L12440_cycle_prefix_wait_exclusion/evidence/_index|evidence scope]] distinguishes the mathematical
reduction from its exact finite checks.
