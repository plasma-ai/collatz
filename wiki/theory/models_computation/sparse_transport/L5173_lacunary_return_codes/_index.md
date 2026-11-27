---
name: theory/models_computation/sparse_transport/L5173_lacunary_return_codes
title: "L5173: A necessary cluster bound for rational return seeds"
desc: "The literal run positions transfer the fixed-cluster theorem to closed return codes; subexponential growth alone is not its converse."
tags: []
sources: []
id: L5173
statement: "For k_i>=7 define K_n and M_n as in L5172. If the closed-return seed is rational, then for every fixed integer m>=1, limsup_(n->infinity) M_(n+m)/M_n <= log2(3). In particular, no such rational seed exists when k_(n+1)>=epsilon M_n eventually for some epsilon>0. The fixed-cluster condition implies subexponential growth of M_n, but subexponential growth alone does not imply the condition."
status: proved
tier: 0
depends_on: ["L5169", "L5172", "L823"]
created: 2026-10-27T00:29:33Z
updated: 2026-10-27T00:53:05Z
---

# L5173: A necessary cluster bound for rational return seeds

[[theory/models_computation/sparse_transport/_index|..]]

[[theory/models_computation/sparse_transport/L5173_lacunary_return_codes/_proof|_proof]]: The literal run positions transfer the fixed-cluster theorem to closed return codes; subexponential growth alone is not its converse.

***

For k_i>=7 define K_n and M_n as in L5172. If the closed-return seed is rational, then for every fixed integer m>=1, limsup_(n->infinity) M_(n+m)/M_n <= log2(3). In particular, no such rational seed exists when k_(n+1)>=epsilon M_n eventually for some epsilon>0. The fixed-cluster condition implies subexponential growth of M_n, but subexponential growth alone does not imply the condition.

**Dependency roles.** [[theory/models_computation/sparse_transport/L5169_closed_pair_return/_index|L5169 supplies the literal macro word]], [[theory/models_computation/sparse_transport/L5172_return_code_seed/_index|L5172 identifies its unique seed]], and [[theory/g1_tower/L823_lacunary_run_seed_transcendence/_index|L823 supplies the fixed-cluster necessary condition for rational literal seeds]].

## Standing and verification

The [proof](_proof.md) is author-recorded, tier 0. No independent review
or formal verification is asserted. The mathematical argument and its exact
scope are retained in that proof. Finite checks are supplied by
[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/codes/_index|the return-code evidence]], whose checks do not
establish the universal statements by themselves. From the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/codes/main.py
```

## Roadmap

The stated proposition is proved at author standing. Its use and the
unresolved all-code and occupation estimates are set out in
[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/return_code_arithmetic|the arithmetic of changing return codes]].
No convergence theorem or all-source occupation bound is claimed here.
