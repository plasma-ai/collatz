---
name: theory/models_computation/guarded_mod8/L1215_scattered_subsequence_guarded_chains
desc: "Every finite family of scattered binary subsequence counts increases along arbitrarily long guarded chains."
tags: []
sources: []
id: L1215
statement: |
  For all positive integers d,L,H there are positive integers
  n_0,...,n_L and positive lengths ell_j with T^ell_j(n_j)=n_(j+1),
  all intervening points in Omega_H={n>=H: 3 does not divide n and
  T^i(n) is not 7 modulo 8 for 0<=i<=4}, such that every scattered
  binary subsequence count N_v(bin(n_j)), 1<=|v|<=d, strictly increases
  with j. Consequently a nonconstant polynomial with nonnegative
  coefficients in these counts cannot be the lower coordinate of a
  lexicographically weak pair on all guarded steps with a finite-range
  upper coordinate. This includes nonconstant natural upper unitriangular
  value automata. [map: shortcut T; digits: most significant first]
status: proved
tier: 0
lean: Collatz.L1215.claim
depends_on: []
created: 2026-10-24T22:18:40Z
updated: 2026-11-06T20:43:05Z
---

# theory/models_computation/guarded_mod8/L1215_scattered_subsequence_guarded_chains

[[theory/models_computation/guarded_mod8/_index|..]]

[[theory/models_computation/guarded_mod8/L1215_scattered_subsequence_guarded_chains/_proof|_proof]]: Every finite family of scattered binary subsequence counts increases along arbitrarily long guarded chains. Complete argument at author standing.

***

The [proof](_proof.md) gives the complete argument.


## Standing and scope

Proved, tier 0, author-recorded. No independent acceptance is
asserted. The declaration named in the `lean:` field,
`Collatz.L1215.claim`, exists in the Lean corpus and passes the axiom
audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide); it follows this argument with the balanced wall
11011011010 (D = 139) in place of (110)^6 10 and an exact count of
free parameters in place of the second-moment estimate. No
`Fidelity.lean` pins and no independent whole-statement fidelity audit
of that declaration are retained, so the tier stays 0. This concerns
the stated value class on guarded finite integer segments; it proves
neither termination nor a counterexample to Conjecture 4.13.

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
