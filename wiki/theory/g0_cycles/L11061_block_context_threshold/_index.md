---
name: theory/g0_cycles/L11061_block_context_threshold
desc: "Local minimum bounds and reciprocal occupancy exclude all primitive ordinary literal A/B sources below an exact half-period threshold, without an ordinary minimum upper premise."
tags: []
sources: []
id: L11061
statement: |
  Use the literal reflected anticycle alphabet of L11056, with A and B
  formed by prepending eleven and twelve fixed edges, respectively.
  Suppose an odd number J of these blocks yields a primitive positive
  ordinary unit source of physical odd period 2t. If m blocks are B,
  t=27J+m and a=43J+m. Then t>=T0, where
  T0=51433346272965975580604042578834457882126349073545341789908697193894502873023320168507206013027098965182347459.
  This uses the elementary local minimum conclusions of L11056 and
  the context occupancy inequality of L11057, not an ordinary minimum
  upper bound or an external logarithmic-form estimate. It is a finite
  exclusion, not the exclusion of every ordinary source in the alphabet.
status: proved
tier: 0
depends_on: [L11056, L11057]
created: 2026-10-29T02:45:00Z
updated: 2026-10-29T02:53:06Z
---

# theory/g0_cycles/L11061_block_context_threshold

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L11061_block_context_threshold/_proof|_proof]]: Exact occupancy estimates and an adjacent-Farey invariant certify a finite ordinary-source exclusion without a minimum upper bound.

[[theory/g0_cycles/L11061_block_context_threshold/evidence/_index|evidence/]]: Entry point for the exact rational logarithm, Farey endpoint and occupancy-constant certificate.

***

**Dependency roles.** The argument uses only the elementary physical
minimum bounds and complete $J=1,3$ base in
[[theory/g0_cycles/L11056_local_context_minimum/_index|L11056, not its conditional minimum-upper-bound corollary]].
It combines these with
[[theory/g0_cycles/L11057_weighted_context_occupancy/_index|L11057's necessary harmonic occupancy bound]].

The [_proof.md](_proof.md) gives exact rational constants and a one-sided
Farey certificate. The [evidence](evidence/_index.md) rechecks its
logarithm enclosures and exact endpoints. All standing remains author
recorded, tier 0.

**Area frame.**
[[theory/g0_cycles/_index|The cycle chapter places this finite source exclusion in the positive-cycle problem]].
For the separate least-source question,
[[theory/g0_cycles/L11059_affine_anticycle_half_targets/_index|an explicit ordinary half target already gives unbounded least-source descent on this alphabet]].
That construction does not exclude all ordinary sources without leastness,
so its quantifier differs from the finite bound here.

## How to verify

    uv run --no-sync python -O wiki/theory/g0_cycles/L11061_block_context_threshold/evidence/main.py

## Roadmap

No all-period exclusion of ordinary sources follows from the finite
threshold. The general changing-height half-target implication also needs
arbitrary-source coverage or a construction using the whole word.
