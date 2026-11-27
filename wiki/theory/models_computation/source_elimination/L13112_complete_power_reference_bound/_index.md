---
name: theory/models_computation/source_elimination/L13112_complete_power_reference_bound
title: "Complete power-bank reference bound"
desc: "An exact positive reference kernel bounds the odd excess of every originally cheaper power-bank donor, with no clock or even budget."
tags: []
sources: []
id: "L13112"
statement: "Let N>=41 satisfy N=41 modulo486, set X=2^N, n=(512X-1129)/729 and K=v3(X-2894). For every s>=0, every positive integer q<n and every native shortcut 3x+1 word from q to 3^(N+s)-1, its odd count b satisfies b>N+s+K, without a length or even-count restriction. For N=527+243*2^3940*t, positive ordinary t realize arbitrarily large K, so a finite reduced donor-word list with bounded odd excess cannot cover the family through nonnegative power shifts."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-30T07:48:05Z"
updated: 2026-10-30T08:04:30Z
---

# Complete power-bank reference bound

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L13112_complete_power_reference_bound/_proof|_proof]]: A complete inverse cut, one finite ordinary kernel and exact transfer of the original price prove the unbounded odd-excess obstruction.

***

The [proof](_proof.md) is author-recorded, tier 0. No independent verification,
strictly weaker keystone classification, pillar result or Collatz solution is claimed.

The proof cuts every inverse word after N+s letters and uses a complete finite
ordinary kernel at X0=2894. It preserves the full original price even when the
leading price coefficient is unfavorable.

**Related method.** [[theory/models_computation/source_elimination/L5280_positive_ghost_minimum_bounds/_index|The positive-reference method gives earlier bounds with a bounded even allowance]].
The complete cut and explicit all-shift kernel here are proved directly;
that earlier result is context, not an additional premise.

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/power_reference_banks/_index|The research sketch places this obstruction at the pointwise guard-construction gap]].
[[theory/models_computation/source_elimination/L13113_first_integer_reference_entry/_index|The first-integer entry bound describes the fractional escape required for one fixed ordinary input]].

## How to verify

From the repository root:

```sh
uv run --no-sync python -O wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/power_reference_banks/evidence/main.py --group core
```

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/power_reference_banks/evidence/_index|The evidence owner states the finite domains, exact arithmetic, source dependencies and limits]].
The unbounded conclusion uses the written reduction, not extrapolation.

## Roadmap

The stated bound is complete at author standing. A source-dependent unbounded
guard construction, other power indices and later numerical mergers remain open.
