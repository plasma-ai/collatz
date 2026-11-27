---
name: theory/models_computation/pair_trace/L10707_mandatory_even_window_bank
desc: "Bounded endpoint corrections from mandatory even inputs give nonnegative time banks on explicit fixed-cut regions."
tags: []
sources: []
id: L10707
statement: |
  For positive integer x put r=v2(x+1), V(x)=(3^r(x+1)/2^r-1)/2,
  phi_0(x)=1 and phi_(K+1)(x)=1+(2/3)^r(2phi_K(V(x))-1).
  Then 1<=phi_K<=2^K, phi_(K+1)>phi_K, and along each positive
  shortcut orbit rho_(K,n)=(x_n+phi_K(x_n))/lambda_n is constant
  at odd inputs and strictly increases at even inputs. For fixed z>0,
  wherever g=rho_(K,n)-z>0, the bank Q=2^(K/4)g^(-1/4) dominates
  lambda_n^(1/4) on surviving atoms theta_n<=z and is nonincreasing
  until exit. For each fixed source j<=z, existence of K with
  j+phi_K(j)>z is equivalent to eventual exit from that fixed cut.
  If theta_n(j) tends to finite Z and lambda_n(j) tends to infinity,
  phi_K(j) increases to Z-j; hence the banks do not activate at z>=Z.
  No assertion that every fixed-cut source activates is made.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T21:47:53Z
updated: 2026-10-28T21:47:53Z
---

# theory/models_computation/pair_trace/L10707_mandatory_even_window_bank

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L10707_mandatory_even_window_bank/_proof|_proof]]: Exact odd-run arithmetic yields bounded shifts, monotone fixed-cut banks and the activation equivalence.

***

[The proof](_proof.md) constructs the endpoint corrections and pays the stated regions.
It retains the original integer, every finite-window endpoint and the bank's normalization.

## Standing and verification

Author-recorded, tier 0; no independent review or Lean verification is asserted.
[[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/anchored_current/finite_cut/evidence/_index|The finite evidence]] checks the recurrence, complete fixed-cut witnesses, moving-query debit and controls.

## Roadmap

[[theory/models_computation/pair_trace/L10706_fixed_cut_divergence_equivalence/_index|The fixed-cut equivalence explains why universal activation remains a target-level obligation]].
[[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/anchored_current/finite_cut/_index|The consuming argument]] leaves the mass outside the paid regions open.
