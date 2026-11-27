---
name: theory/models_computation/L11905_periodic_modular_source_price
desc: "Periodic native numerators and modular filter mass charge every l1-times-maximum bill in a near-period register family."
tags: []
sources: []
id: L11905
statement: |
  Let d,h,m,n be positive integers, p=2^d-1, D_h=sum_(j=1)^min(3h,d) binomial(d,j)<=m<n<p, and e any phase of a maximal binary register of degree d. Let g_0 be one positive ordinary source following its first m+n digits under8g_(t+1)=9g_t+e_t, and F=max_(j<n)(g_(j+1)-g_j). Every nonzero c in the m-by-n digit-difference integer kernel satisfies l1(c)F/8^m >=8^h[9^(n-1)/(9^p-8^p)-(9/8)^(n-1)/8^(m+1)]. In the family d=6h+1, m=2^(6h)-1, n=2m=p-1, the ratio is strictly greater than8^h/162, hence greater than one for every h>=3. Thus no nonzero vector in that family's kernel meets the strict l1-times-maximum affordability bill on any positive ordinary original. This statement does not bound every vector's exact weighted bill or its sup-norm-times-sum bill, and gives no universal source coverage.
status: proved
tier: 0
depends_on: [L11901]
created: 2026-10-30T05:31:31Z
updated: 2026-10-30T05:31:31Z
---

# theory/models_computation/L11905_periodic_modular_source_price

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11905_periodic_modular_source_price/_proof|_proof]]: Exact periodic affine transport and the near-period modulus-mass price, with its norm model preserved.

***

**Standing.** Author-recorded proof, tier0. The exact unchanged-source
numerator and scope of the bill are proved in [_proof.md](_proof.md).

**Dependency roles.** [[theory/models_computation/L11901_binary_modular_kernel_obstructions/_index|L11901 supplies the lattice-wide boundary-mass lower bound8^h]].

[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/overlap_filters/kernel_completion/source_pricing/modular_lattices/_index|The research owner distinguishes this envelope from the positive-filter and signed-source charges]].

## How to verify

Read the proof and run from the repository root:

```sh
uv run --no-sync python wiki/research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/overlap_filters/kernel_completion/source_pricing/modular_lattices/evidence/main.py
```

## Roadmap

The specified family and bill are complete at author standing. Widths
far below the period and arbitrary native-word coverage remain open.
