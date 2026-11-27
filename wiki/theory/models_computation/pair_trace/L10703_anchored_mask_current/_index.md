---
name: theory/models_computation/pair_trace/L10703_anchored_mask_current
desc: "The complete moving-source current has an exact signed telescope and integer odd-count crossing directions."
tags: []
sources: []
id: L10703
statement: |
  For the full positive-source CDF A_n of L10696 and one fixed ordinary
  positive anchor m, put z_n=theta_n(m), R_n=A_n(z_n)/z_n,
  a=(3/2)^(1/4), b=2^(-1/4), kappa=(a+b)/2 and d=(a-b)/2.
  With E_n,O_n the old even/odd mask masses and M_n the signed change
  of membership weighted at time n+1, the exact current is
  R_(n+1)-kappa R_n=[d(O_n-E_n)+M_n-kappa eta_n A_n(z_n)]/z_(n+1),
  where eta_n=(z_(n+1)-z_n)/z_n. The full definitions and discounted
  telescope are (1)-(4) in the proof. Entry of a positive integer companion
  requires positive old odd-count lag and an odd anchor endpoint; exit
  requires negative old odd-count lag and an odd companion endpoint.
  Zero lag leaves membership unchanged. At canonical anchor m=2,n=21,
  source 41 enters and none leaves; M_n-kappa eta_n A_n(z_n)>3/2.
  Thus neither nonpositive mask current nor payment by query dilation alone
  holds universally. No all-depth bound on the signed telescope is asserted.
status: proved
tier: 0
depends_on: [L10696]
created: 2026-10-28T20:15:39Z
updated: 2026-10-28T20:19:00Z
---

# theory/models_computation/pair_trace/L10703_anchored_mask_current

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L10703_anchored_mask_current/_proof|_proof]]: The complete moving-source current has an exact signed telescope and integer odd-count crossing directions.

***

The [argument](_proof.md) gives the exact statement, hypotheses and scope.

[[theory/models_computation/pair_trace/L10696_positive_source_density_completion/_index|L10696 supplies the complete positive-source law and residue recursion]].

## Standing and verification

Author-recorded, tier 0. No independent review or Lean verification is asserted.
[[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/anchored_current/evidence/_index|The runnable finite evidence]] retains the exact inputs, arithmetic and checked domains.

## Roadmap

[[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/anchored_current/_index|The consuming argument]] keeps the same ordinary source, the complete companion law and the remaining all-depth gap. This claim does not settle L529.
