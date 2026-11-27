---
name: theory/models_computation/L11902_register_source_charges
desc: "Height-one autocorrelation filters and a signed dilation filter give exact lower bounds for the unchanged positive native source."
tags: []
sources: []
id: L11902
statement: |
  For every phase e of a degree-d maximal binary shift-register word, d>=2, with p=2^d-1, n=p-1 and 1<=m with p-m-1>d, its difference-Hankel kernel has a nonzero vector c in{0,1}^n of weight(p+1)/2. Every positive integer source following its first m+n digits under8g_(t+1)=9g_t+e_t satisfies sum c_j(g_(j+1)-g_j)>=8^m and g_n-g_0>=8^m. If A_c=sum c_j9^j8^(n-1-j) and B_c is the exact signed digit correction defined in the proof, then g_0>=ceil((8^(m+n)-B_c)/A_c). Separately, for the degree-12 phase and signed filter c in register_certificate.json, the base affine coefficients A_c,B_c are both positive. Repeating every digit L times, every positive ordinary source following894L digits satisfies, for L>=58, g_0+1>=8^(298L+1)/(sum_(j=0)^594 |c_j|(9/8)^(Lj)) >=(8/2519)(8^298/(9/8)^594)^L. These bounds retain the original source and all native guards; they do not give universal native-word coverage or L529.
status: proved
tier: 0
depends_on: [L11901]
created: 2026-10-30T04:59:36Z
updated: 2026-10-30T04:59:36Z
---

# theory/models_computation/L11902_register_source_charges

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11902_register_source_charges/_proof|_proof]]: Exact native divisibility, autocorrelation positivity and dilation dominance without changing the original endpoint.

***

**Standing.** Author-recorded proof, tier 0. No independent review or
universal source-exclusion theorem is claimed.

The two explicit families and their prices are proved in
[_proof.md](_proof.md). The first bound charges the displayed positive
filter with its exact weights and every crude sup-norm envelope. It is
not a lower bound for every other vector's exact weighted cost.

**Dependency roles.** [[theory/models_computation/L11901_binary_modular_kernel_obstructions/_index|L11901 supplies the maximal-register autocorrelation, the specified strict-dual word, and its exact dilated kernel identity]].

[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/overlap_filters/kernel_completion/source_pricing/modular_lattices/_index|The research owner keeps these complementary charges separate from the open source-qualified supplier]].

## How to verify

Read the proof and, from the repository root, run:

```sh
uv run --no-sync python wiki/research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/overlap_filters/kernel_completion/source_pricing/modular_lattices/evidence/main.py
```

The checker retains the exact signed filter, original cylinders, boundary
control for the run-length hypothesis, and full-digit positive controls.

## Roadmap

The stated family charges are complete at author standing. A uniform
source-qualified cost and occurrence or complementary-charge theorem,
arbitrary-endpoint DEPTH, and matching FAST remain open.
