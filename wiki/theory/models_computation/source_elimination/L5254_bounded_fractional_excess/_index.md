---
name: theory/models_computation/source_elimination/L5254_bounded_fractional_excess
desc: A finite-shadow hypothesis excludes any bounded odd excess beyond the original reserve.
tags: []
sources: []
id: L5254
statement: For the packet input ell>=3, n=3^d u>0, d>=1, gcd(u,6)=1, n+5=2^(3ell+1)C with C odd and 9^ell C=31 mod32, set q=2ell+1, Y=(3*9^ell*C-7)/2 and Yprime=(3Y+1)/2. For E>=1 let B_E=floor((5*3^E-1)/2^E). Suppose every integer 1<=b<=B_E reaches 1 with at most tau_E odd shortcut steps. If d>tau_E and 4^d*2^E>2^(2tau_E+1)*3^(d+E), no positive m<n reaches Y with at most d+q+E odd steps or Yprime with at most d+q+1+E, at any total clock. For E=1,...,12 the retained finite shadow checks supply respectively tau_E=(5,6,6,7,41,41,42,43,45,46,52,52) and sufficient d=(28,35,36,42,208,209,215,221,232,239,269,270).
status: proved
tier: 0
depends_on:
- L5253
created: '2026-10-26T20:00:00Z'
updated: 2026-10-26T20:14:32Z
---

# theory/models_computation/source_elimination/L5254_bounded_fractional_excess

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L5254_bounded_fractional_excess/_proof|_proof]]: A finite-shadow hypothesis excludes any bounded odd excess beyond the original reserve. The argument retains its exact scope.

***

The [proof](_proof.md) is author-recorded at tier 0. No independent
verification, fixed-original coverage or conjecture-level conclusion is asserted.

**Dependency roles.** [[theory/models_computation/source_elimination/L5253_packet_exit_inverse_reserve/_index|L5253 gives both integral cuts, nonnegative shadows and the ratio below five]].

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
