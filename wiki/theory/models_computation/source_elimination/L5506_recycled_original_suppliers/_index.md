---
name: theory/models_computation/source_elimination/L5506_recycled_original_suppliers
desc: "Native cycle prefixes give two uniform original-source comparison families with constant additional precision."
tags: []
sources: []
id: L5506
statement: "Use L5501's original clock-64 family: H=3r,r>=24, positive odd v', 3^7*2845774708859980+3^40*j=2^(H+9)*v'+295 with j>=0, n=2^36*(805175+3*2^19*j)-5, and R=rho(n)=n+1. For (D,A,k,B,L0,t0) equal to (17,919,5,159,51,46), (17,919,5,299,51,46), or (217,13103,8,19115,75,67), put beta=A/(D*3^(2r+6)), L=v2(v'-beta), M=H+L-k, and m=D*2^(H-k)*v'-B. If L>=L0 then m is positive odd with rho(m)<R, every source rank through clock64+M is at least R, and T^(64+t)(n)<=T^t(m) for H+t0<=t<=M. The signed occupation boundary at such a t is delta_n-delta_m-delta_(T^(64+t)n)+delta_(T^t m), with cost at most (64+2t)*4/R^2; this statement asserts finite comparisons, not absorption."
status: proved
tier: 0
depends_on: [L5501]
created: 2026-10-27T20:30:00Z
updated: 2026-10-27T20:38:33Z
---

# theory/models_computation/source_elimination/L5506_recycled_original_suppliers

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L5506_recycled_original_suppliers/_proof|_proof]]: An exact defect identity, short integer heads and complete guarded positive-source comparisons.

[[theory/models_computation/source_elimination/L5506_recycled_original_suppliers/evidence/_index|evidence/]]: Exact original lifts, defect-head compilation, high-growth mergers and positive control cycles.

***

The [proof](_proof.md) uses an integer-head defect state whose residual
rational suffix is independent of r. Its head can often be compressed
without changing the final clock costs. The [evidence](evidence/_index.md)
checks complete original labels, all intermediate ranks and signed flux.
Standing is author-recorded only.

**Dependency role.** [[theory/models_computation/source_elimination/L5501_complementary_phase_macro/_index|L5501 supplies the original equation, native clock-64 interface and unpaid initial phase]].
This construction does not require contraction inside the chosen companion.

## Roadmap

Both comparison families are proved on their exact guards. The
[[research/models_computation/recursive_source_guards/_recycled_compilers|general suffix selector and advancing-checkpoint construction]]
remain open. [[theory/models_computation/source_elimination/L5507_fixed_original_shadow_precision/_index|L5507 bounds all such certified horizons at one fixed interface]].
