---
name: theory/models_computation/source_elimination/L5274_complete_rank_minimum_grammar
title: "A complete weighted grammar for inverse minima"
desc: "A finite rank-child recursion exactly equals the full inverse minimum at every first-return meeting, preserving all separated doubling blocks."
tags: []
sources: []
id: L5274
statement: >-
  For R=2^i*w in S, let Child(R) contain (kappa(2R-1),1) when R=2 mod3 and (kappa(2^(i-j+2)*3^j*w-2),2) for every 0<=j<i. Then M_d(R)=min(R,min_(Q,c in Child(R),c<=d) M_(d-c)(Q)) is a finite recursion and equals F_d(Psi(R)) for every d>=0. Along the unchanged original R0, A_k=P^k(R0) and D_k=sum_(j<k)c(A_j) give M_(D_k+b)(A_k)<=R0 nonincreasing in k. The universal existence of k,b giving strict inequality for each R0>2 is equivalent to Collatz and is not proved by this finite identity.
status: proved
tier: 0
lean: Collatz.L5274.claim
depends_on: [L5268, L5272, L5273]
created: 2026-10-27T03:40:00Z
updated: 2026-11-23T20:33:20Z
---

# A complete weighted grammar for inverse minima

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L5274_complete_rank_minimum_grammar/_proof|_proof]]: A finite rank-child recursion exactly equals the full inverse minimum at every first-return meeting, preserving all separated doubling blocks.

***

The [proof](_proof.md) is author-recorded, tier 0. The declaration named in
the `lean:` field, `Collatz.L5274.claim`, exists in the Lean corpus and
passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry,
no native_decide); its Lean proof uses the Lean modules of L5268 (the
attainment of the inverse minimum), L5272 (ranks and `kappa`) and L5273 (the
parent, the first-return conjugacy and the costs). No `Fidelity.lean` pins and
no independent whole-statement fidelity audit of that declaration are
retained, so the tier stays as recorded. The universal source-selection
problem remains open; no independent tier or solution of Collatz is claimed.

**Dependency roles.** [[theory/models_computation/source_elimination/L5268_complete_even_budget_minimum/_index|L5268 supplies the complete inverse minimum and recurrence]]; [[theory/models_computation/source_elimination/L5273_fiber_parent_first_return/_index|L5273 supplies the parent formula and literal return costs]].

## Roadmap

The stated finite identities or scoped obstructions are proved here.
The [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/even_budget_grammar|complete argument and remaining strict-improvement gap]]
explain what they supply toward the target.

## Evidence

From the repository root run:

    uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/inverse_minima/main.py

The [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/inverse_minima/_index|evidence scope]]
separates exact finite checks from the written arguments for all parameters.
