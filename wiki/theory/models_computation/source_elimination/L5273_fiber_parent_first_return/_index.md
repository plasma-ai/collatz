---
name: theory/models_computation/source_elimination/L5273_fiber_parent_first_return
title: "The complete fiber parent and its first-return conjugacy"
desc: "All fiber siblings fill the missing roots and yield an explicit unique parent conjugate to first return to integers congruent to two modulo six."
tags: []
sources: []
id: L5273
statement: >-
  On S={positive even integers prime to3}, take B edges R->kappa(2R-1) for R=2 mod3 and sibling edges from every h_j=2^(i-j)*3^j*w-1 in the fiber R=2^i*w, 0<=j<i. Every rank Q=2^i*w has exactly one parent: P(Q)=(3^i*w+1)/2 if 3^i*w=3 mod4; P(Q)=(3^(i-1)*w+1)/2 if i>=2 and 3^i*w=1 mod4; and P(Q)=kappa((Q+2)/4) otherwise. Psi(Q)=3^i*w-1 bijects S with positive integers congruent to2 mod6 and conjugates P to the first positive-time return of T to that section. The parent edge has exactly one even step in the first case and two in the others. Hence universal P convergence to2 is equivalent to Collatz. Also P^floor(a/2)(rho(n))=rho((3n+1)/2^a) for every positive odd n and a=v2(3n+1).
status: proved
tier: 0
lean: Collatz.L5273.claim
depends_on: [L5150, L5272]
created: 2026-10-27T03:40:00Z
updated: 2026-11-23T20:33:20Z
---

# The complete fiber parent and its first-return conjugacy

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L5273_fiber_parent_first_return/_proof|_proof]]: All fiber siblings fill the missing roots and yield an explicit unique parent conjugate to first return to integers congruent to two modulo six.

***

The [proof](_proof.md) is author-recorded, tier 0. The declaration named in
the `lean:` field, `Collatz.L5273.claim`, exists in the Lean corpus and
passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry,
no native_decide); it imports the Lean modules of L5272 for the arithmetic of
`kappa` and ranks. No `Fidelity.lean` pins and no independent
whole-statement fidelity audit of that declaration are retained, so the
tier stays as recorded. The universal source-selection problem remains open;
no independent tier or solution of Collatz is claimed.

**Dependency roles.** [[theory/models_computation/sparse_transport/L5150_positive_core_reduction/_index|L5150 supplies the positive integer fibers and canonical rank]]; [[theory/models_computation/source_elimination/L5272_restricted_sibling_roots/_index|L5272 supplies the restricted graph root classification]].

## Roadmap

The stated finite identities or scoped obstructions are proved here.
The [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/even_budget_grammar|complete argument and remaining strict-improvement gap]]
explain what they supply toward the target.

## Evidence

From the repository root run:

    uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/inverse_minima/main.py

The [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/inverse_minima/_index|evidence scope]]
separates exact finite checks from the written arguments for all parameters.
