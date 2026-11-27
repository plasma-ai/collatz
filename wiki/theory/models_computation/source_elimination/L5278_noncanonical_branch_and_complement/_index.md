---
name: theory/models_computation/source_elimination/L5278_noncanonical_branch_and_complement
title: "Noncanonical siblings and their complete valuation complement"
desc: "A noncanonical sibling is essential at rank 11548; a guarded affine family pays, while a short macro leaves nine exact valuation strata."
tags: []
sources: []
id: L5278
statement: "The complete minima satisfy M_7(11548)=11392 and M_5(46190)=46190; the only paying first branch at budget 7 is S_1=69286. For canonical X with 4|X and v3(4096X-2359)=12, the path S_1,S_0,B_5,B_1,B_7 has cost 7 and output (524288X-301952)/531441<X. For every canonical X with 4|X, the shorter S_1,S_0,B_(r+1) path, r=v3(16X-7), has cost 5 and output 2^(r+1)(16X-7)/3^r, below X exactly when r>=9. The residual unit alone is not its co-orbit rank."
status: proved
tier: 0
depends_on: [L5273, L5274]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T09:12:49Z
---

# Noncanonical siblings and their complete valuation complement

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L5278_noncanonical_branch_and_complement/_proof|_proof]]: A noncanonical sibling is essential at rank 11548; a guarded affine family pays, while a short macro leaves nine exact valuation strata.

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
