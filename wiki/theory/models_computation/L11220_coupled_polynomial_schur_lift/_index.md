---
name: theory/models_computation/L11220_coupled_polynomial_schur_lift
title: "A priced coupled Schur lift at the actual source"
desc: "One actual-source Schur block has automatic polynomial divisibility and an explicit uniform lift norm, denominator and degree price."
tags: []
sources: []
id: L11220
statement: |
  For the actual Thue source, n>=3,d>=2 and odd J=k>=1, eliminate rows 0,2 and columns 0,2 of K_(t,j)(Q)=Q^(tj)*w_(k+t+j) as in the proof. Put M_l=(7*2^(28+5l)-51*3^(15+3l))/5. The normalized determinant F_k=M_k*M_(k+4)*Q^4-M_(k+2)^2 is primitive, its coefficient bit height is 10k+77, and its roots lie outside the unit disk. Every integer-polynomial solution on the free columns of the complete reduced Schur equations has a unique polynomial lift over Q. If its coefficient supremum is H and degree cap D_free, the full lift has coefficient supremum at most 8192*(32/27)^k*H, denominator dividing 2*3^(3d+ceil(d/2)), and degree at most D_free+max(0,2d-4). These prices remain charged; no uniform useful free vector or recursive closure is claimed.
status: proved
tier: 0
depends_on: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T03:25:17Z
---

# A priced coupled Schur lift at the actual source

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11220_coupled_polynomial_schur_lift/_proof|_proof]]: One actual-source Schur block has automatic polynomial divisibility and an explicit uniform lift norm, denominator and degree price.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) states the complete scope and remaining limitations. No independent review is claimed.

**How to verify.** From the repository root run

```sh
uv run --no-sync python -O wiki/research/models_computation/source_arithmetic_tools/mahler/evidence/main.py --part schur_block
```

The finite replay checks retained exact inputs; universal conclusions rest on the mathematical proof.

## Roadmap

The stated result is complete. Uniform actual-source useful height and native transfer remain open in the [[research/models_computation/source_arithmetic_tools/mahler/schur_lifting|coupled source sketch]].
