---
name: theory/g0_cycles/unit_support/L7862_dense_rejected_products
desc: |
  An actual ordinary path has a dense affine lattice of eligible-valued ratio products whose reduced gaps are all divisible by seven.
tags: []
sources: []
id: L7862
statement: |
  Let rho=(94/93,142/141,214/213), the literal ratios of the positive
  ordinary path 31->47->71->107. For integers a,b put
  h=(6a,3-6a+6b,-2-6b) and R_h=product rho_i^h_i=P/Q in lowest terms.
  Every such h has weight one, v_2(R_h)=1 and v_3(R_h)=-1, and
  7 divides P-Q. The set of log R_h is dense in R. Thus there are
  arbitrarily small positive log R_h with all these exact valuation
  conditions but no positive integer completion Q/(P-Q).
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T14:25:51Z
---

# theory/g0_cycles/unit_support/L7862_dense_rejected_products

[[theory/g0_cycles/unit_support/_index|..]]

[[theory/g0_cycles/unit_support/L7862_dense_rejected_products/_proof|_proof]]: Author proof with exact hypotheses, witnesses and limitations.

[[theory/g0_cycles/unit_support/L7862_dense_rejected_products/evidence/_index|evidence/]]: Re-runnable exact witnesses and explicitly bounded comparisons for signed products, gcd contraction and offset homogenization.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) has not
been independently reviewed. This is an intermediate result, not a
cycle-exclusion theorem.

Small real logarithm and the correct ordinary valuations do not force a reduced gap of one. The witness is an ordinary path, not a periodic source.



**How to verify.** Read the proof and run the shared
[exact evidence](../L7862_dense_rejected_products/evidence/_index.md) from the repository root:

    uv run --no-sync python wiki/theory/g0_cycles/unit_support/L7862_dense_rejected_products/evidence/main.py

The evidence checks explicit witnesses and stated finite domains; the
universal assertions rest on the written proof.

## Roadmap

The stated proposition is proved at author standing. Its role and the
remaining cycle-specific forcing gap are recorded in
[[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/generation_limits|the generation and matching analysis]].
No implication from finite null tests to a universal supplier is asserted.
