---
name: theory/models_computation/source_elimination/L5279_unbounded_inverse_tree_minima
title: "Complete inverse trees have unbounded nonpaying minima"
desc: "Disjoint subtrees in the terminating component have unbounded attained minima that cannot be improved by any inverse allowance."
tags: []
sources: []
id: L5279
statement: "In the complete canonical child graph there is an unbounded sequence of distinct ranks m_j whose forward parent orbits reach 4 and then 2, such that M_d(m_j)=m_j for every d>=0. Consequently inverse-only smaller-source coverage fails outside every finite base, even in the terminating component. This does not exclude payment at a later actual ancestor of the same original."
status: proved
tier: 0
depends_on: [L5273, L5274]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T09:12:49Z
---

# Complete inverse trees have unbounded nonpaying minima

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L5279_unbounded_inverse_tree_minima/_proof|_proof]]: Disjoint subtrees in the terminating component have unbounded attained minima that cannot be improved by any inverse allowance.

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
