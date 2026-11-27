---
name: theory/models_computation/source_elimination/L5272_restricted_sibling_roots
title: "Root obstructions to restricted sibling constructors"
desc: "Two exact incoming-root classifications rule out universal rank descent by greedy and canonical-sibling moves outside any finite base."
tags: []
sources: []
id: L5272
statement: >-
  On positive even ranks prime to3, put Phi(R)=4R-2 for R=1 mod3 and Phi(R)=kappa(2R-1) for R=2 mod3, where kappa(a)=2^v3(a)*a/3^v3(a). Phi is injective and its roots Q=2^i*w are exactly i=1,w=11 mod12 or i>=2,3^i*w=1 mod4. Adding Sigma(R)=kappa(4R-2) leaves indegree at most one and roots exactly Q=22 mod24. In each graph there are unbounded starting ranks from which no allowed finite forward path reaches a smaller rank, so neither graph supplies universal descent outside a finite base.
status: proved
tier: 0
lean: Collatz.L5272.claim
depends_on: [L5150]
created: 2026-10-27T03:40:00Z
updated: 2026-11-23T20:33:20Z
---

# Root obstructions to restricted sibling constructors

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L5272_restricted_sibling_roots/_proof|_proof]]: Two exact incoming-root classifications rule out universal rank descent by greedy and canonical-sibling moves outside any finite base.

***

The [proof](_proof.md) is author-recorded, tier 0. The universal
source-selection problem remains open; no independent tier or solution
of Collatz is claimed.

**Standing.** The declaration named in the `lean:` field,
`Collatz.L5272.claim`, exists in the Lean corpus and passes the axiom
audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide). No `Fidelity.lean` pins and no independent
whole-statement fidelity audit of that declaration are retained, so the
tier stays as recorded (tier 0).

**Dependency roles.** [[theory/models_computation/sparse_transport/L5150_positive_core_reduction/_index|L5150 supplies the positive integer fibers and canonical rank]].

## Roadmap

The stated finite identities or scoped obstructions are proved here.
The [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/even_budget_grammar|complete argument and remaining strict-improvement gap]]
explain what they supply toward the target.

## Evidence

From the repository root run:

    uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/inverse_minima/main.py

The [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/inverse_minima/_index|evidence scope]]
separates exact finite checks from the written arguments for all parameters.
