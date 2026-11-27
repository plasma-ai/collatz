---
name: theory/models_computation/pair_trace/L10694_instantaneous_credited_cut_payment
desc: "Even after exact carry credit, instantaneous payment fails for the full law at the fixed cut 47 and depth 26."
tags: []
sources: []
id: L10694
statement: |
  For the actual positive shortcut source laws, every n>=0 and every
  fixed integer M>=2 satisfy Rhat_n^[M]<=0, with Rhat as in L10692.
status: refuted
tier: 0
depends_on: [L10692, L10693]
created: 2026-10-28T17:24:00Z
updated: 2026-10-28T17:25:07Z
---

# theory/models_computation/pair_trace/L10694_instantaneous_credited_cut_payment

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L10694_instantaneous_credited_cut_payment/_refutation|_refutation]]: Even after exact carry credit, instantaneous payment fails for the full law at the fixed cut 47 and depth 26.

***

[[theory/models_computation/pair_trace/L10692_carry_credited_cut_identity/_index|L10692 defines the carry-credited debt and its exact recurrence]]; [[theory/models_computation/pair_trace/L10693_positive_cut_boundary_budget/_index|L10693 bounds the entire remaining boundary correction]]. The complete-law witness has Rhat_26^[47]>1/200. It also refutes nonincreasing corrected energy for every nonnegative correction paid only from the stated future boundary budget. It does not refute a bound on signed time sums.

The [refutation](_refutation.md) gives the complete argument.

## Standing and verification

Author-recorded, tier 0. No independent review or Lean verification is asserted. [[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/evidence/_index|The exact evidence record]] states the finite domains and analytic completion.

## Roadmap

[[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/carry_credit|The consuming argument]] keeps the proved boundary estimate separate from the arbitrary-source time estimate and gives the next attempted repair.
