---
name: theory/models_computation/source_elimination/L5271_actual_minimum_transport
title: "Exact inverse-minimum transport on an original orbit"
desc: "New-branch identities preserve a fixed original threshold and explain bounded-budget plateaus without claiming forced improvement."
tags: []
sources: []
id: L5271
statement: >-
  For an actual shortcut orbit z_t from a canonical n=R-1 and its even count D_t, F_(D_t+b)(z_t)<=R is nonincreasing in t for every fixed b>=0. If x is odd and y=T(x), F_0(y)=F_0(x) and F_d(y)=min(F_d(x),F_(d-1)(3x+1)) for d>=1; the extra term is infinity at d=1 and equals F_(d-2)(6x+2) for d>=2. If x=2y is even, F_(d+1)(y)=min(F_d(x),y+1 when y is odd,F_(d+1)((x-1)/3) when y=2 mod3), with absent terms infinity. For n=2^N-1, d>=1 and H(d)<t<=N, F_d(T^t(n))=F_d(T^H(d)(n)). None of these identities asserts strict improvement.
status: proved
tier: 0
depends_on: [L5268, L5270]
created: 2026-10-27T03:40:00Z
updated: 2026-10-27T03:51:31Z
---

# Exact inverse-minimum transport on an original orbit

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L5271_actual_minimum_transport/_proof|_proof]]: New-branch identities preserve a fixed original threshold and explain bounded-budget plateaus without claiming forced improvement.

***

The [proof](_proof.md) is author-recorded, tier 0. The universal
source-selection problem remains open; no independent tier or solution
of Collatz is claimed.

**Dependency roles.** [[theory/models_computation/source_elimination/L5268_complete_even_budget_minimum/_index|L5268 supplies the complete inverse minimum and recurrence]]; [[theory/models_computation/source_elimination/L5270_adaptive_shadow_pruning/_index|L5270 supplies the safe adaptive tail identity]].

## Roadmap

The stated finite identities or scoped obstructions are proved here.
The [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/even_budget_grammar|complete argument and remaining strict-improvement gap]]
explain what they supply toward the target.

## Evidence

From the repository root run:

    uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/inverse_minima/main.py

The [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/inverse_minima/_index|evidence scope]]
separates exact finite checks from the written arguments for all parameters.
