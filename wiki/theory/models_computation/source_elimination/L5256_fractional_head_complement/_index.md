---
name: theory/models_computation/source_elimination/L5256_fractional_head_complement
desc: Compatible integer progressions evade both fractional heads and any prescribed finite packet window.
tags: []
sources: []
id: L5256
statement: For every ell>=3,d>=1,L>=0, intersect the binary residue C=-9^(-ell) mod2^(3L+5), u=3^(-d)(2^(3ell+1)C-5) mod2^(3ell+3L+6), with u=-2*4^(-(d+2)) mod9. This gives infinitely many positive n=3^d u with exact original valuation d. Both L5255 head valuations equal one and their ranks exceed n+1; the first ell+L induced returns exceed n+1. Every subsequent actual Q meeting through clock ell+L+1 has canonical representative m=1 mod3, rank above n+1, and v3(16m+5)=1. Hence neither of those two heads nor its d=0 M extension supplies a contraction on that displayed window. This is a family of finite-window exceptions, not one infinite avoiding integer orbit.
status: proved
tier: 0
depends_on:
- L5252
- L5255
created: '2026-10-26T20:00:00Z'
updated: 2026-10-26T20:14:32Z
---

# theory/models_computation/source_elimination/L5256_fractional_head_complement

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L5256_fractional_head_complement/_proof|_proof]]: Compatible integer progressions evade both fractional heads and any prescribed finite packet window. The argument retains its exact scope.

***

The [proof](_proof.md) is author-recorded at tier 0. No independent
verification, fixed-original coverage or conjecture-level conclusion is asserted.

**Dependency roles.** [[theory/models_computation/source_elimination/L5252_expanding_packet_families/_index|L5252 provides the forced expanding packet geometry]]; [[theory/models_computation/source_elimination/L5255_two_fractional_head_families/_index|L5255 defines the two candidate heads whose membership is excluded]].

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
