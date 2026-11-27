---
name: theory/models_computation/source_elimination/L12886_unbounded_paid_carry
title: "Normalized carry is unbounded with terminating paid inputs"
desc: "Exact ordinary pairs with a terminating head have unbounded normalized synchronous carry; their sources already decrease immediately."
tags: []
sources: []
id: L12886
statement: "For every H>=1 put L=H+2, k=2^H+1, r=2(k-2), J=3^(L-1), B=2^L*(2^J+1)/3^L-1, p=2^r*B and X0=9p+2. These are positive integers; p reaches 1 by E^r O^L E^J. At common clock r+L, source word (EO)^(r/2) O^L and paid word E^r O^L give Y=2^J and X=3^k*2^J+c_L, where c_L=(1-(3/2)^L)*3^k+3*(3/2)^L-1 is an odd integer and |c_L|/(3^k+1)>(6/7)*(3/2)^L-1. Consequently no uniform normalized synchronous carry bound holds even for these terminating paid inputs."
status: proved
tier: 0
depends_on: []
created: 2026-10-29T19:45:00Z
updated: 2026-10-29T19:50:32Z
---

# Normalized carry is unbounded with terminating paid inputs

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L12886_unbounded_paid_carry/_proof|_proof]]: Exact ordinary pairs with a terminating head have unbounded normalized synchronous carry; their sources already decrease immediately.

[[theory/models_computation/source_elimination/L12886_unbounded_paid_carry/terminal_packets|terminal_packets]]: An odd-source family defeats three specified forward packets, including an adaptive unbounded odd run, while a smaller original predecessor pays every member.

***

The [proof](_proof.md) is author-recorded, tier 0. No independent
verification, keystone classification or conjecture solution is claimed.

The sources in this theorem are even and immediately decrease. The result excludes a global carry bound, not a bound restricted to carefully chosen surviving macro boundaries.

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/paired_carry/_index|The paired-carry sketch states the conditional consumer and the remaining original-price acquisition gap]].

## How to verify

Run the exact finite checks from the repository root:

```sh
uv run --no-sync python -O wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/paired_carry/evidence/main.py
```

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/paired_carry/evidence/_index|The evidence owner specifies the checked domains and required retained input]].
The symbolic proof supplies the unbounded conclusions; finite fixtures do not.

## Roadmap

The stated result is complete at author standing. The linked sketch's
universal original-price constructor remains open.
