---
name: theory/models_computation/pair_trace/L10697_anchored_character_cascade
desc: "Characters combine the two ordered mixed branches and retain exact masks at the fixed original source."
tags: []
sources: []
id: L10697
statement: |
  In the root phase law of L10696 let p=a/(a+b), v=1-p,
  chi_j,k(r,q)=exp(2 pi i k (2^(-j) modq)r/q),
  xi_j,k(q)=exp(2 pi i k (2^(-j) mod3q)/(3q)).
  Set g_0=1 and g_j(k,q)=v g_(j-1)(k,q)+p xi_j,k(q)g_(j-1)(k,3q).
  The normalized canonical Fourier moment is M_n(k)=chi_n,k(2,3)g_n(k,3).
  Its exact two-step middle coefficient is vp(xi_(j-1)+xi_j), with modulus
  2vp|cos(pi (k 2^(-j) mod3q)/(3q))|. The positive recurrence U in the proof
  majorizes |g|; its rational enclosure gives |M_128(k)|<12/10^6 for
  k=1,2,3,9,27. No arbitrary-depth decay is asserted.
  The endpoint-sector polynomials and full signed window reconstruction
  are (6)-(8) in the proof, including the zero mode and every floor.
  At z=theta_n(m)<3*2^n for the same ordinary canonical m,
  the sector cutoff is R_o=floor(x_n(m)3^(o-o_n(m))).
  For o>o_n(m), its Dirichlet mask vanishes at every nonzero frequency
  divisible by 3^(o_n(m)+1) below 3^(o+1).
status: proved
tier: 0
depends_on: [L10696]
created: 2026-10-28T19:10:00Z
updated: 2026-10-28T19:22:03Z
---

# theory/models_computation/pair_trace/L10697_anchored_character_cascade

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L10697_anchored_character_cascade/_proof|_proof]]: Characters combine the two ordered mixed branches and retain exact masks at the fixed original source.

***

The [proof](_proof.md) gives the complete argument.

[[theory/models_computation/pair_trace/L10696_positive_source_density_completion/_index|L10696 supplies the ordinary positive-source law, periodic completion and coupled scales]].

## Standing and verification

Author-recorded, tier 0. No independent review or Lean verification is asserted. [[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/evidence/_index|The exact evidence record]] states the checked domains, arithmetic and limitations.

## Roadmap

[[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/_index|The consuming argument]] retains the fixed original source and identifies the remaining signed estimate. This claim does not settle L529.
