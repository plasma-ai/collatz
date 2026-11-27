---
name: theory/models_computation/L11903_cheap_informative_filter_reduction
desc: "Removing the uninformative linear factor preserves a cheap binary kernel vector and yields a correctly priced zero horizon."
tags: []
sources: []
id: L11903
statement: |
  Let m>=1, n>=1 be integers, e a binary word of length m+n, delta_t=e_(t+1)-e_t, and Q_(i,j)=delta_(i+j) for 0<=i<m, 0<=j<n. If a nonzero integer polynomial c of degree<n belongs to ker Q, has l1 norm<8^m and c(9/8)=0, then c=(8x-9)q with nonzero q in Z[x], deg q<deg c, l1(q)<=l1(c), and q(E)delta_t=0 for 0<=t<=m. Thus the family of all kernel vectors of l1 norm<=H<8^m contains an informative vector whenever nonzero; an arbitrary selected sublattice need not. On any eternal positive ordinary binary9/8 source g, an informative length-n integer filter with c(E)f_t=0, f_t=g_(t+1)-g_t, satisfies (9/8)^t<=8^n l1(c)/(9g_0). The displayed bound includes the norm term. For fixed g_0 and constants A>1, D>=1, sigma>=0, n=floor(A m), 0<=s<=sigma m and l1(c)<=D^m, the l1-times-maximum bill is eventually affordable if D(9/8)^(A+sigma)<8; no arbitrary-start conclusion is supplied.
status: proved
tier: 0
depends_on: []
created: 2026-10-30T05:31:31Z
updated: 2026-10-30T05:31:31Z
---

# theory/models_computation/L11903_cheap_informative_filter_reduction

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11903_cheap_informative_filter_reduction/_proof|_proof]]: Integral linear-factor division, native divisibility, and the norm term in the zero-state horizon.

***

**Standing.** Author-recorded proof, tier0. The implication does not supply
an eternal native source or exclude one. Its full proof is in
[_proof.md](_proof.md).

The reduction concerns the complete bounded-norm family, or a selected
family explicitly enlarged by factor stripping. It is not a theorem
about an arbitrary LLL basis or its chosen subset. The zero horizon
guarantees a nonzero state, not its subsequent exclusion.

[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/overlap_filters/kernel_completion/source_pricing/modular_lattices/_index|The research owner keeps this normalization inside the unpaid source-priced state construction]].

## How to verify

Read the proof and run from the repository root:

```sh
uv run --no-sync python wiki/research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/overlap_filters/kernel_completion/source_pricing/modular_lattices/evidence/main.py
```

## Roadmap

The stated reduction and price are complete at author standing. A
universal original-source coverage theorem remains open.
