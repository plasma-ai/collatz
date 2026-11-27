---
name: theory/models_computation/source_elimination/L5277_whole_subtree_twin_failure
title: "A larger twin can contain the only smaller source"
desc: "The source 304 has no smaller inverse descendant at any budget, while its larger twin at parent 770 supplies rank 160."
tags: []
sources: []
id: L5277
statement: "In the complete canonical child grammar, P(304)=P(608)=770 with even costs 1 and 2, P(160)=608 with cost 1, and M_d(304)=304 for every d>=0 whereas M_1(608)=160. For every nonnegative integer t, R=304+46656t, A=770+118098t and Q=160+24576t satisfy P(R)=P(2R)=A, P(Q)=2R and Q<R, giving a smaller source at incoming even cost 3 against original cost 1. The all-budget equality is asserted only at R=304."
status: proved
tier: 0
depends_on: [L5273, L5274]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T09:38:36Z
---

# A larger twin can contain the only smaller source

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L5277_whole_subtree_twin_failure/_proof|_proof]]: The source 304 has no smaller inverse descendant at any budget, while its larger twin at parent 770 supplies rank 160.

***

The [proof](_proof.md) is author-recorded, tier 0. The stated
scope does not settle the universal smaller-source supplier or Collatz.

**Dependency roles.** [[theory/models_computation/source_elimination/L5273_fiber_parent_first_return/_index|L5273 supplies faithful canonical endpoints and the unique parent return]]; [[theory/models_computation/source_elimination/L5274_complete_rank_minimum_grammar/_index|L5274 supplies the complete weighted child grammar]].

## Roadmap

The stated proposition is proved here. The
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/guarded_source_words|guarded-word argument]]
explains its role and the remaining unchanged-source coverage gap.

## Evidence

From the repository root run:

    uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/guarded_words/main.py

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/guarded_words/_index|The evidence scope]] distinguishes finite
witness checks from the written proofs for all parameters.
