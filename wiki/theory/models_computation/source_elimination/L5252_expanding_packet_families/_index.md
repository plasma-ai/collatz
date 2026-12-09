---
name: theory/models_computation/source_elimination/L5252_expanding_packet_families
desc: "Guarded positive powers of three leave every fixed catalogue and can return from a whole packet at larger canonical rank."
tags: []
sources: []
id: L5252
statement: "For every K>=1, each positive odd exponent d satisfying 3^d=-5 mod 2^(3(K+2)) gives a source pi(3^d) unchanged by the depth-K catalogue of L5250; such exponents exist in an infinite progression. Moreover, for every l>=3 there are infinitely many positive odd d with 3^d+5=2^(3l+1) C and 9^l C=31 mod32. Their first l induced returns end at y=(2,(3*9^l C-5)/8), with rho(y)>3^d+1 and with no incoming D predecessor. All statements concern literal positive integer paths."
status: proved
tier: 0
depends_on: [L5250, L5251]
created: 2026-10-26T17:30:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/models_computation/source_elimination/L5252_expanding_packet_families

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L5252_expanding_packet_families/_proof|_proof]]: Literal ternary-power families defeat each fixed return catalogue and first-exit payment.

***

The [proof](_proof.md) is author-recorded, tier 0. The varying source in these counterfamilies does not refute vanishing original residual mass. The proof also states the complete incoming valuation obstruction supplied by L5251.

The [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/_index|source-elimination argument]] states the consumer,
the failed suppliers and the exact remaining extinction problem.
The [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/_index|finite evidence account]] separates
exact regression checks from the universal deductions.

From the repository root, run:

    uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/main.py

## Roadmap

The stated expanding-packet catalogue-escape counterfamilies are closed at author standing (tier 0; no independent review or Lean formalization). Establishing vanishing original residual mass in [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/_index|the source-elimination sketch]] remains open.
