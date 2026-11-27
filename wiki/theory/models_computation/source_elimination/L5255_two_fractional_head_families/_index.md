---
name: theory/models_computation/source_elimination/L5255_two_fractional_head_families
desc: Two guarded incoming families cross the fractional reserve and contract the original canonical rank.
tags: []
sources: []
id: L5255
statement: Let d>=1 and let u be a positive integer with gcd(u,6)=1 and n=3^d u=3 mod8. If S=v3(4^(d+2)u+5)>=d+7, the positive odd p=2^S(4^(d+2)u+5)/3^S-1 satisfies Q^(d+2)pi(p)=pi(n) and rho(pi(p))<(8/9)(n+1). If S=v3(96*4^d u+33)>=d+12, p=2^S(96*4^d u+33)/3^S-1 instead satisfies Q^(d+1)pi(p)=pi(n) and the same rank inequality. The signed merger costs are at most d+2 and d+1. For every ell>=3,d>=1,L>=0, each family has infinitely many compatible packet inputs whose first ell+L induced forward returns all have rank greater than n+1.
status: proved
tier: 0
depends_on:
- L5250
- L5252
created: '2026-10-26T20:00:00Z'
updated: 2026-10-26T20:14:32Z
---

# theory/models_computation/source_elimination/L5255_two_fractional_head_families

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L5255_two_fractional_head_families/_proof|_proof]]: Two guarded incoming families cross the fractional reserve and contract the original canonical rank. The argument retains its exact scope.

***

The [proof](_proof.md) is author-recorded at tier 0. No independent
verification, fixed-original coverage or conjecture-level conclusion is asserted.

**Dependency roles.** [[theory/models_computation/source_elimination/L5250_finite_source_stages/_index|L5250 supplies the canonical quotient and merger-cochain interface]]; [[theory/models_computation/source_elimination/L5252_expanding_packet_families/_index|L5252 supplies the induced packet return geometry]].

For comparison, [[theory/models_computation/source_elimination/L5254_bounded_fractional_excess/_index|L5254 locates the bounded-excess range escaped by these growing valuations]]; that exclusion is not a premise of the construction.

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
