---
name: theory/models_computation/source_elimination/L12453_carry_aware_crossing
title: "Carry-aware crossing from the actual odd count"
desc: "An exact no-crossing product gives a sufficient descent test; the packet homogeneous threshold is valid with an explicit clock cap."
tags: []
sources: []
id: L12453
statement: >-
  For the shortcut 3x+1 map, let x0 be a positive ordinary integer, K>=2 an integer, and o_t the number of odd steps in its first t steps, t>=0. If 2^t K^(o_t+1)>x0(3K+1)^o_t, then some iterate with clock 0<=i<=t is less than K. For the packet of L12433, put K=R-1 and B(N)=(2 log2(3)/3-1)N+25 log2(3)-35. Applied at x0=3^A-10, the condition t-o_t log2(3)>B(N) is sufficient for the same crossing whenever 1<=t<=K. Either condition supplies a canonical donor Q<R and finite literal clocks merging its head with the original head. Neither condition is asserted to occur on every packet member.
status: proved
tier: 0
depends_on: [L12433]
created: 2026-10-30T05:40:00Z
updated: 2026-10-30T05:56:15Z
---

# Carry-aware crossing from the actual odd count

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L12453_carry_aware_crossing/_proof|_proof]]: An exact no-crossing product gives a sufficient descent test; the packet homogeneous threshold is valid with an explicit clock cap.

[[theory/models_computation/source_elimination/L12453_carry_aware_crossing/evidence/_index|evidence/]]: Checks 190880 actual source/threshold/time cases, the 719 carry counterexample, and complete 3x-1 and 5x+1 control cycles. The unbounded consumer and the capped packet corollary use the written proof.

***

## Standing and scope

Author-recorded proof, tier 0. No independent adversarial review or formal
verification is claimed. The prescribed-source selector and the full
Collatz conjecture remain open.

**Dependency roles.** [[theory/models_computation/source_elimination/L12433_exit_coalescence_payer/_index|L12433]] supplies only the packet's literal prefixes and original price; the general product inequality is derived directly.

## Roadmap

The stated proposition has no open proof obligation. The
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/carry_and_clock_selection|carry and clock selection argument]]
places it in the complete merger sketch and states the ordinary input
still missing from that sketch.

## How to verify

Read the [proof](_proof.md) and run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/models_computation/source_elimination/L12453_carry_aware_crossing/evidence/main.py
```

Checks 190880 actual source/threshold/time cases, the 719 carry counterexample, and complete 3x-1 and 5x+1 control cycles. The unbounded consumer and the capped packet corollary use the written proof. A successful run confers no independent verification tier.
