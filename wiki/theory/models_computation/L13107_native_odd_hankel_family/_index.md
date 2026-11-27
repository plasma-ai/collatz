---
name: theory/models_computation/L13107_native_odd_hankel_family
desc: "Every Hankel order has a positive native binary prefix whose increment determinant is odd."
tags: []
sources: []
id: L13107
statement: |
  For every integer n>=1, let e be the length-2n binary word 0^n1^n.
  Let g_0 be the least positive representative of
  -9^(-2n) sum_(j=0)^(2n-1) e_j 9^(2n-1-j)8^j modulo 8^(2n).
  The recurrence 8g_(j+1)=9g_j+e_j gives positive ordinary integers
  through j=2n. For f_j=g_(j+1)-g_j, the n-by-n Hankel determinant
  det(f_(i+j))_(0<=i,j<n) is odd. Thus no positive valuation lower bound
  valid at every positive native finite prefix and every order is possible.
  The sources vary with n; this does not refute an eventual selected-order
  bound on one fixed infinite positive source.
status: proved
tier: 0
depends_on: []
created: 2026-10-30T08:05:35Z
updated: 2026-10-30T08:05:35Z
---

# theory/models_computation/L13107_native_odd_hankel_family

[[theory/models_computation/_index|..]]

[[theory/models_computation/L13107_native_odd_hankel_family/_proof|_proof]]: A native cylinder for 0^n1^n makes the increment Hankel matrix antidiagonal modulo two.

***

**Standing.** Author-recorded proof, tier 0. No independent verification or
Lean proof is claimed. The [proof](_proof.md) constructs the ordinary source
and identifies the determinant modulo two.

The [[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/affine_comparisons/_index|source-comparison sketch explains why the raw determinant bonus fails while source-qualified estimates remain open]].
Its [[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/affine_comparisons/evidence/_index|exact evidence replays the native guards and determinants at orders 1 through 32]].

## Roadmap

The stated counterfamily is complete at author standing. A degree, height
and valuation estimate on selected orders of one actual infinite original
remains an open input to the analytic alternative.
