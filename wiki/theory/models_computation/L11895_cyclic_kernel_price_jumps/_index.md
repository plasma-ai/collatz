---
name: theory/models_computation/L11895_cyclic_kernel_price_jumps
desc: "Primitive cyclic quotients force unbounded completion jumps while the original source bill stays below one."
tags: []
sources: []
id: L11895
statement: |
  For m>=5 and an invertible binary circulant C_p=(p_(i+j mod m)) with period ending10, let w=p^3 with its final10 replaced by01. Its difference-Hankel integer kernel has last sup-norm successive minimum1 at prefix scale(m-1,2m-2), and at least T at scale(m,2m), where T is the least common denominator of (C_p^(-1)e_(m-1))_j-(C_p^(-1)e_(m-1))_0. The image of the last coordinate of the latter kernel is exactly T Z. For p with ones at m-5,m-4,m-2, T^3>(10/7)^m/24. In every ordinary positive integral realization qg_(j+1)=pg_j+e_j with coprime p>q>=2, q^(2m-2) divides the positive difference g_m-g_0, and q^m/||(g_(j+1)-g_j)_(j<2m)||_2<=sqrt(m)q^(2-m)<1. In the9/8 system the actual bill B_(m,2m) is below1. The period0001100010 has exact last minimum11 at(10,20) and1 at(9,18).
status: proved
tier: 0
depends_on: []
created: 2026-10-30T01:53:42Z
updated: 2026-10-30T01:53:42Z
---

# theory/models_computation/L11895_cyclic_kernel_price_jumps

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11895_cyclic_kernel_price_jumps/_proof|_proof]]: Primitive cyclic quotients force unbounded completion jumps while the original source bill stays below one.

***

**Standing.** Author-recorded proof, tier 0. No independent review, E9 exclusion or Collatz boundedness proof is claimed.

For m>=5 and an invertible binary circulant C_p=(p_(i+j mod m)) with period ending10, let w=p^3 with its final10 replaced by01. Its difference-Hankel integer kernel has last sup-norm successive minimum1 at prefix scale(m-1,2m-2), and at least T at scale(m,2m), where T is the least common denominator of (C_p^(-1)e_(m-1))_j-(C_p^(-1)e_(m-1))_0. The image of the last coordinate of the latter kernel is exactly T Z. For p with ones at m-5,m-4,m-2, T^3>(10/7)^m/24. In every ordinary positive integral realization qg_(j+1)=pg_j+e_j with coprime p>q>=2, q^(2m-2) divides the positive difference g_m-g_0, and q^m/||(g_(j+1)-g_j)_(j<2m)||_2<=sqrt(m)q^(2-m)<1. In the9/8 system the actual bill B_(m,2m) is below1. The period0001100010 has exact last minimum11 at(10,20) and1 at(9,18).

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
