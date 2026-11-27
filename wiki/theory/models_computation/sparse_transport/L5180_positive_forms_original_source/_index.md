---
name: theory/models_computation/sparse_transport/L5180_positive_forms_original_source
title: "L5180: Positive forms with the original source retained"
desc: "A positive approximation criterion, exact changing-code transfer and ternary-content pullback identify the missing short-vector estimate."
tags: []
sources: []
id: L5180
statement: "For H in Z_2 and V>=1 define mu_V=V-log2 min{A+B:A>=1,B>=0,AH=B mod2^V}. Then mu_V tends to infinity exactly when H is not a negative rational. If H=-p/r with p,r positive, mu_V<=log2 max(p,r). Along actual guarded centers k>=19, a positive tail form of precision V and margin mu gives log2(Z_0+100)>mu-[K_t log2(3)-M_t]-11. With S_t=sum_(i<t)2^M_i/3^K_i and D_t=3^K_t S_t, imposing D_t A+2^M_t B=0 mod3^K_t permits full ternary cancellation of the pulled form and is bijective with the original lattice aH_0=b mod2^(V+M_t), a>0,b>=S_t a. Odd saturation of a sublattice of the binary form lattice with the same binary index is the full binary lattice; none of these identities asserts a short positive vector for the target code."
status: proved
tier: 0
depends_on: ["L5169", "L5172"]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T02:44:44Z
---

# L5180: Positive forms with the original source retained

[[theory/models_computation/sparse_transport/_index|..]]

[[theory/models_computation/sparse_transport/L5180_positive_forms_original_source/_proof|_proof]]: A positive approximation criterion, exact changing-code transfer and ternary-content pullback identify the missing short-vector estimate.

***

For H in Z_2 and V>=1 define mu_V=V-log2 min{A+B:A>=1,B>=0,AH=B mod2^V}. Then mu_V tends to infinity exactly when H is not a negative rational. If H=-p/r with p,r positive, mu_V<=log2 max(p,r). Along actual guarded centers k>=19, a positive tail form of precision V and margin mu gives log2(Z_0+100)>mu-[K_t log2(3)-M_t]-11. With S_t=sum_(i<t)2^M_i/3^K_i and D_t=3^K_t S_t, imposing D_t A+2^M_t B=0 mod3^K_t permits full ternary cancellation of the pulled form and is bijective with the original lattice aH_0=b mod2^(V+M_t), a>0,b>=S_t a. Odd saturation of a sublattice of the binary form lattice with the same binary index is the full binary lattice; none of these identities asserts a short positive vector for the target code.

**Dependency roles.** [[theory/models_computation/sparse_transport/L5169_closed_pair_return/_index|L5169 supplies the actual return recurrence]], and [[theory/models_computation/sparse_transport/L5172_return_code_seed/_index|L5172 identifies its code series and integer target]]. The approximation and saturation arguments are proved below.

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
