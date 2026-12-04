---
name: theory/models_computation/sparse_transport/L8089_unit_discrepancy_kernel_lift
title: "L8089: Complete integral contact-kernel lift from a unit discrepancy"
desc: "Complete integral contact-kernel lift from a unit discrepancy."
tags: []
sources: []
id: "L8089"
statement: "Let epsilon be a binary word, p>=1, and q its first discrepancy epsilon_(q+p)!=epsilon_q. For w>=1 and D with q>=w-1 and q+p<=D, assuming all digits through D+w-1 are given, the w by (D+1) Hankel contact matrix E has an explicitly constructed integral projector P onto ker_Z E. Its columns generate the entire saturated integer kernel and each has l1 norm at most 1+w*2^w. No restriction is imposed on the later digits."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T03:12:43Z
---

# L8089: Complete integral contact-kernel lift from a unit discrepancy

[[theory/models_computation/sparse_transport/_index|..]]

[[theory/models_computation/sparse_transport/L8089_unit_discrepancy_kernel_lift/_proof|_proof]]: Complete author argument and exact limitations.

***

Let epsilon be a binary word, p>=1, and q its first discrepancy epsilon_(q+p)!=epsilon_q. For w>=1 and D with q>=w-1 and q+p<=D, assuming all digits through D+w-1 are given, the w by (D+1) Hankel contact matrix E has an explicitly constructed integral projector P onto ker_Z E. Its columns generate the entire saturated integer kernel and each has l1 norm at most 1+w*2^w. No restriction is imposed on the later digits.

## Scope and significance

A genuine unit boundary permits full integral lifting even with arbitrary
later defects. Native source-zero filters need not have a unit discrepancy;
their first nonzero discrepancy is divisible by B.

## Standing and verification

Complete author-recorded argument, tier 0. No independent review or formal
verification is asserted. The [proof](_proof.md) states every consumed
algebraic and arithmetic input. No external source theorem is imported.

[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/kernel_lifts/_index|The exact finite evidence checks the constructions, complete original-source inputs and controls]].
Run its documented entry point from the repository root. The finite checks
do not prove an all-width coefficient estimate.

## Roadmap

No obligation remains for the stated proposition.
[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/kernel_lifts|The contact-kernel sketch retains the native supply, coefficient-price and full positive residual gaps]].
