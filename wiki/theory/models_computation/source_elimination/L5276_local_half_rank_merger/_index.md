---
name: theory/models_computation/source_elimination/L5276_local_half_rank_merger
title: "A local half-rank source merger"
desc: "A canonical source in the two-even parent class meets its half-rank source with one fewer even operation."
tags: []
sources: []
id: L5276
statement: "Let R=2^i*w be positive, even and prime to 3, with i>=2 and 3^i*w=1 mod4. Put H=R/2, A=(3^(i-1)*w+1)/2 and h=v2(A). Then P(R)=P(H)=A, with even costs 2 and 1, and the literal words O^i E E O^(h-1) and O^(i-1) E O^h from R-1 and H-1 meet at Psi(A). Also P(R)<R for every canonical R>2 of binary valuation one. Thus a least unresolved canonical source must have i>=2 and 3^i*w=3 mod4."
status: proved
tier: 0
depends_on: [L5273]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T09:12:49Z
---

# A local half-rank source merger

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L5276_local_half_rank_merger/_proof|_proof]]: A canonical source in the two-even parent class meets its half-rank source with one fewer even operation.

***

The [proof](_proof.md) is author-recorded, tier 0. The stated
scope does not settle the universal smaller-source supplier or Collatz.

**Dependency roles.** [[theory/models_computation/source_elimination/L5273_fiber_parent_first_return/_index|L5273 supplies faithful canonical endpoints and the unique parent return]].

## Roadmap

The stated proposition is proved here. The
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/guarded_source_words|guarded-word argument]]
explains its role and the remaining unchanged-source coverage gap.

## Evidence

From the repository root run:

    uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/guarded_words/main.py

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/guarded_words/_index|The evidence scope]] distinguishes finite
witness checks from the written proofs for all parameters.
