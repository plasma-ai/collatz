---
name: theory/models_computation/pair_trace/L10433_source_time_energy_consumer
desc: "A source-dependent upper bound on signed time debt, or its weaker triangular average, excludes all divergent positive integer orbits."
tags: []
sources: []
id: L10433
statement: |
  With the fixed-cut quantities of L10432 define
  B_{r,K}(M)=sum_{j=0}^{K-1}R_{r+2j}^[M] for r=0,1 and
  W_K(M)=sum_{r=0}^1 sum_{j=0}^{K-1}(K-j)R_{r+2j}^[M].
  STP is: for every fixed M>=2 and r, sup_K B_{r,K}(M)<infinity.
  STA is: for every fixed M>=2,
  liminf_{K->infinity}(W_K(M))_+/K^{11/9}=0.
  STP implies STA, and either implies L529 without L6000.
  For a fixed integer N>=1 it is enough that STA hold at M=3N-1 to bound
  all the orbits with original sources in (N,2N]. Each then has finite
  coefficient stopping. Under STP with bound C_{M,r},
  P_{r,K}(M)=C_{M,r}-B_{r,K}(M)>=0 obeys the exact corrected-energy
  identity E_{r+2K}^[M]+P_{r,K}(M)=E_r^[M]+C_{M,r}
  +sum_{j<K}(g_{r+2j}^[M]-L_{r+2j}^[M]).
status: proved
tier: 0
depends_on: [L10427, L10432]
created: 2026-10-28T15:30:00Z
updated: 2026-10-28T15:57:24Z
---

# theory/models_computation/pair_trace/L10433_source_time_energy_consumer

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L10433_source_time_energy_consumer/_proof|_proof]]: A source-dependent upper bound on signed time debt, or its weaker triangular average, excludes all divergent positive integer orbits.

***

This is a conditional consumer. Its universal arithmetic premise is L10434, still open; the corrector formula alone does not prove its nonnegativity.

**Dependency roles.** [[theory/models_computation/pair_trace/L10427_integer_energy_consumer/_index|L10427 supplies the integer record and occupation consumer]]; [[theory/models_computation/pair_trace/L10432_source_cut_energy_identity/_index|L10432 supplies the literal fixed-cut recurrence and diagonal]].

The [proof](_proof.md) gives the argument.

## Standing and verification

Author-recorded, tier 0. No independent review or Lean verification is asserted. [[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/evidence/_index|The executable evidence]] distinguishes finite certificates from analytic deductions.

## Roadmap

The stated proposition is closed at author standing. [[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/_index|The consuming argument]] identifies the remaining arithmetic estimate and its tested repair.
