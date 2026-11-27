---
name: theory/models_computation/L11894_native_newton_budget_transport
desc: "Exact Newton mismatch transport and a complete dyadic guard register."
tags: []
sources: []
id: L11894
statement: |
  For a positive integer binary native path 8g_(j+1)=9g_j+e_j, put f_j=g_(j+1)-g_j, a_k=Delta^k f_0, W_k=sum_(j=0)^k[8(x-1)]^j, L_k=(16^(k+1)+(-1)^k-17)/34, and D_k the mismatch cost against the negative-coefficient indicator of W_k. With k+2 valid digits, D_(k+1)=L_(k+1)+e_0+8(D_k(e_1,...,e_(k+1))-D_k(e_0,...,e_k)). For k+1 valid digits the next digit exists exactly when (-a_k-sum_(j=0)^k(-1)^(k+1-j)binom(k+1,j)e_j) mod8 is0 or1, and equals that residue. For L=2^s, s>=3, (x-1)^L=1+4x^(L/4)+6x^(L/2)+4x^(3L/4)+x^L mod8. At L16, every four-tap bit pattern and every residue a_15 mod8 is realized by a positive original with a_15<0; exactly32 of these128 constructed signatures continue one further digit.
status: proved
tier: 0
depends_on: [L11887]
created: 2026-10-30T01:53:42Z
updated: 2026-10-30T01:53:42Z
---

# theory/models_computation/L11894_native_newton_budget_transport

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11894_native_newton_budget_transport/_proof|_proof]]: Exact Newton mismatch transport and a complete dyadic guard register.

***

**Standing.** Author-recorded proof, tier 0. No independent review, E9 exclusion or Collatz boundedness proof is claimed.

For a positive integer binary native path 8g_(j+1)=9g_j+e_j, put f_j=g_(j+1)-g_j, a_k=Delta^k f_0, W_k=sum_(j=0)^k[8(x-1)]^j, L_k=(16^(k+1)+(-1)^k-17)/34, and D_k the mismatch cost against the negative-coefficient indicator of W_k. With k+2 valid digits, D_(k+1)=L_(k+1)+e_0+8(D_k(e_1,...,e_(k+1))-D_k(e_0,...,e_k)). For k+1 valid digits the next digit exists exactly when (-a_k-sum_(j=0)^k(-1)^(k+1-j)binom(k+1,j)e_j) mod8 is0 or1, and equals that residue. For L=2^s, s>=3, (x-1)^L=1+4x^(L/4)+6x^(L/2)+4x^(3L/4)+x^L mod8. At L16, every four-tap bit pattern and every residue a_15 mod8 is realized by a positive original with a_15<0; exactly32 of these128 constructed signatures continue one further digit.

The argument is in [_proof.md](_proof.md).

[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/overlap_filters/kernel_completion/source_pricing/primitive_quotients/_index|The research owner states the full conditional consumer, scope limits and unresolved source-price supplier]].

**Dependency roles.** [[theory/models_computation/L11887_newton_source_defect_budget/_index|L11887 supplies the original-source mismatch identity]].

## How to verify

Read the argument and run from the repository root:

```sh
uv run --no-sync python wiki/research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/overlap_filters/kernel_completion/source_pricing/primitive_quotients/evidence/main.py
```

The evidence index states the exact finite coverage; it does not prove the open universal supplier.

## Roadmap

The stated result is complete at author standing. The universal source-qualified supplier and the separate arbitrary-endpoint DEPTH and matching FAST inputs remain open.
