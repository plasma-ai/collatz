---
name: theory/models_computation/pair_trace/L6024_relaxed_adelic_tightness
desc: "An exact boundary budget gives tight all-ones backbones in a relaxed ternary model; their canonical positive physical height is unbounded."
tags: []
sources: []
id: L6024
statement: |
  Let beta=3u with u Haar-uniform in Z_3, and prescribe the independent
  all-ones binary backbone. Set x_s=(3/2)^s*(beta+1)-1 and A_s=(3/2)^s.
  A finite inverse word of length M and odd count P at x_s is guarded
  when its entire backward path stays in Z_3; its relative clock is
  (3^P/2^M)/A_s. No real positivity condition is imposed on that path.
  The conditional Haar probability that some time s>=0 and some such
  guarded word have relative clock greater than one is less than
  626/12500. Thus a positive-measure set of beta has no guarded strict
  gain at any time or word length. This is a statement on independent
  coordinates, not on fixed positive integer sources.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:50:00Z
updated: 2026-10-27T00:59:57Z
---

# theory/models_computation/pair_trace/L6024_relaxed_adelic_tightness

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L6024_relaxed_adelic_tightness/_proof|_proof]]: A repaired side-tree decomposition and an exact weighted first-hit tree bound prove relaxed ternary tightness.

[[theory/models_computation/pair_trace/L6024_relaxed_adelic_tightness/evidence/_index|evidence/]]: A fresh exact rational first-hit-tree sum and an analytic all-integer tail certify the relaxed ternary bound.

***

The [proof](_proof.md) combines a prefix-free probability flow with
an exact finite sum and an analytic tail. It uses neither independent
Collatz branches nor convergence of the minus-map tree.

Its domain is essential. The canonical positive source of `t` odd
letters is `2^t-1`, with physical height `2^t-(2/3)^t`. It leaves
every fixed height class. The
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/guarded_head_repair/relaxed_scope|fixed-height scope analysis]]
explains why the theorem does not refute positive-integer JOIN or
exclude adaptive word constructions on that smaller domain.

## Verification

Author-recorded, tier 0; no independent review or Lean proof.
The [evidence](evidence/_index.md) recomputes the finite rational
boundary sum and checks the tail inequality exactly. The infinite
argument is given in the proof.

## Roadmap

The relaxed statement is proved. An assertion for a fixed bounded
positive source requires an additional argument and is not supplied.
