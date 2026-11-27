---
name: theory/models_computation/L11896_paired_column_kernel_repair
desc: "One internal bit change supplies a complete native kernel family of height at most eight."
tags: []
sources: []
id: L11896
statement: |
  For m>=4, any binary period p of length m ending10, and0<=a<=m-4, form e from p^3 by changing its final10 to01 and also flipping e_(m+a). Let Q be its m-by-2m difference-Hankel matrix and write Q=[A,B], R=B-A. Then |det R|=2, ||R^(-1)A||_(entrywise infinity)<=3, and the columns of [det(R)I+adj(R)A; -adj(R)A] form m independent integer kernel vectors of height at most8. Thus they span the complete rational kernel. No saturation or occurrence on every actual source is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-30T01:53:42Z
updated: 2026-10-30T01:53:42Z
---

# theory/models_computation/L11896_paired_column_kernel_repair

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11896_paired_column_kernel_repair/_proof|_proof]]: One internal bit change supplies a complete native kernel family of height at most eight.

***

**Standing.** Author-recorded proof, tier 0. No independent review, E9 exclusion or Collatz boundedness proof is claimed.

For m>=4, any binary period p of length m ending10, and0<=a<=m-4, form e from p^3 by changing its final10 to01 and also flipping e_(m+a). Let Q be its m-by-2m difference-Hankel matrix and write Q=[A,B], R=B-A. Then |det R|=2, ||R^(-1)A||_(entrywise infinity)<=3, and the columns of [det(R)I+adj(R)A; -adj(R)A] form m independent integer kernel vectors of height at most8. Thus they span the complete rational kernel. No saturation or occurrence on every actual source is asserted.

The argument is in [_proof.md](_proof.md).

[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/overlap_filters/kernel_completion/source_pricing/primitive_quotients/_index|The research owner states the full conditional consumer, scope limits and unresolved source-price supplier]].

## How to verify

Read the argument and run from the repository root:

```sh
uv run --no-sync python wiki/research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/overlap_filters/kernel_completion/source_pricing/primitive_quotients/evidence/main.py
```

The evidence index states the exact finite coverage; it does not prove the open universal supplier.

## Roadmap

The stated result is complete at author standing. The universal source-qualified supplier and the separate arbitrary-endpoint DEPTH and matching FAST inputs remain open.
