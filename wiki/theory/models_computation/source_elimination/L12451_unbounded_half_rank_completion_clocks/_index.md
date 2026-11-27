---
name: theory/models_computation/source_elimination/L12451_unbounded_half_rank_completion_clocks
title: "Unbounded clocks for early half-rank completion"
desc: "Positive ordinary packet instances defeat every uniform numerical exit-tail bound for the entire early negative-cycle half-rank family."
tags: []
sources: []
id: L12451
statement: >-
  For every integer H>=4 there is an ordinary packet parameter j>=0 for which no canonical Q=R/2+delta<R whose shadow first enters -5 by clock N+35 has a merger with both exit-tail clocks at most H. The excluded equality is T^(N+36+s)(R-1)=T^(N+35+t)(Q-1) with 0<=s,t<=H. More generally, if A>=4H+3 and 3^A-10 has H initial native O letters, it has no numerical merger in that clock box with any positive 3^(A-d)-h, d>=4, h in {5,7,10}. One may take j=j0+2^(H-4), where j0 is the least residue of -(N0/6)*(3^22)^(-1) modulo 2^(H-4). This is a family of finite-box counterexamples, not one ordinary input failing forever and not an exclusion at other cuts.
status: proved
tier: 0
depends_on: [L12433, L12449]
created: 2026-10-30T02:00:00Z
updated: 2026-10-30T02:24:45Z
---

# Unbounded clocks for early half-rank completion

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L12451_unbounded_half_rank_completion_clocks/_proof|_proof]]: Positive ordinary packet instances defeat every uniform numerical exit-tail bound for the entire early negative-cycle half-rank family.

[[theory/models_computation/source_elimination/L12451_unbounded_half_rank_completion_clocks/evidence/_index|evidence/]]: Checks ordinary all-O packet instances, the exact numerical separation margins, 6186 complete unequal-clock boxes and all four controls.

***

## Standing and scope

Author-recorded proof, tier 0. No independent adversarial review or formal
verification is claimed. The pointwise ordinary supplier and the full
Collatz conjecture remain open.

**Dependency roles.** [[theory/models_computation/source_elimination/L12433_exit_coalescence_payer/_index|L12433 supplies the native packet and its original price bounds]]. [[theory/models_computation/source_elimination/L12449_native_half_rank_exits/_index|L12449 puts all early half-rank companions in the bounded-exponent exit family]].

## Roadmap

There is no open obligation inside the stated scope. The
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/coupled_suffix_selection|coupled suffix argument]]
explains its role in ordinary selection and the remaining gaps.

## How to verify

Read the [proof](_proof.md) and run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/models_computation/source_elimination/L12451_unbounded_half_rank_completion_clocks/evidence/main.py
```

Checks ordinary all-O packet instances, the exact numerical separation margins, 6186 complete unequal-clock boxes and all four controls. Successful execution confers no independent verification tier.
