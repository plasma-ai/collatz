---
name: theory/models_computation/source_elimination/L12450_guarded_half_rank_completions
title: "Guarded half-rank numerical completions"
desc: "Two actual nonpower half-rank entrances merge with unchanged packet sources at complete unequal original clocks."
tags: []
sources: []
id: L12450
statement: >-
  For every ordinary packet parameter j>=0 with j=0 modulo 2^57, canonical Q=R/2-118 satisfies T^(N+97)(R-1)=T^(N+96)(Q-1). For j=j_star+2^256 modulo 2^1687, j_star=1459496671757834122103436258709470307111638647474261862182822545006511862668855, canonical Q=R/2-5902 satisfies T^(N+1727)(R-1)=T^(N+1726)(Q-1). These are native original-price identities. The second guard has the same coverage as the corresponding L12441 calibration, not new universal packet coverage.
status: proved
tier: 0
depends_on: [L12433, L12449]
created: 2026-10-30T02:00:00Z
updated: 2026-10-30T02:24:45Z
---

# Guarded half-rank numerical completions

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L12450_guarded_half_rank_completions/_proof|_proof]]: Two actual nonpower half-rank entrances merge with unchanged packet sources at complete unequal original clocks.

[[theory/models_computation/source_elimination/L12450_guarded_half_rank_completions/evidence/_index|evidence/]]: Replays thirty full-divisor entrances and all native suffixes through 4096, checks the two retained full-word identities and all four control cycles.

***

## Standing and scope

Author-recorded proof, tier 0. No independent adversarial review or formal
verification is claimed. The pointwise ordinary supplier and the full
Collatz conjecture remain open.

**Dependency roles.** [[theory/models_computation/source_elimination/L12433_exit_coalescence_payer/_index|L12433 supplies the native packet and its original price bounds]]. [[theory/models_computation/source_elimination/L12449_native_half_rank_exits/_index|L12449 supplies the native original entrance and exit transport]].

## Roadmap

There is no open obligation inside the stated scope. The
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/coupled_suffix_selection|coupled suffix argument]]
explains its role in ordinary selection and the remaining gaps.

## How to verify

Read the [proof](_proof.md) and run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/models_computation/source_elimination/L12450_guarded_half_rank_completions/evidence/main.py
```

Replays thirty full-divisor entrances and all native suffixes through 4096, checks the two retained full-word identities and all four control cycles. Successful execution confers no independent verification tier.
