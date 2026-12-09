---
name: theory/models_computation/source_elimination/L5253_packet_exit_inverse_reserve
desc: "Every inverse clock at a guarded packet exit is blocked until the original ternary reserve is exhausted."
tags: []
sources: []
id: L5253
statement: "Let l>=3 and n be a positive multiple of three with n+5=2^(3l+1) C, C positive odd, and 9^l C=31 mod32. Set d=v3(n), t=3l+2, q=2l+1, A=3^q, D=2^t, B=5A-7D/2, Y=(An+B)/D and Yprime=(3Y+1)/2. No positive m<n reaches Y in a literal shortcut path with at most d+q odd steps, and none reaches Yprime with at most d+q+1 odd steps, irrespective of total path length. Hence a Q ancestor p of pi(Y) with rho(p)<rho(pi(n))=n+1 must spend more than d+2l+1 odd steps before reaching that fiber."
status: proved
tier: 0
depends_on: [L5252]
created: 2026-10-26T17:30:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/models_computation/source_elimination/L5253_packet_exit_inverse_reserve

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L5253_packet_exit_inverse_reserve/_proof|_proof]]: A control-cycle correction excludes smaller ancestors through the original ternary reserve at every inverse clock.

***

The [proof](_proof.md) is author-recorded, tier 0. The proof is uniform in packet length and inverse clock. It does not exclude the next odd step beyond the stated reserve or a later forward meeting point; it is not a no-ancestor or convergence theorem.

The [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/_index|source-elimination argument]] states the consumer,
the failed suppliers and the exact remaining extinction problem.
The [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/_index|finite evidence account]] separates
exact regression checks from the universal deductions.

From the repository root, run:

    uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/main.py

## Roadmap

The stated inverse-clock blocking bound through the ternary reserve is closed at author standing (tier 0; no independent review or Lean formalization). Analyzing post-reserve odd steps, later forward meetings, and global extinction in [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/_index|the source-elimination sketch]] remains open.
