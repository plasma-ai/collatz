---
name: theory/models_computation/L9251_ternary_capture_capacity
title: "Ternary capacity of finite capture catalogues"
desc: "An exact prefix-weight bound excludes universal normalized capture by any finite catalogue of fixed literal words."
tags: []
sources: []
id: "L9251"
statement: "Let S(x)=(3x+1)/2 for odd x, 3x/4 for x=0 mod4, and (x-2)/4 for x=2 mod4, with guarded inverse letters P(x)=4x+2, U(x)=4x/3, V(x)=(2x-1)/3. Put B=-15+81Z_3. For each integer v>=2 whose first S path from -v-1 to -3 has even ternary count a and binary count b, put d=2b-3a, K=2^(d/2), D=3K-v-1. The union in B of all guard cylinders of all inverse words W for which n -> W(Kn+D) has affine slope below one has relative Haar measure less than 3/10. Restricting to v=2 gives a bound below 1/20. Consequently no finite catalogue of fixed literal forward/inverse word pairs gives an ordinary donor 0<=m<n for every n=12*8^(2^h-1)-3 with positive even h; every such catalogue misses infinitely many h. This does not exclude capture by words whose lengths depend without bound on h, or capture after the growing packet."
status: "proved"
tier: 0
depends_on: []
created: 2026-10-28T13:12:00Z
updated: 2026-10-28T13:27:10Z
---

# Ternary capacity of finite capture catalogues

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9251_ternary_capture_capacity/_proof|_proof]]: Prefix-free word weights, a finite ternary transfer calculation, and a geometric bound for all negative-shadow heads.

[[theory/models_computation/L9251_ternary_capture_capacity/evidence/_index|evidence/]]: Exact four-digit transfer weights and exhaustive first-hit shadows through v=6650.

***

The estimate includes all finite negative-shadow heads. Three finite rational
inequalities and a geometric tail control the infinite sum. It does not infer
failure of actual integer capture from a measure bound on a countable family.

**Standing.** Author-recorded proof, tier 0, with exact finite computation.
No independent review, formal verification or keystone classification is claimed.

## How to verify

Read [_proof.md](_proof.md), then run:

```sh
uv run --no-sync python wiki/theory/models_computation/L9251_ternary_capture_capacity/evidence/main.py
```

The [[research/cofactor_approximation/ternary_capacity|research account]]
explains which capture supplier is excluded and why later actual tails remain
a separate route.

## Roadmap

The finite-catalogue obstruction is complete at author scope. Universal capture
still needs an arithmetic selection among unbounded words or a meeting after
the growing original packet, with the original price retained throughout.
