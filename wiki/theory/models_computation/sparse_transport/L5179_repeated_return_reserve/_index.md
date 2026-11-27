---
name: theory/models_computation/sparse_transport/L5179_repeated_return_reserve
title: "L5179: Repetition reserve on one original integer"
desc: "Equal guarded factors force a binary reserve at the same positive source; full language complexity does not determine this reserve."
tags: []
sources: []
id: L5179
statement: "Let one positive integer Z_0 execute guarded closed returns F_k(Z)=(3^k Z+16679*2^k)/2^(k+11), with every center k>=19. Put K_j=sum_(t<j)k_t, M_j=K_j+11j and g_j=K_j log2(3)-M_j. If equal length-n factors W occur at positions i<j, then log2(Z_0+100)>M(W)-g_j, where M(W)=sum_(k in W)(k+11). For an infinite code in [19,K] of factor complexity p(n), log2(Z_0+100)>30n-g_K p(n). Full binary language complexity does not determine boundedness of the repetition score: on centers19,20 there are full-language codes with unbounded score, whereas independent fair codes have bounded score almost surely."
status: proved
tier: 0
depends_on: ["L5169"]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T02:44:44Z
---

# L5179: Repetition reserve on one original integer

[[theory/models_computation/sparse_transport/_index|..]]

[[theory/models_computation/sparse_transport/L5179_repeated_return_reserve/_proof|_proof]]: Equal guarded factors force a binary reserve at the same positive source; full language complexity does not determine this reserve.

***

Let one positive integer Z_0 execute guarded closed returns F_k(Z)=(3^k Z+16679*2^k)/2^(k+11), with every center k>=19. Put K_j=sum_(t<j)k_t, M_j=K_j+11j and g_j=K_j log2(3)-M_j. If equal length-n factors W occur at positions i<j, then log2(Z_0+100)>M(W)-g_j, where M(W)=sum_(k in W)(k+11). For an infinite code in [19,K] of factor complexity p(n), log2(Z_0+100)>30n-g_K p(n). Full binary language complexity does not determine boundedness of the repetition score: on centers19,20 there are full-language codes with unbounded score, whereas independent fair codes have bounded score almost surely.

**Dependency role.** [[theory/models_computation/sparse_transport/L5169_closed_pair_return/_index|L5169 supplies the exact guarded affine return]]. The lattice and probability arguments below are given in full.

## Standing and verification

The [proof](_proof.md) is author-recorded, tier 0. No independent review
or formal verification is asserted. The finite calculations and exact
witnesses are checked by [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/continuations/_index|the continuation evidence]].
Its computations do not replace the universal mathematical arguments.
From the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/continuations/main.py
```

## Roadmap

The stated proposition is proved at author standing. Its remaining
application gap is described in [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/positive_forms|the source transport continuation]].
No all-source occupation bound or convergence theorem is claimed.
