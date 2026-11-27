---
name: theory/models_computation/source_elimination/L5268_complete_even_budget_minimum
title: "Complete inverse minimum with an even budget"
desc: "Finite positive inverse minima, canonical attainment, the full recurrence and its exact one-doubling specialization."
tags: []
sources: []
id: L5268
statement: >-
  For every positive integer z and d>=0, the set of positive odd heads reachable by legal inverse E(z)=2z and O(z)=(2z-1)/3 words with at most d E letters is finite. Its least h+1, denoted F_d(z), is infinity if the set is empty and otherwise is attained at a canonical head with 3 not dividing h+1. With q_j=2^j(z+1)/3^j-1 for 0<=j<=v3(z+1) and B(z)=min{q_j+1:q_j odd}, F_0=B and F_d(z)=min(B(z),min_j F_(d-1)(2q_j)). For q=q_v and s=v3(2q+1), F_1(z)=min(B(z),2^s(2q+1)/3^s) when s>=1 and F_1(z)=B(z) otherwise. For canonical odd q>1 the extra term strictly improves q+1 exactly when q=4 mod9.
status: proved
tier: 0
lean: Collatz.L5268.claim
depends_on: [L5150]
created: 2026-10-27T03:40:00Z
updated: 2026-11-23T20:33:20Z
---

# Complete inverse minimum with an even budget

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L5268_complete_even_budget_minimum/_proof|_proof]]: Finite positive inverse minima, canonical attainment, the full recurrence and its exact one-doubling specialization.

***

The [proof](_proof.md) is author-recorded, tier 0. The universal
source-selection problem remains open; no independent tier or solution
of Collatz is claimed.

**Standing.** The declaration named in the `lean:` field,
`Collatz.L5268.claim`, exists in the Lean corpus and passes the axiom
audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide). No `Fidelity.lean` pins and no independent
whole-statement fidelity audit of that declaration are retained, so the
tier stays as recorded (tier 0). The Lean proof is self-contained and
does not import the Lean module of L5150.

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
