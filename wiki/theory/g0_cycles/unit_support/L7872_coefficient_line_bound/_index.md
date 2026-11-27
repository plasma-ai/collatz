---
name: theory/g0_cycles/unit_support/L7872_coefficient_line_bound
desc: |
  A nonconstant coefficient line meets the unit-gap acceptance condition at most twice per prime-signature orientation interval.
tags: []
sources: []
id: L7872
statement: |
  With fixed positive rational source ratios and b nonzero prime-
  signature proportionality classes, take h(t)=h0+t*z for integer t,
  where h0,z are integer vectors and product rho_i^z_i is not 1.
  Write P(t)/Q(t)=product rho_i^h_i(t) in lowest positive terms.
  For either fixed sign c in {-1,1}, at most 2*(b+1) integers t
  satisfy P(t)-Q(t)=c. On the domain where f signature classes each
  have a prescribed fixed nonzero orientation, the bound is
  2*(b-f+1). These bounds cover every integer coefficient size.
status: proved
tier: 0
depends_on: [L7870]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T16:45:39Z
---

# theory/g0_cycles/unit_support/L7872_coefficient_line_bound

[[theory/g0_cycles/unit_support/_index|..]]

[[theory/g0_cycles/unit_support/L7872_coefficient_line_bound/_proof|_proof]]: Author proof with exact hypotheses, controls and limits.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md)
has not been independently reviewed. This intermediate proposition does
not establish the cycle-specific supplier needed for cycle exclusion.

**Dependency role.**
[[theory/g0_cycles/unit_support/L7870_signature_pair_rank/_index|L7870]]
provides the exact piecewise monomial reduced-pair decomposition.
The convexity argument is independent of any S-unit counting theorem.

**How to verify.** Read the proof and run the shared
[exact evidence](../L7867_accepted_loop_descent/evidence/_index.md) from the repository root:

    uv run --no-sync python wiki/theory/g0_cycles/unit_support/L7867_accepted_loop_descent/evidence/main.py

The computation checks explicit witnesses and declared finite domains.
Universal assertions rest on the written argument.

## Roadmap

The stated proposition is proved at author standing. Its role, the
controls and the remaining forcing gap are in
[[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/signature_budget|the signature-budget and accepted-loop analysis]].
