---
name: theory/models_computation/guarded_mod8/L1217_s3_heavy_chain_obstruction
desc: "A specified noncommuting killed-heavy automaton has no finite-range upper reset."
tags: []
sources: []
id: L1217
statement: |
  Consider layers a,h,b with phases {0,1,2}. Digit 0 acts by S=(01)
  within every layer, with weight 2 in h and weight 1 in a,b. Digit 1
  acts by R=(012) within a,b, and also has weight-1 edges a_q->h_q
  and h_q->b_q; there is no internal h edge on 1. Start at a_0 and
  accept a_0,b_1. Let Y be its natural value on canonical finite binary
  numerals. For every H and every finite-range totally ordered U,
  (U,Y) is not lexicographically weak on all shortcut T steps in
  Omega_H={n>=H: 3 does not divide n and T^i(n) is not 7 modulo 8,
  0<=i<=4}. [digits: most significant first]
status: proved
tier: 0
lean: Collatz.L1217.claim
depends_on: ["L1216"]
created: 2026-10-24T22:18:40Z
updated: 2026-11-22T20:45:43Z
---

# theory/models_computation/guarded_mod8/L1217_s3_heavy_chain_obstruction

[[theory/models_computation/guarded_mod8/_index|..]]

[[theory/models_computation/guarded_mod8/L1217_s3_heavy_chain_obstruction/_proof|_proof]]: A specified noncommuting killed-heavy automaton has no finite-range upper reset. Complete argument at author standing.

***

The [proof](_proof.md) gives the complete argument.


**Dependency roles.** [[theory/models_computation/guarded_mod8/L1216_s3_arithmetic_progression_mixing/_index|L1216 supplies mixing on the actual fixed-carry arithmetic progression]].

## Standing and scope

Proved, tier 0, author-recorded. No independent acceptance is
asserted. This concerns the stated value class on guarded finite integer
segments; it proves neither termination nor a counterexample to Conjecture 4.13.

The declaration named in the `lean:` field, `Collatz.L1217.claim`, exists in
the Lean corpus and passes the axiom audit (propext, Classical.choice,
Quot.sound; no sorry, no native_decide). No `Fidelity.lean` pins and no
independent whole-statement fidelity audit of that declaration are retained,
so the tier stays as recorded. The Lean proof uses the Lean proof of L1216 for
the mixing on the arithmetic progression.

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
