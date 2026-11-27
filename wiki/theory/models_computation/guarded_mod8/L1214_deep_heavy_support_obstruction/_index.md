---
name: theory/models_computation/guarded_mod8/L1214_deep_heavy_support_obstruction
desc: "Syntactic heavy-wall relevance does not imply an obstruction on unit integers."
tags: []
sources: []
id: L1214
statement: |
  Let Y(w)=alpha M_w beta be a finite nonnegative integer weighted automaton.
  Assume every support SCC with no killing word has bounded restricted
  products; a killed SCC contains h with (M_omega)_(hh)>=2 for a nonempty
  word omega; and an accepted numeral of the form
  1 u omega^k v 0 1^(S-3) 011 passes through h, for fixed binary words u,v and integer k>=1
  and every sufficiently large S in one eventual period class of the
  Boolean letter-1 matrix. Suppose its entry and exit routes each pass
  through an SCC with no killing word. Then, for every H, no finite-range
  totally ordered U makes (U(n),Y(bin(n))) lexicographically weak on all
  shortcut T steps whose endpoints are in Omega_H, where
  Omega_H={n>=H: 3 does not divide n and T^i(n) is not 7 modulo 8,
  0<=i<=4}. [digits: most significant first]
status: refuted
tier: 0
depends_on: []
created: 2026-10-24T22:18:40Z
updated: 2026-10-24T22:18:57Z
---

# theory/models_computation/guarded_mod8/L1214_deep_heavy_support_obstruction

[[theory/models_computation/guarded_mod8/_index|..]]

[[theory/models_computation/guarded_mod8/L1214_deep_heavy_support_obstruction/_refutation|_refutation]]: Syntactic heavy-wall relevance does not imply an obstruction on unit integers. Complete argument at author standing.

***

The [refutation](_refutation.md) gives the complete argument.
The nonunit residue mask supplies the literal counterexample. A unit mask also refutes the proposed generic routing argument, without refuting every repaired theorem.

## Standing and scope

Refuted, tier 0, author-recorded. No independent acceptance is
asserted. This concerns the stated value class on guarded finite integer
segments; it proves neither termination nor a counterexample to Conjecture 4.13.

## How to verify

Read the argument and its explicit hypotheses. From the repository root run
`uv run --no-sync python wiki/research/models_computation/guarded_mod8_termination/evidence/main.py`.
The evidence page specifies the exact finite coverage and runtime. The
universal conclusion rests on the mathematical proof, not on sampled chains.

## Roadmap

The stated implication is false; its unit-compatible repair remains open.
The [[theory/models_computation/guarded_mod8/L1218_identical_s3_block_obstruction/_index|identical-block comparison]]
does not classify different diagonal actions or killed/transient contributions.
The [[research/models_computation/guarded_mod8_termination/configuration_frontier|configuration frontier]]
states the remaining accepted-support and unbounded-upper gaps.
