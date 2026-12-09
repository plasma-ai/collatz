---
name: theory/g1_tower/L3977_clean_recurrence_cyclotomic_content
desc: A finite exponential forcing gives a coefficientwise cyclotomic divisor for complete-head Gaussian Hankel polynomials.
tags: []
sources: []
id: L3977
statement: |
  Let Q and X be indeterminates, let v_c be a polynomial over a
  characteristic-zero field in Q and X, and suppose
  v_(n+1)=Q^n(v_n-sum_(u=1)^s d_u a_u^n) on the indices used,
  with fixed nonzero a_u. For D_N=det(v_(c+i+j))_(i,j<N), every
  coefficient in X is divisible by
  product_(d>=1) Phi_d(Q)^max(0,N-(s+1)d).
  Here Phi_d is the d-th cyclotomic polynomial. The original head
  v_c can be arbitrary; no recurrence before c is assumed. For
  s=2 the divisor degree is at least N^3/576-O(N^2). At
  Q=3^8/2^10 its homogeneous integer value is odd and has
  absolute value at least 5537 to that degree.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T21:03:33Z
updated: 2026-12-09T08:08:24Z
---

# theory/g1_tower/L3977_clean_recurrence_cyclotomic_content

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3977_clean_recurrence_cyclotomic_content/_proof|_proof]]: Periodic transfer matrices at roots of unity, determinant multiplicity, and an elementary cubic degree bound.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is an
elementary rank and divisibility argument. No independent verification
is claimed. Its finite-forcing hypothesis is essential; arbitrary
binary defects are not finite exponential forcing.

The [shared exact evidence](../L3978_dyadic_defect_source_irrationality/evidence/_index.md)
checks the divisor on complete polynomials with the actual rational
parameters. This is distinct from a source valuation estimate.
[[theory/g1_tower/L3978_dyadic_defect_source_irrationality/_index|L3978 uses this odd content to pay the shorter clean windows between powers-of-two defects]].

## Roadmap

The stated cyclotomic coefficient divisor for finite exponential forcing is closed at author standing (tier 0; no independent review or Lean formalization). Extending content and valuation control beyond the finite exponential forcing case handled with [[theory/g1_tower/L3978_dyadic_defect_source_irrationality/_index|L3978]] (proved, tier 0) to general recurrent defects remains unresolved.
