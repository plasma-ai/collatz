---
name: theory/models_computation/source_elimination/L5270_adaptive_shadow_pruning
title: "Adaptive pruning by a finite shadow budget"
desc: "An exact shadow count safely removes whole interrupted inverse branches while retaining complete minima; its required width is unbounded."
tags: []
sources: []
id: L5270
statement: >-
  For d>=1 let H(d) be the maximum number of legal maps b->2b/3, starting at b=1, with at most d-1 maps b->2b+1. This maximum is finite and unbounded as d varies. In the F_d recurrence, after an initial inverse O chain with v=v3(z+1), retaining only interruption indices j>=max(0,v-H(d)), together with the direct full O tail, computes exactly F_d. A weaker sufficient discard criterion for remaining reserve m>=1 is 2*3^m>2^m*3^(d-1). The maximum is computed by K(0,b)=v3(b), K(r,b)=max(v3(b),max_(0<=j<=v3(b))(j+K(r-1,2*(2/3)^j*b+1))), and H(d)=K(d-1,1).
status: proved
tier: 0
depends_on: [L5268]
created: 2026-10-27T03:40:00Z
updated: 2026-10-27T03:51:31Z
---

# Adaptive pruning by a finite shadow budget

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L5270_adaptive_shadow_pruning/_proof|_proof]]: An exact shadow count safely removes whole interrupted inverse branches while retaining complete minima; its required width is unbounded.

***

The [proof](_proof.md) is author-recorded, tier 0. The universal
source-selection problem remains open; no independent tier or solution
of Collatz is claimed.

**Dependency roles.** [[theory/models_computation/source_elimination/L5268_complete_even_budget_minimum/_index|L5268 supplies the complete inverse minimum and recurrence]].

## Roadmap

The stated finite identities or scoped obstructions are proved here.
The [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/even_budget_grammar|complete argument and remaining strict-improvement gap]]
explain what they supply toward the target.

## Evidence

From the repository root run:

    uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/inverse_minima/main.py

The [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/inverse_minima/_index|evidence scope]]
separates exact finite checks from the written arguments for all parameters.
