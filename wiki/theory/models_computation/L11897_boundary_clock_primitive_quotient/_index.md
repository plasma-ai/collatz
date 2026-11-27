---
name: theory/models_computation/L11897_boundary_clock_primitive_quotient
desc: "A boundary defect prices the last kernel coordinate by an exact finite polynomial quotient."
tags: []
sources: []
id: L11897
statement: |
  Let e^0 be a binary word of length3m with penultimate digit0, m>=2. Suppose a monic degree m-1 polynomial P with its two leading coefficients1 annihilates every available shift of its digit differences, and their leading(m-1)-square Hankel matrix H is nonsingular. Flip the penultimate digit to1 and let Q be the resulting m-by-2m difference-Hankel matrix. Then every integer kernel vector has penultimate coordinate0 and its last-coordinate image is T Z, where T is the least denominator of H^(-1)e_(m-2). The m-1 vectors P,xP,...,x^(m-2)P and the explicit vector in the proof form an integer basis. For the binary clock construction e^0_(j+ell)-e^0_j=[x^j]x^a/prod_i(1-x^b_i), initial period polynomial p, ell>=2, s>=1, b_i>=2, 0<=a<sum_i b_i, and m=ell+sum_i b_i, the monic P=(-1)^s S_ell prod_i(1-x^b_i) and coprimality of S_ell with h=p prod_i(1-x^b_i)+x^a imply the hypotheses. In that case T is the exponent of Z[x]/(S_ell,h), equivalently the least denominator of h^(-1) mod S_ell. Binarity and the zero penultimate digit are required, not inferred from the generating function.
status: proved
tier: 0
depends_on: []
created: 2026-10-30T01:53:42Z
updated: 2026-10-30T01:53:42Z
---

# theory/models_computation/L11897_boundary_clock_primitive_quotient

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11897_boundary_clock_primitive_quotient/_proof|_proof]]: A boundary defect prices the last kernel coordinate by an exact finite polynomial quotient.

***

**Standing.** Author-recorded proof, tier 0. No independent review, E9 exclusion or Collatz boundedness proof is claimed.

Let e^0 be a binary word of length3m with penultimate digit0, m>=2. Suppose a monic degree m-1 polynomial P with its two leading coefficients1 annihilates every available shift of its digit differences, and their leading(m-1)-square Hankel matrix H is nonsingular. Flip the penultimate digit to1 and let Q be the resulting m-by-2m difference-Hankel matrix. Then every integer kernel vector has penultimate coordinate0 and its last-coordinate image is T Z, where T is the least denominator of H^(-1)e_(m-2). The m-1 vectors P,xP,...,x^(m-2)P and the explicit vector in the proof form an integer basis. For the binary clock construction e^0_(j+ell)-e^0_j=[x^j]x^a/prod_i(1-x^b_i), initial period polynomial p, ell>=2, s>=1, b_i>=2, 0<=a<sum_i b_i, and m=ell+sum_i b_i, the monic P=(-1)^s S_ell prod_i(1-x^b_i) and coprimality of S_ell with h=p prod_i(1-x^b_i)+x^a imply the hypotheses. In that case T is the exponent of Z[x]/(S_ell,h), equivalently the least denominator of h^(-1) mod S_ell. Binarity and the zero penultimate digit are required, not inferred from the generating function.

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
