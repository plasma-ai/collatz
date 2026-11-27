---
name: theory/models_computation/pair_trace/L10701_sector_cauchy_payment_obstruction
desc: "Sectorwise Fourier Cauchy budgets grow at a fixed cutoff where the exact cumulative count vanishes."
tags: []
sources: []
id: L10701
statement: |
  Let c_n,o(r) be the integer endpoint multiplicities in L10697,
  q=3^(o+1), B=binom(n,o), w=a^o b^(n-o), and R=floor(2*3^o/2^n).
  Define C_n,o=w sqrt((sum_r c_n,o(r)^2-B^2/q)(R-R^2/q)).
  For each fixed nonnegative integer e, C_n,n-e is at least
  c_e n^(e/2)(3/2)^(3n/4) for some c_e>0 and all sufficiently large n.
  Yet the exact root A_n(2)=0 for every n>=2.
  In particular this norm cannot yield bounded payment even after removing
  any fixed number of highest-odd-count sectors.
status: proved
tier: 0
depends_on: [L10696, L10697]
created: 2026-10-28T19:10:00Z
updated: 2026-10-28T19:22:03Z
---

# theory/models_computation/pair_trace/L10701_sector_cauchy_payment_obstruction

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L10701_sector_cauchy_payment_obstruction/_proof|_proof]]: Sectorwise Fourier Cauchy budgets grow at a fixed cutoff where the exact cumulative count vanishes.

***

The [proof](_proof.md) gives the complete argument.

[[theory/models_computation/pair_trace/L10696_positive_source_density_completion/_index|L10696 supplies positive carry and the original cutoff]]; [[theory/models_computation/pair_trace/L10697_anchored_character_cascade/_index|L10697 supplies the exact sector multiplicities and Fourier masks]].

## Standing and verification

Author-recorded, tier 0. No independent review or Lean verification is asserted. [[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/evidence/_index|The exact evidence record]] states the checked domains, arithmetic and limitations.

## Roadmap

[[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/_index|The consuming argument]] retains the fixed original source and identifies the remaining signed estimate. This claim does not settle L529.
