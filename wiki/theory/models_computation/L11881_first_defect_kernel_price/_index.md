---
name: theory/models_computation/L11881_first_defect_kernel_price
desc: "First-defect kernels are complete, but their coarse height bill is unaffordable on actual integer windows."
tags: []
sources: []
id: L11881
statement: |
  For m>=2, p>=1, n=m+p and N=2m+p binary digits, let Q_(i,j)=e_(i+j+1)-e_(i+j). Let c in Z[x] have degree p, with z_i=c(E)(e_(i+1)-e_i) zero for i<m-1 and d=z_(m-1)!=0. Put D=|d|, L=||c||_1, M=||(x-1)c||_1/2. If C contains the m shifts of c and J the first p coordinate vectors, U=QC has |det U|=D^m and K=(det U)J-C adj(U)QJ spans ker(Q) over Q. Its height is at most F=D^m+L(D+M)^(m-1). On every positive integer native realization 8g_(i+1)=9g_i+e_i of the entire word, F>=8^m/[(r^n-1)(g_0+1)+2n] for m>=4, r=9/8. This last bound is not asserted for the actual or saturated kernel height.
status: proved
tier: 0
depends_on: [L11873]
created: 2026-10-29T20:02:55Z
updated: 2026-10-29T20:02:55Z
---

# theory/models_computation/L11881_first_defect_kernel_price

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11881_first_defect_kernel_price/_proof|_proof]]: First-defect kernels are complete, but their coarse height bill is unaffordable on actual integer windows.

***

**Standing.** Author-recorded proof, tier 0. No independent review, infinite native exclusion or Collatz boundedness proof is claimed. Read the complete [_proof.md](_proof.md).

**Dependency roles.** [[theory/models_computation/L11873_overlap_native_filter_family/_index|L11873 supplies the original-source entrance divisibility and signed affordability bound]].

[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/overlap_filters/kernel_completion/source_pricing/_index|The source-pricing research owner supplies the exact tests, controls and unpaid universal supplier]].

## How to verify

Read the proof and run the research owner's evidence entry point. It checks the stated finite fixtures, not a universal supplier.

## Roadmap

The stated result is complete at author standing. The source-sensitive certificate supplier remains open.
