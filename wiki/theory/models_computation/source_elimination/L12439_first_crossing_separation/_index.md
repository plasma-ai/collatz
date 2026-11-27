---
name: theory/models_computation/source_elimination/L12439_first_crossing_separation
title: "First inverse price crossings cannot expand through the certified clock range"
desc: "An exact rational logarithm certificate excludes a leading multiplier above one at every first price crossing with both clocks at most 2^4096."
tags: []
sources: []
id: L12439
statement: >-
  For any ordinary j>=0 let N=181549864782+188286357654*j and
  R=(2^(N+36)-452462283127)/3^23+1. Take an actual source prefix of
  clock s<=2^4096 with a odd letters and shifted endpoint H_s. If a
  native inverse word of length l<=2^4096 with b odd divisions first
  crosses below R at its final letter, then
  lambda=2^(l-s)*3^(a-b)<=1. Here every earlier shifted inverse state
  is at least R. An empty crossing H_s<R has lambda<1. At the actual
  clock-34 low cut every such first crossing has lambda<1.
status: proved
tier: 0
depends_on: [L12433, L12438]
created: 2026-10-29T20:21:45Z
updated: 2026-10-29T20:24:54Z
---

# First inverse price crossings cannot expand through the certified clock range

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L12439_first_crossing_separation/_proof|_proof]]: An exact rational logarithm certificate excludes a leading multiplier above one at every first price crossing with both clocks at most 2^4096.

[[theory/models_computation/source_elimination/L12439_first_crossing_separation/evidence/_index|evidence/]]: Exact arithmetic and reproducible witnesses for the stated mathematical scope.

***

## Statement and scope

For any ordinary j>=0 let N=181549864782+188286357654*j and
R=(2^(N+36)-452462283127)/3^23+1. Take an actual source prefix of
clock s<=2^4096 with a odd letters and shifted endpoint H_s. If a
native inverse word of length l<=2^4096 with b odd divisions first
crosses below R at its final letter, then
lambda=2^(l-s)*3^(a-b)<=1. Here every earlier shifted inverse state
is at least R. An empty crossing H_s<R has lambda<1. At the actual
clock-34 low cut every such first crossing has lambda<1.

This excludes an essential expanding leading price only in the
stated two-clock range. It supplies no cheaper donor. Balanced lambda=1
candidates at arbitrary later cuts remain open, as do clocks beyond the
range. Nonzero physical coefficient and constant defects can still cancel.

## Roadmap

The [complete argument](_proof.md) is author-recorded, tier 0. No independent
verification is claimed. There is no open obligation inside this statement.
The role of this result in the still-open common-future supplier is stated in
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/numerical_completion|the numerical-completion sketch]].

## How to verify

Read the proof and run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/models_computation/source_elimination/L12439_first_crossing_separation/evidence/main.py
```

The [[theory/models_computation/source_elimination/L12439_first_crossing_separation/evidence/_index|evidence scope]] distinguishes the mathematical
reduction from its exact finite checks.
