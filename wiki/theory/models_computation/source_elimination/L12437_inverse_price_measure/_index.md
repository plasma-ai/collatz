---
name: theory/models_computation/source_elimination/L12437_inverse_price_measure
title: "A squared-price bound for inverse ternary cylinders"
desc: "The ternary measure of inputs admitting a native inverse word with homogeneous multiplier below 1/K is at most K^-2."
tags: []
sources: []
id: L12437
statement: >-
  Let E(H)=2H-1 and O(H)=2H/3, the latter admitted only when
  H is divisible by 3. On Haar-uniform H in Z_3, for every real K>=1
  the set admitting some finite native inverse word W of length l and
  b odd divisions with 2^l/3^b<1/K has measure at most K^-2.
status: proved
tier: 0
lean: Collatz.L12437.claim
depends_on: []
created: 2026-10-29T20:21:45Z
updated: 2026-11-25T01:24:40Z
---

# A squared-price bound for inverse ternary cylinders

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L12437_inverse_price_measure/_proof|_proof]]: The ternary measure of inputs admitting a native inverse word with homogeneous multiplier below 1/K is at most K^-2.

[[theory/models_computation/source_elimination/L12437_inverse_price_measure/evidence/_index|evidence/]]: Exact arithmetic and reproducible witnesses for the stated mathematical scope.

***

## Statement and scope

Let E(H)=2H-1 and O(H)=2H/3, the latter admitted only when
H is divisible by 3. On Haar-uniform H in Z_3, for every real K>=1
the set admitting some finite native inverse word W of length l and
b odd divisions with 2^l/3^b<1/K has measure at most K^-2.

This is a statement about finite-word admission cylinders, not a
pointwise assertion about positive ordinary orbits. Different words may
have overlapping admission cylinders. The bound is not asserted sharp.

## Roadmap

The [complete argument](_proof.md) is author-recorded, tier 0. No independent
verification is claimed. The declaration named in the `lean:` field,
`Collatz.L12437.claim`, exists in the Lean corpus and passes the axiom audit
(propext, Classical.choice, Quot.sound; no sorry, no native_decide); no
`Fidelity.lean` pins and no independent whole-statement fidelity audit of that
declaration are retained, so the tier stays as recorded. There is no open obligation inside this statement.
The role of this result in the still-open common-future supplier is stated in
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/numerical_completion|the numerical-completion sketch]].

## How to verify

Read the proof and run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/models_computation/source_elimination/L12437_inverse_price_measure/evidence/main.py
```

The [[theory/models_computation/source_elimination/L12437_inverse_price_measure/evidence/_index|evidence scope]] distinguishes the mathematical
reduction from its exact finite checks.
