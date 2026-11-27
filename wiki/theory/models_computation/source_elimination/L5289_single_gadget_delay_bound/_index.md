---
name: theory/models_computation/source_elimination/L5289_single_gadget_delay_bound
title: "A delay bound for unpaid single-gadget repairs"
desc: "A paying single complete gadget either already descends forward or needs more than 2^i/37 preceding even steps."
tags: []
sources: []
id: L5289
statement: "Let R=2^i*w be canonical with i>=6 and let its actual endpoint word contain P O E^a O^r EE, where a>=2 is even and r>=1. Write P(x)=(3^p*x+C)/2^j. If the single alternate word P EO E^(a-1) O^r EO has a smaller positive canonical endpoint, then C<=3^(i+p-2)/4 forces ordinary forward rank payment by the end of O E^a. If no such forward payment has occurred, the prefix P contains more than 2^i/37 letters E."
status: proved
tier: 0
depends_on: [L5288]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T14:35:09Z
---

# A delay bound for unpaid single-gadget repairs

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L5289_single_gadget_delay_bound/_proof|_proof]]: A paying single complete gadget either already descends forward or needs more than 2^i/37 preceding even steps.

***

The [proof](_proof.md) is author-recorded, tier 0. The scope is the stated
arithmetic construction or obstruction; no universal source coverage follows.

**Dependency roles.** [[theory/models_computation/source_elimination/L5288_adaptive_word_repair_composition/_index|L5288 supplies the exact input offset and endpoint rank formula]].

## Roadmap

The [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/arithmetic_repairs|arithmetic repair argument]]
states the consumer and the remaining prescribed-source gap.

## Evidence

From the repository root run:

    uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/arithmetic_repairs/main.py

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/arithmetic_repairs/_index|The evidence scope]]
distinguishes exact finite witnesses from the written all-parameter proofs.
