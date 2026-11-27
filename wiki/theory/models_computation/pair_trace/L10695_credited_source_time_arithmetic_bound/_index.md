---
name: theory/models_computation/pair_trace/L10695_credited_source_time_arithmetic_bound
desc: "The carry-credited triangular time bound remains open for every fixed original-source cut."
tags: []
sources: []
id: L10695
statement: |
  For the actual positive shortcut laws and carry-credited rows of L10692,
  put What_K(M)=sum_(r=0)^1 sum_(j=0)^(K-1)(K-j)Rhat_(r+2j)^[M].
  For every fixed ordinary integer M>=2,
  liminf_(K->infinity)(What_K(M))_+/K^(11/9)=0.
  The original first-copy cut is unchanged at every horizon and the
  second-copy law retains all actual canonical sources and multiplicities.
status: open
depends_on: [L10692, L10693]
created: 2026-10-28T17:24:00Z
updated: 2026-10-28T19:22:03Z
---

# theory/models_computation/pair_trace/L10695_credited_source_time_arithmetic_bound

[[theory/models_computation/pair_trace/_index|..]]

***

[[theory/models_computation/pair_trace/L10692_carry_credited_cut_identity/_index|L10692 proves the conditional consumer and the cut-47 case]]; [[theory/models_computation/pair_trace/L10693_positive_cut_boundary_budget/_index|L10693 removes uncertainty in the sign and summability of the literal boundary]]. A stronger sufficient estimate is sup_K Bhat_(r,K)(M)<infinity for each M and parity r. Its equivalence to bounded cut energy is proved, but neither estimate is proved for arbitrary fixed M.

The raw L10434 estimate implies this one by nonnegative carry credit. The reverse needs additional control of the accumulated carry loss. No strict weakening relative to L529, no keystone classification and no independent verification are asserted. Instantaneous nonpositivity is refuted by L10694; signed time cancellation with source-dependent constants remains available.

## Standing and verification

Open, without a verification tier. [[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/evidence/_index|The exact evidence record]] states the finite domains and analytic completion.

## Roadmap

[[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/carry_credit|The consuming argument]] keeps the proved boundary estimate separate from the arbitrary-source time estimate and gives the next attempted repair.

[[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/_index|The positive-source phase-density construction]] gives another sufficient route: L10696 pays the completion cost, L10697 preserves the original endpoint masks, and L10700 is the remaining all-depth bound. The finite certificates in L10699 do not settle this supplier.
