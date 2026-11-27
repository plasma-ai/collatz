---
name: theory/models_computation/source_elimination/L5280_positive_ghost_minimum_bounds
title: "Positive ghost bounds for complete inverse minima"
desc: "Exact ternary congruences give uniform lower bounds on every inverse word and on both children of a first actual ancestor."
tags: []
sources: []
id: L5280
statement: "Let C>=2 be even, X>=C canonical, d>=0 and N>=1, with X=C mod3^N and C*2^d*(2/3)^N<2. Then M_d(X)>=2X/C; an incoming word containing a doubling has strict inequality when X>C. In particular R=2 mod3^(2d) implies M_d(R)=R for every canonical R and d>=1. If additionally R=2^i*w has i>=2, 3^i*w=3 mod4 and v2(P(R))=1, then M_(d+1)(P(R))=R. For every d>=1 these hypotheses have infinitely many positive integer solutions."
status: proved
tier: 0
depends_on: [L5268, L5273, L5274]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T09:12:49Z
---

# Positive ghost bounds for complete inverse minima

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L5280_positive_ghost_minimum_bounds/_proof|_proof]]: Exact ternary congruences give uniform lower bounds on every inverse word and on both children of a first actual ancestor.

***

The [proof](_proof.md) is author-recorded, tier 0. The stated
scope does not settle the universal smaller-source supplier or Collatz.

**Dependency roles.** [[theory/models_computation/source_elimination/L5268_complete_even_budget_minimum/_index|L5268 supplies complete literal inverse minima and canonical attainment]]; [[theory/models_computation/source_elimination/L5273_fiber_parent_first_return/_index|L5273 supplies faithful canonical endpoints and the unique parent return]]; [[theory/models_computation/source_elimination/L5274_complete_rank_minimum_grammar/_index|L5274 supplies the complete weighted child grammar]].

## Roadmap

The stated proposition is proved here. The
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/guarded_source_words|guarded-word argument]]
explains its role and the remaining unchanged-source coverage gap.

## Evidence

From the repository root run:

    uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/guarded_words/main.py

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/guarded_words/_index|The evidence scope]] distinguishes finite
witness checks from the written proofs for all parameters.
