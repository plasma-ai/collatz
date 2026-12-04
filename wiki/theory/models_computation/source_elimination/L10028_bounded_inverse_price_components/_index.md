---
name: theory/models_computation/source_elimination/L10028_bounded_inverse_price_components
desc: "Complete finite inverse components with full ternary units and exact unchanged-original price bounds."
tags: []
sources: []
id: "L10028"
statement: "For the prescribed j>=0 family A=121033243190+125524238436*j, N=3(A-2)/2, n=(2^(N+36)+17*2^30)/3^23-5, R=n+1, consider native inverse paths from shifted root H0=2^(N+2)-4 or T^27(n)+1, with every shifted value at most B*R. No path from H0 reaches a canonical price Q<R when (B,g) is (32,10),(64,12),(128,18), or (256,20) and j=0 modulo 3^g. Likewise no path from T^27(n)+1 reaches Q<R when B=32 and j=0 modulo 3^10. These conclusions have no imposed odd-count cap. The retained finite trees have respectively 288,486,890,1707,248 nodes and maximum denominator exponents 33,35,41,43,33 in W=(a*2^N+b)/3^p; their canonical endpoint counts are 81,141,261,497,71, and the original price R itself occurs in each. A sixth closed component, from T^6(n)+1 with B=32 and j=25 modulo 3^23, has 288 nodes, maximum p=46 and exactly one strictly cheaper canonical endpoint as an inverse word, with W=(2^42*2^N-24438713536432)/3^27 and inverse word 010011101111."
status: "proved"
tier: 0
depends_on: ["L5511", "L10026"]
created: "2026-10-29T05:20:00Z"
updated: 2026-10-29T05:40:41Z
---

# theory/models_computation/source_elimination/L10028_bounded_inverse_price_components

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L10028_bounded_inverse_price_components/_proof|_proof]]: Complete finite inverse components with full ternary units and exact unchanged-original price bounds.

***

For the prescribed j>=0 family A=121033243190+125524238436*j, N=3(A-2)/2, n=(2^(N+36)+17*2^30)/3^23-5, R=n+1, consider native inverse paths from shifted root H0=2^(N+2)-4 or T^27(n)+1, with every shifted value at most B*R. No path from H0 reaches a canonical price Q<R when (B,g) is (32,10),(64,12),(128,18), or (256,20) and j=0 modulo 3^g. Likewise no path from T^27(n)+1 reaches Q<R when B=32 and j=0 modulo 3^10. These conclusions have no imposed odd-count cap. The retained finite trees have respectively 288,486,890,1707,248 nodes and maximum denominator exponents 33,35,41,43,33 in W=(a*2^N+b)/3^p; their canonical endpoint counts are 81,141,261,497,71, and the original price R itself occurs in each. A sixth closed component, from T^6(n)+1 with B=32 and j=25 modulo 3^23, has 288 nodes, maximum p=46 and exactly one strictly cheaper canonical endpoint as an inverse word, with W=(2^42*2^N-24438713536432)/3^27 and inverse word 010011101111.

The [proof](_proof.md) is author-recorded,
tier 0. There is no independent adversarial verification. Only the specified roots, peak regions and residue classes are exhausted.

**Dependency roles.** [[theory/models_computation/source_elimination/L5511_terminal_companion_switch/_index|L5511 supplies the native originals and roots]]; [[theory/models_computation/source_elimination/L10026_early_ternary_donation/_index|L10026 supplies the direct interpretation of the paying component]].

## How to verify

Read the argument and run from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/recursive_source_guards/changing_centers/continuation/coupling/entrance_bank/full_carry/evidence/main.py
```

The [[research/models_computation/recursive_source_guards/changing_centers/continuation/coupling/entrance_bank/full_carry/evidence/_index|shared exact evidence]] states the finite domains,
required inputs and the distinction between computation and uniform proof.

## Roadmap

The stated claim is proved at author-recorded standing.
[[research/models_computation/recursive_source_guards/changing_centers/continuation/coupling/entrance_bank/full_carry/_index|Pointwise original-priced selection]] remains open.
