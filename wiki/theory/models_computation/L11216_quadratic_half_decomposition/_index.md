---
name: theory/models_computation/L11216_quadratic_half_decomposition
title: "Exact halves of the complete quadratic source"
desc: "The complete quadratic source splits into a tape-free part and a precisely retained automatic correction."
tags: []
sources: []
id: L11216
statement: |
  For the complete source with the constants and inclusive Thue count in the proof, let Q0=q^4, P_Q0(Y)=sum_m Q0^C(m)Y^m, T_Q0(Y)=sum_m epsilon_m Q0^C(m)Y^m and y_i=q*r*z_i^2. Then S=sum_(i=0,1)c_i[P_Q0(y_i)+r*z_i*P_Q0(q^2*y_i)]-(1/3)sum_(i=0,1)c_i*T_Q0(y_i). Formally T_Q(Y)=T_(Q^4)(Q*Y^2)-Y*T_(Q^4)(Q^3*Y^2)+Y*P_(Q^4)(Q^3*Y^2). Both identities retain every source term and hold at the stated convergent dyadic values; no finite closure or value irrationality is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T03:25:17Z
---

# Exact halves of the complete quadratic source

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11216_quadratic_half_decomposition/_proof|_proof]]: The complete quadratic source splits into a tape-free part and a precisely retained automatic correction.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) states the complete scope and remaining limitations. No independent review is claimed.

**How to verify.** From the repository root run

```sh
uv run --no-sync python -O wiki/research/models_computation/source_arithmetic_tools/mahler/evidence/main.py --part recurrent_sources
```

The finite replay checks retained exact inputs; universal conclusions rest on the mathematical proof.

## Roadmap

The stated result is complete. Uniform actual-source useful height and native transfer remain open in the [[research/models_computation/source_arithmetic_tools/mahler/schur_lifting|coupled source sketch]].
