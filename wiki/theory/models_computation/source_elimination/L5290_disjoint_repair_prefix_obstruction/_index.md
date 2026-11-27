---
name: theory/models_computation/source_elimination/L5290_disjoint_repair_prefix_obstruction
title: "A prefix obstruction to frozen positive-gadget repairs"
desc: "Binary prefix congruences prevent half or quarter equal-constant completions after the specified first complete positive gadget."
tags: []
sources: []
id: L5290
statement: "Equal-length, equal-constant words with a common length-j prefix whose first letter is E and odd-count difference delta>0 require 2^j dividing 3^delta-1. If their first mismatch is a complete positive gadget O E^a O^r EE versus EO E^(a-1) O^r EO, with a even and at least 2 and integer r>=0, it cannot be frozen and extended to an equal-constant word of excess one odd letter; on an actual word beginning EO, excess two is also impossible. The obstruction concerns this first whole gadget, not overlapping edits or changed constants."
status: proved
tier: 0
depends_on: [L5281, L5288]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T14:35:09Z
---

# A prefix obstruction to frozen positive-gadget repairs

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L5290_disjoint_repair_prefix_obstruction/_proof|_proof]]: Binary prefix congruences prevent half or quarter equal-constant completions after the specified first complete positive gadget.

***

The [proof](_proof.md) is author-recorded, tier 0. The scope is the stated
arithmetic construction or obstruction; no universal source coverage follows.

**Dependency roles.** [[theory/models_computation/source_elimination/L5281_constant_fiber_rescheduling/_index|L5281 supplies the affine word decoder and native integrality]]; [[theory/models_computation/source_elimination/L5288_adaptive_word_repair_composition/_index|L5288 supplies the complete positive gadget]].

## Roadmap

The [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/arithmetic_repairs|arithmetic repair argument]]
states the consumer and the remaining prescribed-source gap.

## Evidence

From the repository root run:

    uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/arithmetic_repairs/main.py

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/arithmetic_repairs/_index|The evidence scope]]
distinguishes exact finite witnesses from the written all-parameter proofs.
