---
name: theory/models_computation/L11865_critical_pascal_boundary_system
desc: "A finite-row Pascal system with unit injections at the native boundary speed still attains exponential growth nine eighths."
tags: []
sources: []
id: L11865
statement: |
  Let kappa=3/log2(9/8), and for m>=3 let u_m=ceil(kappa*m).
  Let an array k_(N,m) start at k_(0,0)=1,k_(0,m)=0 for m>0,
  and obey k_(N+1,m)=k_(N,m)+k_(N,m+1)+1_(N=u_m,m>=3).
  Every row has finite support and all injections are unit injections.
  Its bottom B_N=k_(N,0) satisfies limsup_(N->infinity) B_N^(1/N)=9/8.
  The array is not an iterated-rounding native carry array: at N=54,
  column 3 equals 1 while A^3(B_54)=0 for A(k)=floor((k+4)/8).
status: proved
tier: 0
depends_on: []
created: 2026-10-29T10:15:00Z
updated: 2026-10-29T10:25:51Z
---

# theory/models_computation/L11865_critical_pascal_boundary_system

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11865_critical_pascal_boundary_system/_proof|_proof]]: A finite-row Pascal system with unit injections at the native boundary speed still attains exponential growth nine eighths; proof.

***

**Standing.** Author-recorded proof. No independent verification, native
exclusion theorem or proof of Collatz boundedness is asserted.

Finite support, unit carries and the stated boundary speed alone give no
strict growth loss. The nonlinear native row and bottom guard are not retained
by this comparison system.

The argument is in [_proof.md](_proof.md). Its finite witnesses and checks
belong to the [[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/evidence/_index|integer-source evidence owner]].
The analytic proof, rather than a finite sample, supports any infinite or
almost-sure conclusion.

## How to verify

Read the statement and proof, then from the repository root run:

```sh
uv run --no-sync python wiki/research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/evidence/main.py
```

The evidence page identifies the exact finite coverage and limitations.

## Roadmap

The stated result has an author-recorded proof. Independent review remains
outstanding. Its use in the [[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/positive_filters|positive-filter route]]
does not discharge original-integer coverage or the full boundedness consumer.
