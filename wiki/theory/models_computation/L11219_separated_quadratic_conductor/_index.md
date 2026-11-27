---
name: theory/models_computation/L11219_separated_quadratic_conductor
title: "Actual-source separated-component conductor"
desc: "Separating both exponential components gives exact nonzero source values, with finite minimum-degree and full-price limitations."
tags: []
sources: []
id: L11219
statement: |
  For any binary tape and n>=1,J>=0, use the complete source constants and count E from the proof. The 2n by 2n left block with entries q^(t*j)*rho^(b*j)*r^E_(J+t+j), rows (t,b) with 0<=t<n and b=0,1, is nonsingular. At d=2n, any nonzero polynomial tuple P annihilating these rows identically in Q and with P_(2n)(q) nonzero has, for lambda_j=z^(-j)P_j(q), exact nonzero complete tail valuation 10C(J+n)+38(J+n)+5C(2n)+E_(J+2n)+E_(J+2n-1)-E_(J+n-1)+v2(P_(2n)(q)). The six primitive generators tabulated in the proof have the stated minimal polynomial degrees and complete primitive pairs; no uniform affordable degree or height is claimed.
status: proved
tier: 0
depends_on: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T03:25:17Z
---

# Actual-source separated-component conductor

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11219_separated_quadratic_conductor/_proof|_proof]]: Separating both exponential components gives exact nonzero source values, with finite minimum-degree and full-price limitations.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) states the complete scope and remaining limitations. No independent review is claimed.

**How to verify.** From the repository root run

```sh
uv run --no-sync python -O wiki/research/models_computation/source_arithmetic_tools/mahler/evidence/main.py --part separated_components
```

The finite replay checks retained exact inputs; universal conclusions rest on the mathematical proof.

## Roadmap

The stated result is complete. Uniform actual-source useful height and native transfer remain open in the [[research/models_computation/source_arithmetic_tools/mahler/schur_lifting|coupled source sketch]].
