---
name: theory/models_computation/guarded_mod8/L1219_contiguous_pattern_guarded_chains
desc: "All contiguous binary pattern counts of length at most 31 can increase simultaneously on arbitrary finite guarded chains."
tags: []
sources: []
id: L1219
statement: |
  For all positive integers L,H there is a finite positive shortcut T chain
  with L segments, all points in Omega_H={n>=H: 3 does not divide n
  and T^i(n) is not 7 modulo 8 for 0<=i<=4}, on whose endpoints every
  contiguous binary pattern count of length 1 through 31 strictly
  increases. Thus a nonconstant polynomial with nonnegative coefficients
  in these counts cannot be the lower coordinate of a lexicographically
  weak pair on all guarded steps with finite-range upper coordinate.
  [digits: canonical, most significant first; overlaps counted]
status: proved
tier: 0
depends_on: ["L1215"]
created: 2026-10-24T22:18:40Z
updated: 2026-10-24T22:18:57Z
---

# theory/models_computation/guarded_mod8/L1219_contiguous_pattern_guarded_chains

[[theory/models_computation/guarded_mod8/_index|..]]

[[theory/models_computation/guarded_mod8/L1219_contiguous_pattern_guarded_chains/_proof|_proof]]: All contiguous binary pattern counts of length at most 31 can increase simultaneously on arbitrary finite guarded chains. Complete argument at author standing.

***

The [proof](_proof.md) gives the complete argument.
The K=11 rational tail proves the stated range. The proof retains an exact length-16 counterexample to using the K=6 wall for every pattern.

**Dependency roles.** [[theory/models_computation/guarded_mod8/L1215_scattered_subsequence_guarded_chains/_index|L1215 supplies the rational-chain and dyadic-interval moment construction]].

## Standing and scope

Proved, tier 0, author-recorded. No independent acceptance is
asserted. This concerns the stated value class on guarded finite integer
segments; it proves neither termination nor a counterexample to Conjecture 4.13.

## How to verify

Read the argument and its explicit hypotheses. From the repository root run
`uv run --no-sync python wiki/research/models_computation/guarded_mod8_termination/evidence/main.py`.
The evidence page specifies the exact finite coverage and runtime. The
universal conclusion rests on the mathematical proof, not on sampled chains.

## Roadmap

The stated class is settled at author standing.
The [[theory/models_computation/guarded_mod8/L1218_identical_s3_block_obstruction/_index|identical-block comparison]]
does not classify different diagonal actions or killed/transient contributions.
The [[research/models_computation/guarded_mod8_termination/configuration_frontier|configuration frontier]]
states the remaining accepted-support and unbounded-upper gaps.
