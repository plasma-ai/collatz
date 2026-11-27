---
name: theory/models_computation/source_elimination/L5269_saturation_selector_failures
title: "Greedy and fixed-width saturation failures"
desc: "An infinite family defeats full odd-tail saturation at every budget, and a complete finite witness defeats the last-two-position repair."
tags: []
sources: []
id: L5269
statement: >-
  Let G_d restrict the F_d recurrence to the last legal odd-inverse position before every E, and let W_d retain only the last two positions. For every j>=0, n=111+26244j, z=T(n)=167+39366j and h=103+24576j are positive, n and h are canonical, rho(z)=n+1, and the literal word EEOEOOOOEOOO sends z to h. Thus F_4(z)<=h+1<n+1=G_d(z) for every d>=0. At z=167 no paying inverse word O^a E^e O^b with e>=1 exists at any clocks. At z=59273317 and d=8, F_d(z)=15400960 while W_d(z)=59273318.
status: proved
tier: 0
depends_on: [L5268]
created: 2026-10-27T03:40:00Z
updated: 2026-10-27T03:51:31Z
---

# Greedy and fixed-width saturation failures

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L5269_saturation_selector_failures/_proof|_proof]]: An infinite family defeats full odd-tail saturation at every budget, and a complete finite witness defeats the last-two-position repair.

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
