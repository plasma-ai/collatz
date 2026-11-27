---
name: theory/models_computation/L11217_recurrent_quadratic_products
title: "Fully paid recurrent quadratic calibrations"
desc: "Explicit product residuals prove irrationality for three changed recurrent sources while retaining all primitive prices."
tags: []
sources: []
id: L11217
statement: |
  With q=2^10/3^8, r=2/3, z=2^38/3^27, rho=32/27, c0=-51/5 and c1=(56/5)rho^5, each of the three dyadic values sum_k q^C(k)h_k is irrational, where h_k is c0*z^k, z^k*(c0+c1*rho^k), or c0*r^floor((k+1)/2)*z^k. For the second and third sources, the proof constructs polynomial relations at d=2n, D=n(n-1), J=floor(7n/4), whose complete primitive source-pair margin is at least [1645/16-(257/4)log2(3)]n^2-O(n+log(n+1)), with leading coefficient greater than 625/656. The double product has two Newton minima; its exact factored residual supplies nonvanishing. No actual Thue-source or native-orbit conclusion is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T03:25:17Z
---

# Fully paid recurrent quadratic calibrations

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11217_recurrent_quadratic_products/_proof|_proof]]: Explicit product residuals prove irrationality for three changed recurrent sources while retaining all primitive prices.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) states the complete scope and remaining limitations. No independent review is claimed.

**How to verify.** From the repository root run

```sh
uv run --no-sync python -O wiki/research/models_computation/source_arithmetic_tools/mahler/evidence/main.py --part recurrent_sources
```

The finite replay checks retained exact inputs; universal conclusions rest on the mathematical proof.

## Roadmap

The stated result is complete. Uniform actual-source useful height and native transfer remain open in the [[research/models_computation/source_arithmetic_tools/mahler/schur_lifting|coupled source sketch]].
