---
name: theory/models_computation/guarded_mod8/L1220_top_zero_suffix_guarded_chains
desc: "Changing the rational wall freezes a suffix cost while pumping the leading zero run."
tags: []
sources: []
id: L1220
statement: |
  Let z(n) be the number of zeros immediately after the leading 1 in
  the canonical binary numeral of n, and let J(n) be the run of ones
  immediately before its terminal 011, or zero if that terminal pattern
  is absent. For every L,H there is a finite positive shortcut T chain
  with L segments, all points in Omega_H, on whose endpoints J=13
  and z strictly increases. Consequently for every fixed polynomial P
  there is no finite-range totally ordered U making
  (U(n),2^z(n)+P(J(n))) lexicographically weak on all guarded steps.
  Here Omega_H={n>=H: 3 does not divide n and T^i(n) is not 7 modulo 8
  for 0<=i<=4}. [digits: most significant first]
status: proved
tier: 0
depends_on: []
created: 2026-10-24T22:18:40Z
updated: 2026-10-24T22:18:57Z
---

# theory/models_computation/guarded_mod8/L1220_top_zero_suffix_guarded_chains

[[theory/models_computation/guarded_mod8/_index|..]]

[[theory/models_computation/guarded_mod8/L1220_top_zero_suffix_guarded_chains/_proof|_proof]]: Changing the rational wall freezes a suffix cost while pumping the leading zero run. Complete argument at author standing.

***

The [proof](_proof.md) gives the complete argument.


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
