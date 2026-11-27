---
name: theory/models_computation/L11218_quadratic_toeplitz_shift
title: "Complete source-pair shift identity"
desc: "A width-increasing q-shift preserves the exact source pair up to a scalar on the row-zero kernel."
tags: []
sources: []
id: L11218
statement: |
  With the complete source and R_t,U,V,Lambda defined in the proof, let lambda have coordinates 0 through d, and define (S lambda)_0=0 and (S lambda)_j=kappa*q^(j-1)*lambda_(j-1) for 1<=j<=d+1. Then R_t(S lambda)=kappa*q^t R_(t+1)(lambda), U(S lambda)=kappa*q^(-J)U(lambda), V(S lambda)=kappa*q^(-J)[V(lambda)+q^C(J)R_0(lambda)], and Lambda(S lambda)=kappa*q^(-J)[Lambda(lambda)-q^C(J)R_0(lambda)]. In particular R_0(lambda)=0 makes the full source pair proportional; shifted copies do not supply independent pair directions.
status: proved
tier: 0
depends_on: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T03:25:17Z
---

# Complete source-pair shift identity

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11218_quadratic_toeplitz_shift/_proof|_proof]]: A width-increasing q-shift preserves the exact source pair up to a scalar on the row-zero kernel.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) states the complete scope and remaining limitations. No independent review is claimed.

**How to verify.** From the repository root run

```sh
uv run --no-sync python -O wiki/research/models_computation/source_arithmetic_tools/mahler/evidence/main.py --part recurrent_sources
```

The finite replay checks retained exact inputs; universal conclusions rest on the mathematical proof.

## Roadmap

The stated result is complete. Uniform actual-source useful height and native transfer remain open in the [[research/models_computation/source_arithmetic_tools/mahler/schur_lifting|coupled source sketch]].
