---
name: theory/models_computation/source_elimination/L5257_fixed_source_incoming_exclusions
desc: Complete finite incoming searches exclude specified original-rank reductions at large trunks and later meetings.
tags: []
sources: []
id: L5257
statement: For d in {5643,50443}, put n=3^d, R=n+1 and X_j=3^j4^(d+1-j)+1 for 0<=j<=d. No state p with rho(p)<R has Qp=pi(X_j), and none has Q^2p=pi(X_0). For the five (n,ell) pairs specified in the proof and assets/cases.json, define the exact forced endpoint Z there. At either target pi(Z) or Q(pi(Z)), no p of rank below n+1 reaches that target in one or two Q steps. These finite exclusions include every target-fiber root and every admissible padding, using the proved rank cutoff and the analytic large-j trunk bound.
status: proved
tier: 0
depends_on:
- L5250
- L5255
- L5256
- L5258
created: '2026-10-26T20:00:00Z'
updated: 2026-10-26T20:14:32Z
---

# theory/models_computation/source_elimination/L5257_fixed_source_incoming_exclusions

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L5257_fixed_source_incoming_exclusions/_proof|_proof]]: Complete finite incoming searches exclude specified original-rank reductions at large trunks and later meetings. The argument retains its exact scope.

***

The [proof](_proof.md) is author-recorded at tier 0. No independent
verification, fixed-original coverage or conjecture-level conclusion is asserted.

**Dependency roles.** [[theory/models_computation/source_elimination/L5250_finite_source_stages/_index|L5250 supplies the quotient fibers and rank]]; [[theory/models_computation/source_elimination/L5255_two_fractional_head_families/_index|L5255 identifies the attached integral trunk]]; [[theory/models_computation/source_elimination/L5256_fractional_head_complement/_index|L5256 gives four fixed complementary inputs]]; [[theory/models_computation/source_elimination/L5258_shifted_exit_inverse_reserve/_index|L5258 gives the exact later-meeting coordinates]].

The [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/_index|source-elimination sketch]] explains which
selection step this result supplies or obstructs. The
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/fractional/_index|exact evidence account]] states the finite domains,
literal controls, computational reductions and remaining limits.

From the repository root, run:

    uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/fractional/main.py

## Roadmap

The stated scoped result is closed at author standing. Constructing a
paying merger for each unchanged original integer, and proving original
source extinction, remain separate open obligations in the research sketch.
