---
name: theory/models_computation/L13109_source_bounded_polynomial_comparisons
desc: "Guarded signed and affine native comparisons have explicit odd denominators and finite scales at the unchanged original source."
tags: []
sources: []
id: L13109
statement: |
  Put r=9/8. Let g and a be positive ordinary native paths,
  8g_(t+1)=9g_t+e_t and 8a_(t+1)=9a_t+eta_t, with binary digits,
  g_0=G and 0<a_0=A<G. For j>=1 and s>=0, assuming every used
  endpoint exists, the identity g_s=A+a_j implies r^j<G and
  r^s<1+r^j<G+1; g_s=A-a_j+a_(2j) implies s<2j and
  r^j<2(G+2); g_s=A+a_j+a_(2j)+1 implies r^j<3G and
  r^s<1+r^j+r^(2j)<1+3G+9G^2. The constructions
  g_t=a_t-a_(t+j)+a_(t+2j) and
  g_t=a_t+a_(t+j)+a_(t+2j)+1 have respective digit rules
  e_t=eta_t-eta_(t+j)+eta_(t+2j) and
  e_t=eta_t+eta_(t+j)+eta_(t+2j)-1 are binary respectively when
  each output residue class modulo j has no isolated bit and no
  all-equal triple. These constructions admit carries
  a_t=(u g_t+c_t)/v with u=8^(2j), respective odd denominators
  v=8^(2j)-8^j9^j+9^(2j) and v=8^(2j)+8^j9^j+9^(2j), and
  carry bounds -(v-u)<=c_t<=0 and -(v-2u)<=c_t<=-u.
  Retaining the full output window, the residue v|u g_0+c_0,
  and a positive integral entrance propagates every output guard.
  No coverage of all positive eternal originals is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-30T11:04:53Z
updated: 2026-10-30T11:04:53Z
---

# theory/models_computation/L13109_source_bounded_polynomial_comparisons

[[theory/models_computation/_index|..]]

[[theory/models_computation/L13109_source_bounded_polynomial_comparisons/_proof|_proof]]: Full author proof retaining original sources, native guards and the stated scope.

***

**Standing.** Author-recorded proof, tier 0. No independent review or
Lean verification is claimed. The [proof](_proof.md) establishes the stated
finite and conditional bounds, not E9 or Collatz boundedness.

[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/source_qualified_bounds/_index|The source-qualified research owner explains the remaining coverage and continuation gaps]].
[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/source_qualified_bounds/evidence/_index|The exact evidence checks the native witnesses, parameter bounds and controls]].

## How to verify

Read the statement and proof, then run from the repository root:

```sh
uv run --no-sync python wiki/research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/source_qualified_bounds/evidence/main.py
```

## Roadmap

The stated bounds are proved at author scope. Universal source coverage,
complete native termination and the separate DEPTH/FAST bridge remain open.
