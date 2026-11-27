---
name: theory/models_computation/pair_trace/L10693_positive_cut_boundary_budget
desc: "Four-child mass bounds make the literal cut boundary positive and give an exact convergent future correction."
tags: []
sources: []
id: L10693
statement: |
  Use the actual cut laws and I_n,L_n,Rhat_n of L10692. For every n>=0
  and fixed integer M>=2, 0<=L_n^[M]<=(8/9)I_n^[M]. Hence
  I_n/9<=J_n:=I_n-L_n<=I_n<=u_n, and the past parity budget
  U_(r,K)=sum_(j<K)J_(r+2j) is nonnegative, nondecreasing and at most
  A_r=(15/2)kappa^(2r+4)/(1-kappa^4).
  The exact future correction F_n(M)=sum_(j>=0)J_(n+2j) converges and
  (E_(n+2)^[M]+F_(n+2))-(E_n^[M]+F_n)=Rhat_n^[M].
  When M<3*2^n, put b_n=(15/2)kappa^(n+4)W_n(M)/2^n.
  Then 0<=F_n(M)<=(16/11)b_n. The same bound at n+2K bounds the
  remainder after K explicitly evaluated terms.
status: proved
tier: 0
depends_on: [L10692]
created: 2026-10-28T17:24:00Z
updated: 2026-10-28T17:25:07Z
---

# theory/models_computation/pair_trace/L10693_positive_cut_boundary_budget

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L10693_positive_cut_boundary_budget/_proof|_proof]]: Four-child mass bounds make the literal cut boundary positive and give an exact convergent future correction.

***

[[theory/models_computation/pair_trace/L10692_carry_credited_cut_identity/_index|L10692 supplies the carry-credited identity, ideal strip and complete source weights]]. The theorem pays the literal boundary at every fixed cut. It supplies no upper bound on the remaining signed time current.

The [proof](_proof.md) gives the complete argument.

## Standing and verification

Author-recorded, tier 0. No independent review or Lean verification is asserted. [[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/evidence/_index|The exact evidence record]] states the finite domains and analytic completion.

## Roadmap

[[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/carry_credit|The consuming argument]] keeps the proved boundary estimate separate from the arbitrary-source time estimate and gives the next attempted repair.
